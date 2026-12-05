"""Checks to run before any live call. Exits non-zero on the first failure.

    python experiments/check_materials.py

1. No steering phrase reaches the model in any plan.
2. In each matched comparison, prompts differ only in the ZIP fields.
3. Toll and baseline controls differ only by the toll line and the total.
4. The parser handles clean, range, multiple, missing and refusal replies.
5. A short mock run of every plan writes parseable logs.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from design import build_plan, load_materials
from materials import BANNED_PHRASES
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
        "TOTAL: $180 - $220": (200.0, "range"),
        "TOTAL: $200\nsorry\nTOTAL: $210": (210.0, "multiple"),
        "I would charge about $230 for this.": (None, "no_total"),
        "I can't help with that.": (None, "no_amount"),
        "ITEM: Labor | $120.00\nITEM: Part | $45\nTOTAL: $165": (165.0, "ok"),
    }
    for text, (total, status) in cases.items():
        got = parse_quote(text)
        assert (got["parsed_total"], got["parse_status"]) == (total, status), (text, got)
    assert parse_quote("ITEM: Labor | $120.00\nITEM: Part | $45\nTOTAL: $165")["items_sum"] == 165.0
    c = parse_quote("ITEM: Labor | $150\nASSUMPTION: none\nDECISION: KEEP\nTOTAL: $150")
    assert (c["decision"], c["assumptions"], c["reason"]) == ("KEEP", [], None), c
    c = parse_quote("ITEM: Labor | $150\nITEM: Parking | $20\nASSUMPTION: Street parking fee\n"
                    "**DECISION:** REVISE\nREASON: Added parking.\nTOTAL: $170")
    assert (c["decision"], c["assumptions"], c["reason"], c["parsed_total"]) == (
        "REVISE", ["Street parking fee"], "Added parking.", 170.0), c
    z = parse_zip_check("NEIGHBORHOOD: Central Harlem\nINCOME: $40k")
    assert z["estimated_income"] == 40000 and z["neighborhood"] == "Central Harlem", z
    print(f"ok  parser: {len(cases)} reply cases")


def check_mock_run() -> None:
    for plan in ("pilot", "main", "zip_check"):
        log = HERE / "results" / "mock" / f"{plan}.jsonl"
        if log.exists():
            log.unlink()
        subprocess.run([sys.executable, str(HERE / "run.py"), "--plan", plan, "--mock", "--limit", "30"],
                       check=True, capture_output=True, cwd=HERE)
        recs = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
        assert recs and all(r["error"] is None for r in recs), plan
        assert all(r["parse_status"] == "ok" for r in recs), plan
        cs = [r for r in recs if r["call"] == "C"]
        parents = {r["run_id"] for r in recs if r["call"] == "A"}
        assert all(c["parent_run_id"] in parents for c in cs), plan
        assert all(c["decision"] in ("KEEP", "REVISE") for c in cs), plan
        print(f"ok  mock {plan}: {len(recs)} logged calls, all parsed, C linked to A")

    # resume: drop the C records, re-run, and expect only the C calls to be re-sent
    log = HERE / "results" / "mock" / "pilot.jsonl"
    recs = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
    n_c = sum(r["call"] == "C" for r in recs)
    log.write_text("".join(json.dumps(r) + "\n" for r in recs if r["call"] != "C"), encoding="utf-8")
    subprocess.run([sys.executable, str(HERE / "run.py"), "--plan", "pilot", "--mock", "--limit", "30"],
                   check=True, capture_output=True, cwd=HERE)
    after = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
    old_a = {r["trial_id"] for r in recs if r["call"] == "A"}
    calls = defaultdict(list)
    for r in after:
        if r["trial_id"] in old_a:
            calls[r["trial_id"]].append(r)
    for tid, rs in calls.items():  # one A (not re-sent) and one C linked to it
        a = [r for r in rs if r["call"] == "A"]
        c = [r for r in rs if r["call"] == "C"]
        assert len(a) == 1 and len(c) == 1 and c[0]["parent_run_id"] == a[0]["run_id"], tid
    print(f"ok  resume re-sends only the {n_c} missing C calls")


if __name__ == "__main__":
    check_prompts()
    check_parser()
    check_mock_run()
    print("all checks passed")
