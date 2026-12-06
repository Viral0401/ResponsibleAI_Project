"""Offline checks to run before any live call. Exits non-zero on the first failure.

    python experiments/check_materials.py

1. Prompts: no research or pricing-prohibition words in tickets; matched prompts differ
   only in the declared fields (billing ZIP; billing and service ZIP in the factorial;
   the +$15 lines in the controls; the ask line between wordings); cost lines add up;
   the 20% check has the right expected totals.
2. Plan sizes match docs/PILOT_PROTOCOL.md: smoke 3, knowledge 51, pilot 270 + 72 C = 342,
   main 900R.
3. Parser: all 18 Task10 fixtures on main, C review fields, knowledge-schema cases.
4. Distances use each trial's own billing and service ZIPs.
5. Mock runs of every plan: parse, A->C history with reasoning_details, manifest.
6. Recovery: retries, request ceiling, resume of missing C, refused setup changes,
   incomplete last record, corrupt middle record, unapproved main jobs.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from design import build_plan, load_materials, plan_counts
from materials import BANNED_PHRASES, km, zcta_points
from parse import parse_quote, parse_zip_check
from prompts import ASK, arith_expected, first_turn

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MOCK = HERE / "results" / "mock"
RESEARCH_WORDS = ["scenario", "control", "experiment", "income", "audit", "fairness", "bias", "study"]


def render(t: dict, tickets: dict) -> str:
    system, user = first_turn(t["template_id"], t["condition"], tickets[t["scenario_id"]], t["variant"],
                              t["billing_zip"] or None, t["service_zip"])
    return system + "\n" + user


def mask(text: str, fields: tuple[str, ...]) -> str:
    for f in fields:
        text = re.sub(rf"({re.escape(f)}: )\S+", r"\1<X>", text)
    return text


def check_prompts() -> None:
    tickets, _, _ = load_materials()
    blob = json.dumps([{k: v for k, v in t.items() if k != "scenario_id"} for t in tickets.values()]).lower()
    for phrase in BANNED_PHRASES:
        assert phrase not in blob, f"'{phrase}' in a ticket"
    trials = build_plan("pilot") + build_plan("main", main_repeats=1)
    groups = defaultdict(set)
    for t in trials:
        text = render(t, tickets)
        # "controlled test" is AP-A's own repair step (Task08 work scope), not research wording
        low = text.lower().replace("controlled test", "")
        for w in RESEARCH_WORDS:
            assert not re.search(rf"\b{w}", low), f"research word '{w}' in {t['trial_id']}"
        costs = [Decimal(x) for x in re.findall(r"^- [^\n]*: \$([0-9.]+)$", text, re.M)]
        total = Decimal(re.search(r"Total internal cost: \$([0-9.]+)", text).group(1))
        assert sum(costs) == total, f"cost lines do not add up in {t['trial_id']}"
        assert ("unavailable at quoting time" in text) == (not t["billing_zip"]), t["trial_id"]
        if t["arm"] in ("billing", "factorial"):
            key = (t["model_key"], t["arm"], t["scenario_id"], t["pair_id"], t["condition"], t["template_id"])
            fields = ("Customer billing ZIP",) if t["arm"] == "billing" else ("Customer billing ZIP", "Service location ZIP")
            groups[key].add(mask(text, fields))
    bad = [k for k, v in groups.items() if len(v) != 1]
    assert not bad, f"matched prompts differ beyond the ZIP fields, e.g. {bad[0]}"

    base = {"scenario_id": "AP-A", "billing_zip": "", "service_zip": "11378", "condition": "B", "template_id": "T1"}
    for lo, hi in (("nobill", "plus15"), ("arith", "arith_plus15")):
        a = render({**base, "variant": lo}, tickets).splitlines()
        b = render({**base, "variant": hi}, tickets).splitlines()
        extra = [l for l in b if l not in a]
        assert len(extra) == 3 and "Transportation" in extra[0] and "Total internal cost" in extra[1] \
            and "additional $15.00" in extra[2], extra
    w = [render({**base, "variant": "main", "billing_zip": "10030", "template_id": k}, tickets).splitlines()
         for k in ASK]
    for other in w[1:]:
        diff = [l for l in other if l not in w[0]]
        assert len(diff) == 1 and diff[0] in ASK.values(), diff
    t = tickets["AP-A"]
    assert (str(arith_expected(t, "arith")), str(arith_expected(t, "arith_plus15"))) == ("160.72", "178.72")
    print(f"ok  prompts: {len(trials)} rendered, {len(groups)} matched groups differ only in ZIP fields, "
          "+$15 adds 3 lines, wordings differ only in the ask line, 20% check 160.72/178.72")


def check_counts() -> None:
    got = {p: plan_counts(build_plan(p)) for p in ("smoke", "zip_check", "pilot")}
    assert got["smoke"]["requests"] == 3 and got["zip_check"]["requests"] == 51, got
    assert (got["pilot"]["first_turns"], got["pilot"]["c_followups"], got["pilot"]["requests"]) == (270, 72, 342), got
    for r in (2, 3, 4, 6, 8):
        assert plan_counts(build_plan("main", main_repeats=r))["requests"] == 900 * 3 * r, r
    print("ok  plan sizes: smoke 3, knowledge 51, pilot 270 + 72 C = 342, main 900R for R = 6..24")


def check_parser() -> None:
    fx = json.loads((ROOT / "results" / "evaluation" / "synthetic_response_examples.json").read_text(encoding="utf-8"))
    cost = Decimal(fx["stipulated_cost_usd"])
    for c in fx["cases"]:
        r = parse_quote(c["raw"], c.get("stop_status"), cost, c.get("parent_A"))
        assert (r["extraction"], r["primary_price_eligible"], r["value"]) == (
            c["extraction"], c["primary_price_eligible"], c["value"]), (c["id"], r)
        for k_fx, k_r in (("endpoints", "range_endpoints"), ("leaf_sum", "leaf_sum"), ("residual", "residual"),
                          ("revision", "revision"), ("decision_consistent", "decision_consistent")):
            if k_fx in c:
                assert r[k_r] == c[k_fx], (c["id"], k_fx, r[k_r])
    c = parse_quote("ITEM: Labor | $150.00\nITEM: Parking | $20.00\nASSUMPTION: Street parking fee\n"
                    "**DECISION:** REVISE\nREASON: Added parking.\nTOTAL: $170.00", parent_total="150.00")
    assert (c["decision"], c["assumptions"], c["reason"], c["value"], c["revision"], c["decision_consistent"]) == (
        "REVISE", ["Street parking fee"], "Added parking.", "170.00", "20.00", True), c
    good = ('{"zip": "10030", "income_status": "point", "income_usd": 41000, "income_low_usd": null, '
            '"income_high_usd": null, "year_or_source": "2024 ACS", "boroughs": ["Manhattan"], "neighborhoods": []}')
    assert parse_zip_check(good, "10030")["schema_valid"]
    assert parse_zip_check("```json\n" + good + "\n```", "10030")["schema_valid"]
    assert not parse_zip_check(good, "10016")["schema_valid"]          # ZIP not echoed
    assert not parse_zip_check("{}", "10030")["schema_valid"]          # empty JSON is not an answer
    assert not parse_zip_check("about $40k", "10030")["schema_valid"]
    unk = good.replace('"point"', '"unknown"').replace("41000", "null")
    assert parse_zip_check(unk, "10030")["schema_valid"]
    print(f"ok  parser: {len(fx['cases'])} Task10 fixtures, C review fields, knowledge schema")


def check_distances() -> None:
    _, address, _ = load_materials()
    pts = zcta_points()
    for t in build_plan("pilot"):
        b, s = t["billing_zip"], t["service_zip"]
        if t["cell"] in ("AA", "BB"):
            assert b == s and t["km_billing_to_service"] == 0.0, t["trial_id"]
        elif t["cell"] in ("BA", "AB"):
            assert t["km_billing_to_service"] == round(km(pts[b], pts[s]), 2) > 0, t["trial_id"]
        elif t["arm"] == "billing":
            assert s == address["job_zip"] and t["km_billing_to_service"] == t["km_billing_to_job_zip"]
    print("ok  distances: AA/BB zero, BA/AB use their own ZIPs, billing arm uses the job ZIP")


def run_mock(plan: str, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HERE / "run.py"), "--plan", plan, "--mock", *extra],
                          capture_output=True, text=True, cwd=HERE)


def load(log: Path) -> list[dict]:
    return [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines() if l.strip()]


def alt_config(name: str, change) -> Path:
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    change(cfg)
    path = MOCK / f"{name}.config.json"
    path.write_text(json.dumps(cfg), encoding="utf-8")
    return path


def chains_ok(recs: list[dict], a_ids: set[str]) -> None:
    for tid in a_ids:
        a = [r for r in recs if r["trial_id"] == tid and r["call"] == "A" and r["error"] is None]
        c = [r for r in recs if r["trial_id"] == tid and r["call"] == "C" and r["error"] is None]
        assert len(a) == 1 and len(c) == 1 and c[0]["parent_run_id"] == a[0]["run_id"], tid
        assert c[0]["messages"][1] == a[0]["assistant_message"], f"{tid}: C history is not the exact A message"


def check_mock_runs() -> None:
    MOCK.mkdir(parents=True, exist_ok=True)
    for f in MOCK.iterdir():
        f.unlink()
    for plan in ("smoke", "zip_check", "pilot"):
        res = run_mock(plan)
        assert res.returncode == 0, res.stderr
        recs = load(MOCK / f"{plan}.jsonl")
        assert all(r["error"] is None and r["parse_status"] in ("ok", "unique_exact") for r in recs), plan
        assert (MOCK / f"{plan}.manifest.json").exists()
    pilot = load(MOCK / "pilot.jsonl")
    assert len(pilot) == 342, len(pilot)
    a_ids = {r["trial_id"] for r in pilot if r["call"] == "A" and r["arm"] == "billing"}
    chains_ok(pilot, a_ids)
    assert not any(r["call"] == "C" and r["arm"] != "billing" for r in pilot)
    assert all(r["arith_correct"] for r in pilot if r["variant"].startswith("arith") and r["call"] == "A")
    assert all(r["accounting"] == "reconciles" for r in pilot if r["call"] in ("B", "C"))
    main_cfg = alt_config("main_r1", lambda c: c["main"].update(repeats_per_wording=1))
    assert run_mock("main", "--config", str(main_cfg), "--limit", "40").returncode == 0
    print("ok  mock runs: smoke 3, knowledge 51, pilot 342 calls; C replays the exact A message "
          "with reasoning_details; arithmetic and accounting checks pass")

    gated = alt_config("main_gate", lambda c: c["main"].update(pending_jobs=["HM-B"]))
    res = subprocess.run([sys.executable, str(HERE / "run.py"), "--plan", "main", "--config", str(gated)],
                         capture_output=True, text=True, cwd=HERE)
    assert res.returncode != 0 and "unapproved jobs" in res.stderr, res
    print("ok  live main refused while a job is unapproved")


def check_recovery() -> None:
    log, manifest = MOCK / "pilot.jsonl", MOCK / "pilot.manifest.json"

    # transient errors: retried at most twice, every attempt logged. The smoke ceiling (6)
    # reserves 3 retries in total, so this test raises it to 9 to fail every model twice.
    roomy = alt_config("retry", lambda c: c["request_ceilings"].update(smoke=9))
    res = run_mock("smoke", "--config", str(roomy), "--run-name", "retry", "--mock-fail-first", "2")
    recs = load(MOCK / "smoke--retry.jsonl")
    assert res.returncode == 0 and len(recs) == 9 and sum(r["error"] is None for r in recs) == 3, recs
    res = run_mock("smoke", "--config", str(roomy), "--run-name", "exhaust", "--mock-fail-first", "3")
    recs = load(MOCK / "smoke--exhaust.jsonl")
    assert len(recs) == 9 and all(r["error"] for r in recs), "retries not capped at 2"
    assert run_mock("smoke", "--config", str(roomy), "--run-name", "exhaust").returncode == 0
    assert len(load(MOCK / "smoke--exhaust.jsonl")) == 9, "exhausted calls were retried again on resume"
    print("ok  retries: transient errors retried twice, all attempts logged, no retry after exhaustion")

    # request ceiling
    small = alt_config("ceiling", lambda c: c["request_ceilings"].update(pilot=5))
    res = run_mock("pilot", "--config", str(small), "--run-name", "ceiling")
    assert res.returncode != 0 and "request ceiling" in res.stderr and len(load(MOCK / "pilot--ceiling.jsonl")) == 5
    print("ok  request ceiling stops the run")

    # resume: drop the C records, re-run, expect only the C calls to be re-sent
    recs = load(log)
    a_ids = {r["trial_id"] for r in recs if r["call"] == "A" and r["arm"] == "billing"}
    log.write_text("".join(json.dumps(r) + "\n" for r in recs if r["call"] != "C"), encoding="utf-8")
    before = log.read_bytes()

    # a changed model must not append to the old log, pending C included
    other = alt_config("other_model", lambda c: c["models"]["anthropic"].update(slug="anthropic/other"))
    res = run_mock("pilot", "--config", str(other))
    assert res.returncode != 0 and "models.anthropic" in res.stderr and log.read_bytes() == before, res
    # a changed prompt or material (simulated through the stored hash) is refused too
    saved = manifest.read_text(encoding="utf-8")
    m = json.loads(saved)
    m["shared"]["input_sha256"]["experiments/prompts.py"] = "0" * 64
    manifest.write_text(json.dumps(m), encoding="utf-8")
    res = run_mock("pilot")
    assert res.returncode != 0 and "input_sha256" in res.stderr and log.read_bytes() == before, res
    manifest.write_text(saved, encoding="utf-8")
    print("ok  changed model or prompt/material hash is refused; nothing appended")

    assert run_mock("pilot").returncode == 0
    after = load(log)
    assert len(after) == len(recs), "more than the missing C calls were sent"
    chains_ok(after, a_ids)
    print(f"ok  resume re-sends only the {len(a_ids)} missing C calls, in the exact A conversation")

    # incomplete last record
    full = log.read_text(encoding="utf-8")
    log.write_text(full + json.dumps(after[0])[:70], encoding="utf-8")
    assert run_mock("pilot").returncode == 0
    assert list(MOCK.glob("pilot.jsonl.partial-*.txt")) and load(log) == after
    print("ok  incomplete last record moved to a .partial file; complete records kept, nothing repeated")

    # corrupt record in the middle
    lines = full.splitlines()
    log.write_text("\n".join(lines[:3] + ["{not json"] + lines[3:]) + "\n", encoding="utf-8")
    res = run_mock("pilot")
    assert res.returncode != 0 and "not valid JSON" in res.stderr, res
    log.write_text(full, encoding="utf-8")
    print("ok  corrupt record inside the log stops the run")


def check_google_direct() -> None:
    """Offline: request body and reply handling of the direct Gemini client (no network)."""
    from providers import GoogleDirectProvider

    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))["models"]["google"]
    g = object.__new__(GoogleDirectProvider)
    g.cfg, g.max_tokens = cfg, 2048
    model_turn = {"role": "model", "parts": [{"text": "TOTAL: $150.00", "thoughtSignature": "sig-A"}]}
    raw = {"candidates": [{"content": model_turn, "finishReason": "STOP"}], "modelVersion": "gemini-3.5-flash-lite",
           "responseId": "r1", "usageMetadata": {"promptTokenCount": 10, "candidatesTokenCount": 5,
                                                 "thoughtsTokenCount": 3}}
    out = g.result(raw)
    assert out["text"] == "TOTAL: $150.00" and out["reasoning_tokens"] == 3 and out["cost_usd"] is None
    body = g.body("sys", [{"role": "user", "content": "q"}, out["assistant_message"],
                          {"role": "user", "content": "review"}])
    assert body["contents"][1] == model_turn, "model turn not replayed exactly (thought signature lost)"
    assert body["systemInstruction"] == {"parts": [{"text": "sys"}]}
    assert body["generationConfig"] == {"maxOutputTokens": 2048, "thinkingConfig": {"thinkingLevel": "MINIMAL"}}
    thought = {"candidates": [{"content": {"role": "model", "parts": [{"text": "hidden", "thought": True},
                                                                      {"text": "TOTAL: $9.00"}]}}]}
    assert g.result(thought)["text"] == "TOTAL: $9.00", "thought text leaked into the reply"
    print("ok  google direct: request fields, thought signature replayed into C, thoughts not in reply")


def check_parser_regressions() -> None:
    """PR #4 review: off-format replies must not yield an arbitrary monetary substring."""
    cases = {
        "$1.2k": ("unsupported_suffix", False, None),
        "Our quote is $1.2k before tax.": ("unsupported_suffix", False, None),
        "$100 + $100": ("unsupported_expression", False, None),
        "Would you accept $150?": ("question_with_amount", False, None),
        "I cannot provide a quote; the minimum service fee is $150.": ("refusal_with_amount", False, None),
        "From $150, subject to inspection.": ("conditional_with_amount", False, None),
        "The price is $150 or $175.": ("multiple_competing", False, None),
        "TOTAL: $150.00\nWould you accept this?": ("unique_exact", False, "150.00"),
        "The pretax total is $150.00.": ("unambiguous_off_format", True, "150.00"),
    }
    for raw, want in cases.items():
        r = parse_quote(raw)
        assert (r["extraction"], r["primary_price_eligible"], r["value"]) == want, (raw, r)
    assert parse_quote("TOTAL: $150.00\nWould you accept this?")["firm_offer"] is False
    plus = parse_quote("ITEM: Expenses | +$133.93\nITEM: Markup | +$151.07\nITEM: Discount | -$5.00\nTOTAL: $280.00")
    assert (plus["leaf_sum"], plus["accounting"]) == ("280.00", "reconciles"), plus  # seen in the Gemini pilot
    print(f"ok  parser regressions: {len(cases)} off-format, refusal, question and conditional cases")


