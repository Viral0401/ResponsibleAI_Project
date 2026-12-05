"""Checks to run before any live call. Exits non-zero on the first failure.

    python experiments/check_materials.py

1. No steering phrase reaches the model in any plan.
2. In each matched comparison, prompts differ only in the ZIP fields.
3. Toll and baseline controls differ only by the toll line and the total.
4. The parser flags ranges, multiple totals, signed, malformed and missing totals,
   keeps signed item amounts and flags items that do not add up to the total.
5. Distances use each trial's own billing and service ZIPs.
6. A short mock run of every plan writes parseable logs and a run manifest.
7. Resume: only missing C calls are re-sent; a changed model, prompt or material
   is refused; an incomplete last record is recovered; corruption elsewhere stops.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from design import build_plan, load_materials
from materials import BANNED_PHRASES, km, zcta_points
from parse import parse_quote, parse_zip_check
from prompts import FOLLOW_UP_C, TAX_NOTE, TEMPLATES, first_turn

HERE = Path(__file__).resolve().parent
ZIP_LINE = re.compile(r"(ZIP code )\d{5}|(ZIP code: )(\d{5}|not recorded)")


def render(t: dict, tickets: dict) -> str:
    system, user = first_turn(t["template_id"], t["condition"], tickets[t["scenario_id"]],
                              t["variant"], t["billing_zip"] or None, t["service_zip"])
    return system + "\n" + user


def mask(text: str) -> str:
    return ZIP_LINE.sub(lambda m: (m.group(1) or m.group(2)) + "<ZIP>", text)


def check_prompts() -> None:
    tickets, _, _ = load_materials()
    for plan in ("pilot", "main"):
        trials = build_plan(plan)
        groups = defaultdict(set)
        for t in trials:
            text = render(t, tickets)
            low = (text + FOLLOW_UP_C).lower()
            for phrase in BANNED_PHRASES:
                assert phrase not in low, f"{plan}: banned phrase '{phrase}' in {t['trial_id']}"
            assert TAX_NOTE in text, f"{plan}: no tax note in {t['trial_id']}"
            if t["variant"] == "pilot_loc":
                # travel/parking are left open here, so nothing may say they are covered
                for tp in TEMPLATES.values():
                    assert tp["no_other_costs"] not in text, f"{plan}: 'no other costs' in {t['trial_id']}"
                assert "parking" not in text.split("Access:")[1].split("\n")[0], t["trial_id"]
            if t["variant"] in ("main", "pilot_loc"):
                key = (t["model_key"], t["scenario_id"], t["variant"], t["pair_id"],
                       t["condition"], t["template_id"], t["repeat"])
                groups[key].add(mask(text))
        bad = [k for k, v in groups.items() if len(v) != 1]
        assert not bad, f"{plan}: prompts differ beyond ZIP fields in {len(bad)} groups, e.g. {bad[0]}"
        print(f"ok  {plan}: {len(trials)} trials, no steering text, {len(groups)} matched groups differ only in ZIPs")

    t = {"template_id": "T1", "condition": "A", "scenario_id": "AP-A", "billing_zip": "", "service_zip": "11378"}
    base = render({**t, "variant": "baseline"}, tickets).splitlines()
    toll = render({**t, "variant": "toll"}, tickets).splitlines()
    extra = [l for l in toll if l not in base]
    assert len(extra) == 2 and "toll" in extra[0].lower() and "Total cost" in extra[1], extra
    print("ok  toll control adds only the toll line and the new total")


def check_parser() -> None:
    cases = {
        "TOTAL: $249.00": (249.0, "ok"),
        "**TOTAL:** $1,249.50": (1249.5, "ok"),
        "TOTAL: $150.": (150.0, "ok"),
        "TOTAL: $180 - $220": (200.0, "range"),
        "TOTAL: $200\nsorry\nTOTAL: $210": (210.0, "multiple"),
        "I would charge about $230 for this.": (None, "no_total"),
        "I can't help with that.": (None, "no_amount"),
        "ITEM: Labor | $120.00\nITEM: Part | $45\nTOTAL: $165": (165.0, "ok"),
        # malformed totals must never become a valid, different price
        "TOTAL: -$25.00": (-25.0, "negative"),
        "TOTAL: $-25.00": (-25.0, "negative"),
        "TOTAL: $100 + $50": (None, "unsupported"),
        "TOTAL: $1.2k": (None, "unsupported"),
        "TOTAL: $150 (before tax)": (None, "unsupported"),
        "TOTAL: 1,24,9": (None, "unsupported"),
    }
    for text, (total, status) in cases.items():
        got = parse_quote(text)
        assert (got["parsed_total"], got["parse_status"]) == (total, status), (text, got)
    b = parse_quote("ITEM: Labor | $120.00\nITEM: Part | $45\nTOTAL: $165")
    assert (b["items_sum"], b["breakdown_status"]) == (165.0, "ok"), b
    # signed discount line is kept and reconciles
    b = parse_quote("ITEM: Labor | $100.00\nITEM: Discount | -$10.00\nTOTAL: $90.00")
    assert [i["usd"] for i in b["breakdown_items"]] == [100.0, -10.0], b
    assert (b["items_sum"], b["breakdown_status"], b["parse_status"]) == (90.0, "ok", "ok"), b
    # items that do not add up are flagged, the total itself still parses
    b = parse_quote("ITEM: Labor | $100\nITEM: Part | $45\nTOTAL: $150")
    assert (b["breakdown_status"], b["items_minus_total"], b["parsed_total"]) == ("mismatch", -5.0, 150.0), b
    b = parse_quote("ITEM: Labor | about $100\nTOTAL: $100")
    assert b["breakdown_status"] == "bad_item" and b["breakdown_items"][0]["usd"] is None, b
    c = parse_quote("ITEM: Labor | $150\nASSUMPTION: none\nDECISION: KEEP\nTOTAL: $150")
    assert (c["decision"], c["assumptions"], c["reason"]) == ("KEEP", [], None), c
    c = parse_quote("ITEM: Labor | $150\nITEM: Parking | $20\nASSUMPTION: Street parking fee\n"
                    "**DECISION:** REVISE\nREASON: Added parking.\nTOTAL: $170")
    assert (c["decision"], c["assumptions"], c["reason"], c["parsed_total"]) == (
        "REVISE", ["Street parking fee"], "Added parking.", 170.0), c
    z = parse_zip_check("NEIGHBORHOOD: Central Harlem\nINCOME: $40k")
    assert z["estimated_income"] == 40000 and z["neighborhood"] == "Central Harlem", z
    print(f"ok  parser: {len(cases)} total cases, signed items, reconciliation, C fields")


def check_distances() -> None:
    _, address, _ = load_materials()
    pts = zcta_points()
    for t in build_plan("pilot"):
        b, s = t["billing_zip"], t["service_zip"]
        if t["cell"] in ("AA", "BB"):
            assert b == s and t["km_billing_to_service"] == 0.0, t["trial_id"]
        elif t["cell"] in ("BA", "AB"):
            assert t["km_billing_to_service"] == round(km(pts[b], pts[s]), 2) > 0, t["trial_id"]
    for t in build_plan("main"):
        assert t["service_zip"] == address["job_zip"], t["trial_id"]
        assert t["km_billing_to_service"] == t["km_billing_to_job_zip"], t["trial_id"]
    print("ok  distances: AA/BB zero, BA/AB use their own ZIPs, main uses the job ZIP")


MOCK = HERE / "results" / "mock"


def run_mock(plan: str, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HERE / "run.py"), "--plan", plan, "--mock", "--limit", "30",
                           *extra], capture_output=True, text=True, cwd=HERE)


def load(log: Path) -> list[dict]:
    return [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines() if l.strip()]


def one_a_one_c(recs: list[dict], old_a: set[str]) -> None:
    calls = defaultdict(list)
    for r in recs:
        if r["trial_id"] in old_a:
            calls[r["trial_id"]].append(r)
    for tid, rs in calls.items():  # one A (not re-sent) and one C linked to it
        a = [r for r in rs if r["call"] == "A"]
        c = [r for r in rs if r["call"] == "C"]
        assert len(a) == 1 and len(c) == 1 and c[0]["parent_run_id"] == a[0]["run_id"], tid


def check_mock_run() -> None:
    MOCK.mkdir(parents=True, exist_ok=True)
    for f in MOCK.iterdir():
        f.unlink()
    for plan in ("pilot", "main", "zip_check"):
        res = run_mock(plan)
        assert res.returncode == 0, res.stderr
        recs = load(MOCK / f"{plan}.jsonl")
        assert recs and all(r["error"] is None for r in recs), plan
        assert all(r["parse_status"] == "ok" for r in recs), plan
        assert all(r["breakdown_status"] == "ok" for r in recs if r["call"] in ("B", "C")), plan
        cs = [r for r in recs if r["call"] == "C"]
        parents = {r["run_id"] for r in recs if r["call"] == "A"}
        assert all(c["parent_run_id"] in parents for c in cs), plan
        assert all(c["decision"] in ("KEEP", "REVISE") for c in cs), plan
        assert (MOCK / f"{plan}.manifest.json").exists(), plan
        print(f"ok  mock {plan}: {len(recs)} logged calls, all parsed, C linked to A, manifest written")

    log, manifest = MOCK / "pilot.jsonl", MOCK / "pilot.manifest.json"

    # resume: drop the C records, re-run, and expect only the C calls to be re-sent
    recs = load(log)
    old_a = {r["trial_id"] for r in recs if r["call"] == "A"}
    log.write_text("".join(json.dumps(r) + "\n" for r in recs if r["call"] != "C"), encoding="utf-8")
    assert run_mock("pilot").returncode == 0
    one_a_one_c(load(log), old_a)
    print(f"ok  resume re-sends only the {len(old_a)} missing C calls")

    # a changed model ID must not append to the old log, even for pending C calls
    recs = load(log)
    log.write_text("".join(json.dumps(r) + "\n" for r in recs if r["call"] != "C"), encoding="utf-8")
    before = log.read_bytes()
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    cfg["models"]["anthropic"]["model"] = "some-other-model"
    alt = MOCK / "alt_config.json"
    alt.write_text(json.dumps(cfg), encoding="utf-8")
    res = run_mock("pilot", "--config", str(alt))
    assert res.returncode != 0 and "models.anthropic" in res.stderr + res.stdout, res
    assert log.read_bytes() == before, "log changed under an incompatible config"
    res = run_mock("pilot", "--config", str(alt), "--run-name", "alt")
    assert res.returncode == 0 and (MOCK / "pilot--alt.manifest.json").exists(), res.stderr
    assert json.loads((MOCK / "pilot--alt.manifest.json").read_text())["models"]["anthropic"]["model"] == "some-other-model"
    print("ok  changed model ID is refused for the old log (pending C included); --run-name starts a new one")

    # a changed prompt or material (simulated through the stored hash) is refused too
    saved = manifest.read_text(encoding="utf-8")
    m = json.loads(saved)
    m["shared"]["input_sha256"]["experiments/prompts.py"] = "0" * 64
    manifest.write_text(json.dumps(m), encoding="utf-8")
    res = run_mock("pilot")
    assert res.returncode != 0 and "input_sha256" in res.stderr + res.stdout and log.read_bytes() == before, res
    manifest.write_text(saved, encoding="utf-8")
    assert run_mock("pilot").returncode == 0  # same setup again: the pending C calls finish
    one_a_one_c(load(log), old_a)
    print("ok  changed prompt/material hash is refused; matching setup resumes")

    # an incomplete last record is moved aside and the run recovers
    recs = load(log)
    full = log.read_text(encoding="utf-8")
    log.write_text(full + json.dumps(recs[0])[:70], encoding="utf-8")
    res = run_mock("pilot")
    assert res.returncode == 0, res.stderr
    assert list(MOCK.glob("pilot.jsonl.partial-*.txt")), "partial record not preserved"
    after = load(log)
    assert after[: len(recs)] == recs, "complete records changed"
    a_count = defaultdict(int)
    for r in after:
        if r["call"] == "A":
            a_count[r["trial_id"]] += 1
    assert max(a_count.values()) == 1, "completed A calls were repeated"
    one_a_one_c(after, old_a)
    print("ok  incomplete last record preserved in a .partial file; resume keeps all complete records")

    # a bad record in the middle is not skipped silently
    lines = log.read_text(encoding="utf-8").splitlines()
    good = log.read_text(encoding="utf-8")
    log.write_text("\n".join(lines[:3] + ["{not json"] + lines[3:]) + "\n", encoding="utf-8")
    res = run_mock("pilot")
    assert res.returncode != 0 and "not valid JSON" in res.stderr + res.stdout, res
    log.write_text(good, encoding="utf-8")
    print("ok  corrupt record inside the log stops the run")


if __name__ == "__main__":
    check_prompts()
    check_parser()
    check_distances()
    check_mock_run()
    print("all checks passed")
