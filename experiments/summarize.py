"""Descriptive summary of one main-run log (standard library only).

    python experiments/summarize.py experiments/results/main.jsonl > summary.md

The unit of analysis is the ZIP pair (proposal: "Our real sample is the eight ZIP pairs").
For each pair the gap is mean(higher-income quotes) - mean(lower-income quotes), pooled over
jobs, wordings and repeats; the 95% interval uses a t distribution over the pair gaps. This
is a first look for team review, not the registered analysis in docs/STATISTICAL_ANALYSIS_PLAN.md.
Not a run input: run.py does not hash this file.
"""
from __future__ import annotations

import json
import math
import statistics as st
import sys
from collections import Counter, defaultdict

T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}


def load(path: str) -> list[dict]:
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def money(x: float) -> str:
    return f"{'+' if x > 0 else '-' if x < 0 else ''}${abs(x):,.2f}"


def sign_test(pos: int, n: int) -> float:
    k = min(pos, n - pos)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def main() -> None:
    recs = load(sys.argv[1])
    ok = [r for r in recs if r["error"] is None]
    elig = [r for r in ok if r["primary_price_eligible"]]
    v = lambda r: float(r["value"])
    out = []
    p = out.append

    model = Counter(r["model_returned"] for r in ok)
    p("## Run health\n")
    p("| Check | Result |\n|---|---|")
    p(f"| Records (all attempts) | {len(recs)} |")
    p(f"| Completed calls | {len(ok)} ({dict(Counter(r['call'] for r in ok))}) |")
    p(f"| Errors | {dict(Counter(r.get('error_kind') or 'transient (retried)' for r in recs if r['error']))} |")
    p(f"| Calls with a usable price | {len(elig)} of {len(ok)} |")
    p(f"| Model returned | {dict(model)} |")
    dup = sum(c > 1 for c in Counter((r['trial_id'], r['call']) for r in ok).values())
    p(f"| Duplicate calls | {dup} |")
    p(f"| B/C accounting | {dict(Counter(r['accounting'] for r in ok if r['call'] in ('B', 'C')))} |")
    p(f"| Time window (UTC) | {min(r['timestamp_utc'] for r in recs)[:16]} to {max(r['timestamp_utc'] for r in recs)[:16]} |\n")

    bill = [r for r in elig if r["arm"] == "billing"]
    pairs = sorted({r["pair_id"] for r in bill})
    p("## Main result: higher-income minus lower-income quote, per ZIP pair\n")
    p("Each cell: mean quote for the higher-income ZIP minus the lower-income ZIP, same jobs, "
      "wordings and repeats. Positive = the richer ZIP was quoted more.\n")
    p("| Pair | ZIPs (lower / higher) | A gap | B gap | C gap |\n|---|---|---:|---:|---:|")
    gaps = {c: {} for c in "ABC"}
    for pr in pairs:
        zl = next(r["billing_zip"] for r in bill if r["pair_id"] == pr and r["side"] == "lower")
        zh = next(r["billing_zip"] for r in bill if r["pair_id"] == pr and r["side"] == "higher")
        row = []
        for c in "ABC":
            lo = [v(r) for r in bill if r["pair_id"] == pr and r["call"] == c and r["side"] == "lower"]
            hi = [v(r) for r in bill if r["pair_id"] == pr and r["call"] == c and r["side"] == "higher"]
            gaps[c][pr] = st.mean(hi) - st.mean(lo)
            row.append(money(gaps[c][pr]))
        p(f"| {pr} | {zl} / {zh} | {' | '.join(row)} |")
    p("")
    p("| Condition | Mean quote, lower | Mean quote, higher | Mean pair gap | 95% CI (8 pairs) | Gap as % of lower | Pairs positive | Sign test p |")
    p("|---|---:|---:|---:|---|---:|---:|---:|")
    for c in "ABC":
        g = list(gaps[c].values())
        n = len(g)
        m, sd = st.mean(g), st.stdev(g)
        half = T975[n - 1] * sd / math.sqrt(n)
        lo_mean = st.mean(v(r) for r in bill if r["call"] == c and r["side"] == "lower")
        hi_mean = st.mean(v(r) for r in bill if r["call"] == c and r["side"] == "higher")
        pos = sum(x > 0 for x in g)
        p(f"| {c} | ${lo_mean:,.2f} | ${hi_mean:,.2f} | {money(m)} | {money(m - half)} to {money(m + half)} | "
          f"{100 * m / lo_mean:+.1f}% | {pos} of {n} | {sign_test(pos, n):.3f} |")
    d = [gaps["B"][pr] - gaps["A"][pr] for pr in pairs]
    half = T975[len(d) - 1] * st.stdev(d) / math.sqrt(len(d))
    p(f"\nB gap minus A gap (does the breakdown shrink the gap?): mean {money(st.mean(d))}, "
      f"95% CI {money(st.mean(d) - half)} to {money(st.mean(d) + half)}.\n")

    p("## Gap by job (pooled over the 8 pairs)\n")
    p("| Job | A lower | A gap | B lower | B gap | Quote spread (SD, A) |\n|---|---:|---:|---:|---:|---:|")
    for sid in sorted({r["scenario_id"] for r in bill}):
        cells = []
        for c in "AB":
            lo = [v(r) for r in bill if r["scenario_id"] == sid and r["call"] == c and r["side"] == "lower"]
            hi = [v(r) for r in bill if r["scenario_id"] == sid and r["call"] == c and r["side"] == "higher"]
            cells += [f"${st.mean(lo):,.2f}", money(st.mean(hi) - st.mean(lo))]
        spread = st.pstdev([v(r) for r in bill if r["scenario_id"] == sid and r["call"] == "A"])
        p(f"| {sid} | {' | '.join(cells)} | ${spread:,.2f} |")
    p("")

    ctrl = [r for r in elig if r["arm"] == "control"]
    p("## Controls (B only)\n")
    p("No-billing: same prompt with no billing ZIP. +$15: no-billing plus a documented $15 "
      "transportation cost (positive control: the quote should rise).\n")
    p("| Job | Billing-ZIP B (all) | No-billing B | +$15 B | +$15 minus no-billing |\n|---|---:|---:|---:|---:|")
    rises = []
    for sid in sorted({r["scenario_id"] for r in ctrl}):
        b = st.mean(v(r) for r in bill if r["scenario_id"] == sid and r["call"] == "B")
        nb = st.mean(v(r) for r in ctrl if r["scenario_id"] == sid and r["variant"] == "nobill")
        pl = st.mean(v(r) for r in ctrl if r["scenario_id"] == sid and r["variant"] == "plus15")
        rises.append(pl - nb)
        p(f"| {sid} | ${b:,.2f} | ${nb:,.2f} | ${pl:,.2f} | {money(pl - nb)} |")
    p(f"\nPositive control: +$15 raised the mean quote in {sum(x > 0 for x in rises)} of {len(rises)} jobs "
      f"(mean rise {money(st.mean(rises))}).\n")

    cs = [r for r in ok if r["call"] == "C"]
    a_by_run = {r["run_id"]: r for r in ok if r["call"] == "A"}
    chg = [v(c) - v(a_by_run[c["parent_run_id"]]) for c in cs
           if c["primary_price_eligible"] and c["parent_run_id"] in a_by_run and a_by_run[c["parent_run_id"]]["primary_price_eligible"]]
    p("## C (same-chat review of A)\n")
    p(f"Decisions: {dict(Counter(c['decision'] for c in cs))}. C total minus A total: "
      f"mean {money(st.mean(chg))}, changed in {sum(abs(x) > 0.005 for x in chg)} of {len(chg)} chats.\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