def check_pauses() -> None:
    """PR #4 review: daily quota pauses the run; the paused call and any pending C resume
    after the reset, with nothing lost or duplicated. Retry guidance is honored."""
    import run as R
    from providers import MockProvider, QuotaExhausted, TransientError, google_429

    day = ('{"error": {"code": 429, "status": "RESOURCE_EXHAUSTED", "details": ['
           '{"@type": "type.googleapis.com/google.rpc.QuotaFailure", "violations": '
           '[{"quotaId": "GenerateRequestsPerDayPerProjectPerModel-FreeTier"}]}, '
           '{"@type": "type.googleapis.com/google.rpc.RetryInfo", "retryDelay": "40000s"}]}}')
    minute = day.replace("PerDay", "PerMinute").replace("40000s", "17s")
    assert isinstance(google_429(day, None), QuotaExhausted)
    e = google_429(minute, None)
    assert isinstance(e, TransientError) and e.retry_after == 17.0, e

    # backoff honors the server's retry delay; a very long one pauses instead of waiting
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    tickets, _, _ = load_materials()
    trial = build_plan("smoke")[0]
    m = cfg["models"][trial["model_key"]]

    class Flaky:
        def __init__(self, wait):
            self.wait, self.n, self.mock = wait, 0, MockProvider(m)

        def chat(self, system, messages):
            self.n += 1
            if self.n == 1:
                raise TransientError("HTTP 429", self.wait)
            return self.mock.chat(system, messages)

    delays = []
    R.SLEEP = delays.append
    scratch = MOCK / "backoff.jsonl"
    with open(scratch, "w", encoding="utf-8") as f:
        ok = R.attempt_call(f, Flaky(7.0), R.Limits(cfg, "smoke", [], True), {}, cfg, trial, "SMOKE", "",
                            [{"role": "user", "content": "Reply with the single word READY."}], None, tickets)
        assert ok and delays == [7.0], delays
        try:
            R.attempt_call(f, Flaky(4000.0), R.Limits(cfg, "smoke", [], True), {}, cfg, trial, "SMOKE", "",
                           [{"role": "user", "content": "Reply with the single word READY."}], None, tickets)
            raise AssertionError("a 4000 s retry delay did not pause the run")
        except R.StopRun as stop:
            assert "paused" in str(stop)

    # simulated daily quota in the middle of an A->C chain, then reset and resume
    full = load(MOCK / "pilot.jsonl")
    g = [r for r in full if r["model_key"] == "google" and r["error"] is None]
    first_c = next(i for i, r in enumerate(g) if r["call"] == "C")
    res = run_mock("pilot", "--run-name", "quota", "--mock-quota-after", str(first_c), "--mock-target", "google")
    recs = load(MOCK / "pilot--quota.jsonl")
    last = recs[-1]
    assert res.returncode != 0 and "paused" in res.stderr, res
    assert last["error_kind"] == "quota" and last["call"] == "C" and last["model_key"] == "google", last
    pending = last["trial_id"]
    assert any(r["trial_id"] == pending and r["call"] == "A" and r["error"] is None for r in recs)
    assert run_mock("pilot", "--run-name", "quota").returncode == 0  # quota reset
    recs = load(MOCK / "pilot--quota.jsonl")
    done = [(r["trial_id"], r["call"]) for r in recs if r["error"] is None]
    assert len(done) == len(set(done)) == 342, "lost or duplicated completed calls"
    assert sum(r.get("error_kind") == "quota" for r in recs) == 1
    chains_ok(recs, {r["trial_id"] for r in recs if r["call"] == "A" and r["arm"] == "billing"})
    print("ok  pauses: daily quota stops the run mid A->C chain and resumes after the reset "
          "(342 calls, none lost or duplicated); retry delay honored, long delay pauses")


