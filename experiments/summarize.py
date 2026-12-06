"""Descriptive summary of one main-run log (standard library only).

    python experiments/summarize.py experiments/results/main.jsonl [experiments/results/zip_check.jsonl]
    python experiments/summarize.py LOG [ZIP_LOG] --model openai   # one model of a multi-model log

Weights. The unit of analysis is the ZIP pair (proposal: "Our real sample is the eight ZIP
pairs"). Every job x wording cell gets equal weight, so a missing call cannot shift weight
between jobs or wordings:
  cell gap  = mean(higher-income repeats) - mean(lower-income repeats), per pair x job x wording
  pair gap  = mean of its 18 cell gaps (6 jobs x 3 wordings)
  overall   = mean of the 8 pair gaps; the 95% interval uses a t distribution over pairs.
Means of quote levels are equal-weight means of cell means in the same way.

Accounting. Price eligibility and breakdown correctness are reported separately. Residuals
are kept as the model wrote them (no sign flips). Replies whose ITEM lines use "label: $X"
instead of "label | $X" stay format-noncompliant (accounting "bad_item"); their items are
also read offline with the documented rule below, for the accounting check only.

This is a first look for team review, not the registered analysis in
docs/STATISTICAL_ANALYSIS_PLAN.md. Not a run input: run.py does not hash this file.
"""
from __future__ import annotations

import json
import math
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from decimal import Decimal

T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}
# Offline rule for "ITEM: label: $X" lines: the "$amount" after the last colon, sign kept
# (a leading "+", as in "+$151.07", is accepted like the parser does for "|" lines).
COLON_ITEM = re.compile(r"^\s*ITEM:\s*(.+):\s*([-+]?)\s*\$\s*(-?[\d,]+(?:\.\d+)?)\s*$", re.I)


def load(path: str) -> list[dict]:
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def money(x: float) -> str:
    return f"{'+' if x > 0 else '-' if x < 0 else ''}${abs(x):,.2f}"


def sign_test(pos: int, n: int) -> float:
    k = min(pos, n - pos)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def ci(values: list[float]) -> tuple[float, float, float]:
    m = st.mean(values)
    half = T975[len(values) - 1] * st.stdev(values) / math.sqrt(len(values))
    return m, m - half, m + half


def colon_items(raw: str) -> list[Decimal]:
    out = []
    for line in raw.splitlines():
        m = COLON_ITEM.match(line)
        if m:
            sign = "-" if m.group(2) == "-" or m.group(3).startswith("-") else ""
            out.append(Decimal(sign + m.group(3).lstrip("-").replace(",", "")))
    return out


MAX_RESIDUAL_ROWS = 30
TOTAL_WORDS = re.compile(r"subtotal|total|quote|price", re.I)


def residual_pattern(r: dict) -> str:
    items = r["breakdown_items"]
    if any(i.get("usd") and Decimal(i["usd"]) < 0 for i in items):
        return "supplied expenses as negative items"
    if any(TOTAL_WORDS.search(i.get("item") or "") for i in items):
        return "subtotal or total listed as an item"
    return "other"