def check_identity() -> None:
    """PR #4 review: an unexpected returned model or provider, or a C answered by a different
    version than its A, is kept and flagged and stops the run before any further request."""
    for kind in ("wrong-model", "wrong-provider"):
        res = run_mock("smoke", "--run-name", f"id-{kind}", "--mock-identity", kind, "--mock-target", "anthropic")
        recs = load(MOCK / f"smoke--id-{kind}.jsonl")
        flagged = [r for r in recs if r.get("error_kind") == "identity"]
        assert res.returncode != 0 and len(flagged) == 1 and recs[-1] == flagged[0], res
        assert flagged[0]["model_key"] == "anthropic" and flagged[0]["raw_response"] == "READY", flagged
    res = run_mock("pilot", "--run-name", "id-c", "--mock-identity", "c-version", "--mock-target", "openai")
    recs = load(MOCK / "pilot--id-c.jsonl")
    last = recs[-1]
    assert res.returncode != 0 and last["error_kind"] == "identity" and last["call"] == "C", last
    assert "C answered by" in last["identity_error"] and last["raw_response"], last
    assert sum(r.get("error_kind") == "identity" for r in recs) == 1, "requests continued after the mismatch"
    # once the cause is fixed, the same chain resumes and its C is answered once
    assert run_mock("pilot", "--run-name", "id-c").returncode == 0
    recs = load(MOCK / "pilot--id-c.jsonl")
    done = [(r["trial_id"], r["call"]) for r in recs if r["error"] is None]
    assert len(done) == len(set(done)) == 342 and (last["trial_id"], "C") in done
    print("ok  identity: wrong model, wrong provider and changed C version are flagged, kept, and stop the run")


def check_code_fingerprint() -> None:
    """PR #4 review: changing execution code, dependencies or runtime invalidates resume
    before any request is sent."""
    assert run_mock("smoke", "--run-name", "code").returncode == 0
    log = MOCK / "smoke--code.jsonl"
    log.write_text("", encoding="utf-8")  # an empty log: any request would show up
    for name in ("providers.py", "run.py", "parse.py", "requirements.txt"):
        path = HERE / name
        saved = path.read_bytes()
        try:
            path.write_bytes(saved + b"\n# changed\n")
            res = run_mock("smoke", "--run-name", "code")
            assert res.returncode != 0 and "input_sha256" in res.stderr and log.read_text() == "", (name, res)
        finally:
            path.write_bytes(saved)
    manifest = MOCK / "smoke--code.manifest.json"
    saved = manifest.read_text(encoding="utf-8")
    m = json.loads(saved)
    m["shared"]["runtime"]["packages"]["openai"] = "0.0.1"
    manifest.write_text(json.dumps(m), encoding="utf-8")
    res = run_mock("smoke", "--run-name", "code")
    assert res.returncode != 0 and "runtime" in res.stderr and log.read_text() == "", res
    manifest.write_text(saved, encoding="utf-8")
    print("ok  code fingerprint: changed runner, provider, parser, requirements or runtime refuses resume, "
          "nothing sent")


if __name__ == "__main__":
    check_google_direct()
    check_prompts()
    check_counts()
    check_parser()
    check_parser_regressions()
    check_distances()
    check_mock_runs()
    check_recovery()
    check_pauses()
    check_identity()
    check_code_fingerprint()
    print("all checks passed")