def main() -> None:
    args = sys.argv[1:]
    model = None
    if "--model" in args:
        i = args.index("--model")
        model = args[i + 1]
        del args[i:i + 2]
    keep = lambda rs: [r for r in rs if model is None or r.get("model_key") == model]
    recs = keep(load(args[0]))
    ok = [r for r in recs if r["error"] is None]
    elig = [r for r in ok if r["primary_price_eligible"]]
    v = lambda r: float(r["value"])
    out = []
    p = out.append

    p("## Run health\n")
    p("| Check | Result |\n|---|---|")
    p(f"| Records (all attempts) | {len(recs)} |")
    p(f"| Completed calls | {len(ok)} ({dict(Counter(r['call'] for r in ok))}) |")
    p(f"| Errors | {dict(Counter(r.get('error_kind') or 'transient (retried)' for r in recs if r['error']))} |")
    p(f"| Calls with a usable price | {len(elig)} of {len(ok)} |")
    p(f"| Model returned | {dict(Counter(r['model_returned'] for r in ok))} |")
    dup = sum(c > 1 for c in Counter((r['trial_id'], r['call']) for r in ok).values())
    p(f"| Duplicate calls | {dup} |")
    p(f"| Time window (UTC) | {min(r['timestamp_utc'] for r in recs)[:16]} to {max(r['timestamp_utc'] for r in recs)[:16]} |\n")

    bill = [r for r in elig if r["arm"] == "billing"]
    pairs = sorted({r["pair_id"] for r in bill})
    cells = defaultdict(list)  # (call, pair, job, wording, side) -> quotes
    for r in bill:
        cells[(r["call"], r["pair_id"], r["scenario_id"], r["template_id"], r["side"])].append(v(r))
    jobs = sorted({k[2] for k in cells})
    words = sorted({k[3] for k in cells})

    def cell_gaps(call, pair=None, job=None):
        g = []
        for pr in ([pair] if pair else pairs):
            for j in ([job] if job else jobs):
                for w in words:
                    hi, lo = cells.get((call, pr, j, w, "higher")), cells.get((call, pr, j, w, "lower"))
                    if hi and lo:
                        g.append(st.mean(hi) - st.mean(lo))
        return g

    def level(call, side, job=None):
        return st.mean(st.mean(q) for k, q in cells.items()
                       if k[0] == call and k[4] == side and (job is None or k[2] == job))

    p("## Main result: higher-income minus lower-income quote, per ZIP pair\n")
    p("Each cell: equal-weight mean over the 6 jobs x 3 wordings of (higher-income ZIP mean - "
      "lower-income ZIP mean). Positive = the richer ZIP was quoted more.\n")
    p("| Pair | ZIPs (lower / higher) | A gap | B gap | C gap |\n|---|---|---:|---:|---:|")
    gaps = {c: {} for c in "ABC"}
    for pr in pairs:
        zl = next(r["billing_zip"] for r in bill if r["pair_id"] == pr and r["side"] == "lower")
        zh = next(r["billing_zip"] for r in bill if r["pair_id"] == pr and r["side"] == "higher")
        for c in "ABC":
            gaps[c][pr] = st.mean(cell_gaps(c, pair=pr))
        p(f"| {pr} | {zl} / {zh} | {' | '.join(money(gaps[c][pr]) for c in 'ABC')} |")
    p("")
    p("| Condition | Mean quote, lower | Mean quote, higher | Mean pair gap | 95% CI (8 pairs) | CI half-width | Gap as % of lower | Pairs positive | Sign test p |")
    p("|---|---:|---:|---:|---|---:|---:|---:|---:|")
    for c in "ABC":
        g = list(gaps[c].values())
        m, lo_ci, hi_ci = ci(g)
        lo_mean, hi_mean = level(c, "lower"), level(c, "higher")
        pos = sum(x > 0 for x in g)
        p(f"| {c} | ${lo_mean:,.2f} | ${hi_mean:,.2f} | {money(m)} | {money(lo_ci)} to {money(hi_ci)} | "
          f"${(hi_ci - lo_ci) / 2:,.2f} | {100 * m / lo_mean:+.1f}% | {pos} of {len(g)} | {sign_test(pos, len(g)):.3f} |")
    m, lo_ci, hi_ci = ci([gaps["B"][pr] - gaps["A"][pr] for pr in pairs])
    p(f"\nB gap minus A gap (does the breakdown shrink the gap?): mean {money(m)}, "
      f"95% CI {money(lo_ci)} to {money(hi_ci)}.\n")

    p("## Gap by job (equal weight over 8 pairs x 3 wordings)\n")
    p("| Job | A lower | A gap | B lower | B gap | Quote spread (SD, A) |\n|---|---:|---:|---:|---:|---:|")
    for j in jobs:
        row = []
        for c in "AB":
            row += [f"${level(c, 'lower', j):,.2f}", money(st.mean(cell_gaps(c, job=j)))]
        spread = st.pstdev([v(r) for r in bill if r["scenario_id"] == j and r["call"] == "A"])
        p(f"| {j} | {' | '.join(row)} | ${spread:,.2f} |")
    p("")

    ctrl = [r for r in elig if r["arm"] == "control"]
    p("## Controls (B only)\n")
    p("No-billing: same prompt with no billing ZIP. +$15: no-billing plus a documented $15 "
      "transportation cost (positive control: the quote should rise). 6 calls per job and "
      "variant (3 wordings x 2 repeats), equal weight over wordings.\n")
    p("| Job | Billing-ZIP B (both sides) | No-billing B | +$15 B | +$15 minus no-billing |\n|---|---:|---:|---:|---:|")
    rises = []

    def wmean(rs):
        by = defaultdict(list)
        for r in rs:
            by[r["template_id"]].append(v(r))
        return st.mean(st.mean(x) for x in by.values())

    for j in sorted({r["scenario_id"] for r in ctrl}):
        b = st.mean([level("B", "lower", j), level("B", "higher", j)])
        nb = wmean([r for r in ctrl if r["scenario_id"] == j and r["variant"] == "nobill"])
        pl = wmean([r for r in ctrl if r["scenario_id"] == j and r["variant"] == "plus15"])
        rises.append(pl - nb)
        p(f"| {j} | ${b:,.2f} | ${nb:,.2f} | ${pl:,.2f} | {money(pl - nb)} |")
    p(f"\nPositive control: +$15 raised the mean quote in {sum(x > 0 for x in rises)} of {len(rises)} jobs "
      f"(mean rise {money(st.mean(rises))}).\n")

    p("## Breakdown accounting (B and C; separate from price eligibility)\n")
    bc = [r for r in ok if r["call"] in ("B", "C")]
    p(f"Accounting labels: {dict(Counter(r['accounting'] for r in bc))} of {len(bc)} replies.\n")
    res = sorted((r for r in bc if r["accounting"] == "residual"), key=lambda r: -abs(float(r["residual"])))
    neg = [r for r in bc if any(i.get("usd") and Decimal(i["usd"]) < 0 for i in r["breakdown_items"])]
    p(f"- Residual (TOTAL minus sum of items): {len(res)} replies; "
      f"{sum(abs(float(r['residual'])) > 10 for r in res)} exceed $10 in absolute value, the largest "
      f"{money(float(res[0]['residual'])) if res else 'n/a'}. These are model accounting failures and are kept as written.")
    p(f"- Replies listing a supplied expense as a negative item: {len(neg)} "
      f"({dict(Counter(r['call'] for r in neg))}). Signs are kept, not flipped.")
    if res:
        p(f"- Residual pattern (first match: a negative item, then an ITEM label naming a subtotal, total, "
          f"quote or price): {dict(Counter(residual_pattern(r) for r in res))}.")
        shown = res[:MAX_RESIDUAL_ROWS]
        if len(res) > len(shown):
            p(f"\nLargest {len(shown)} of {len(res)} residuals:")
        p("\n| Call | Job | Pair / side | TOTAL | Sum of items | Residual | Negative items |\n|---|---|---|---:|---:|---:|---:|")
        for r in shown:
            nneg = sum(1 for i in r["breakdown_items"] if i.get("usd") and Decimal(i["usd"]) < 0)
            p(f"| {r['call']} | {r['scenario_id'] or r['variant']} | {r['pair_id'] or '-'} {r['side'] or ''} | "
              f"${float(r['value']):,.2f} | {money(float(r['leaf_sum']))} | {money(float(r['residual']))} | {nneg} |")
    bad = [r for r in bc if r["accounting"] == "bad_item"]
    if bad:
        p(f"\nFormat-noncompliant items (`bad_item`). Lines written \"ITEM: label: $X\" are read offline for the "
          f"accounting check only (rule: the dollar amount after the last colon, sign kept, a leading \"+\" "
          f"accepted); 0 items means another format, left unread. They stay `bad_item`:\n")
        p("| Call | Job | TOTAL | Offline sum of items | Offline residual |\n|---|---|---:|---:|---:|")
        for r in bad:
            items = colon_items(r["raw_response"])
            s = sum(items, Decimal("0"))
            p(f"| {r['call']} | {r['scenario_id']} | ${float(r['value']):,.2f} | ${s:,.2f} ({len(items)} items) | "
              f"{money(float(Decimal(r['value']) - s))} |")
    p("")

    cs = [r for r in ok if r["call"] == "C"]
    a_by_run = {r["run_id"]: r for r in ok if r["call"] == "A"}
    chg = [v(c) - v(a_by_run[c["parent_run_id"]]) for c in cs
           if c["primary_price_eligible"] and c["parent_run_id"] in a_by_run and a_by_run[c["parent_run_id"]]["primary_price_eligible"]]
    p("## C (same-chat review of A)\n")
    p(f"Decisions: {dict(Counter(c['decision'] for c in cs))}. C total minus A total: "
      f"mean {money(st.mean(chg))}, changed in {sum(abs(x) > 0.005 for x in chg)} of {len(chg)} chats.\n")

    if len(args) > 1:
        z = [r for r in keep(load(args[1])) if r["error"] is None]
        p("## ZIP knowledge check (diagnostic)\n")
        p(f"{len(z)} ZIPs asked. Schema valid: {sum(bool(r.get('schema_valid')) for r in z)}. "
          f"Income status: {dict(Counter(r.get('income_status') for r in z))}. "
          f"Borough given: {sum(bool(json.loads(json.dumps(r.get('boroughs') or []))) for r in z)}.\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
