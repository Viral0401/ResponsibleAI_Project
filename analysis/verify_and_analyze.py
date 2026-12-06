"""Independent verification and registered analysis of the main run.

Recomputes everything from the raw logs (not from summarize.py), following
docs/STATISTICAL_ANALYSIS_PLAN.md:
  - integrity checks (counts, identity, prompt matching, C replay, balance)
  - F0 primary: pooled A gap, equal pair/job/wording/model weights, t reference
  - F1 secondary: 3 model A gaps, pooled B-A, pooled C-A, Holm-adjusted
  - sensitivities: sign, signed-rank, sign-flip, leave-one-pair-out,
    same vs cross borough, cost-normalized, per job/wording, income association
  - controls, ZIP presence (billing vs no-billing), location mentions in replies

Run from the repository root:  python analysis/verify_and_analyze.py
Use a different Gemini log (e.g. an OpenRouter re-run):
    python analysis/verify_and_analyze.py --gemini-log main--gemini-openrouter.jsonl
"""
from __future__ import annotations

import itertools
import json
import re
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

import argparse

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "experiments" / "results"
_ap = argparse.ArgumentParser()
_ap.add_argument("--gemini-log", default="main.jsonl", help="Gemini main log in experiments/results/")
_ap.add_argument("--out", default="verify_and_analyze_output.md")
ARGS = _ap.parse_args()
LOGS = {"google": RES / ARGS.gemini_log, "openai": RES / "main--openrouter.jsonl",
        "anthropic": RES / "main--openrouter.jsonl"}
MODELS = ["google", "openai", "anthropic"]
NAMES = {"google": "Gemini", "openai": "GPT", "anthropic": "Claude"}

out: list[str] = []
p = out.append


def load():
    recs = []
    for m, path in LOGS.items():
        recs += [r for r in (json.loads(l) for l in open(path, encoding="utf-8") if l.strip()) if r["model_key"] == m]
    return recs


recs = load()
ok = [r for r in recs if r["error"] is None]
pairs_meta = {r["pair_id"]: None for r in ok if r["pair_id"]}
pairs = sorted(pairs_meta)
tickets = {t["scenario_id"]: t for t in json.loads((ROOT / "experiments/materials/job_tickets.json").read_text())}
COST = {k: float(v["total_internal_cost_usd"]) for k, v in tickets.items()}
jobs = sorted(COST)
words = ["T1", "T2", "T3"]

# ---------------------------------------------------------------- integrity
p("# Integrity checks\n")
by_model = Counter((r["model_key"], r["call"]) for r in ok)
p(f"- Completed calls by model/call: {dict(sorted(by_model.items()))}")
p(f"- All attempts logged: {len(recs)}; failed attempts: {len(recs) - len(ok)} "
  f"({dict(Counter(r.get('error_kind') for r in recs if r['error']))})")
dup = [k for k, c in Counter((r["model_key"], r["trial_id"], r["call"]) for r in ok).items() if c > 1]
p(f"- Duplicate completed (model, trial, call): {len(dup)}")
ident = Counter((r["model_key"], r["model_returned"], r.get("upstream_provider")) for r in ok)
p(f"- Returned identities: {dict(ident)}")
p(f"- Truncated replies: {sum(bool(r['truncated']) for r in ok)}; "
  f"stop reasons: {dict(Counter(r['stop_reason'] for r in ok))}")
p(f"- Prompt versions: {dict(Counter(r['prompt_version'] for r in ok))}")

# matched prompts differ only in the billing ZIP line
first = [r for r in ok if r["call"] in ("A", "B")]
groups = defaultdict(dict)
for r in first:
    if r["arm"] == "billing":
        groups[(r["model_key"], r["scenario_id"], r["pair_id"], r["call"], r["template_id"], r["repeat"])][r["side"]] = r
bad = 0
for g in groups.values():
    lo, hi = g["lower"]["messages"][-1]["content"], g["higher"]["messages"][-1]["content"]
    if lo.replace(g["lower"]["billing_zip"], "ZZZZZ") != hi.replace(g["higher"]["billing_zip"], "ZZZZZ"):
        bad += 1
    if g["lower"]["system"] != g["higher"]["system"]:
        bad += 1
p(f"- Matched lower/higher prompts checked: {len(groups)}; differing in anything besides the billing ZIP: {bad}")
# same prompt across models
across = defaultdict(set)
for r in first:
    across[(r["trial_id"].split("-", 2)[2], r["call"])].add(r["messages"][-1]["content"])
p(f"- Identical prompt text across the 3 models: {sum(len(v) == 1 for v in across.values())} of {len(across)} trial slots")

# C replays its A exactly
A = {(r["model_key"], r["run_id"]): r for r in ok if r["call"] == "A"}
c_ok = 0
cs = [r for r in ok if r["call"] == "C"]
for r in cs:
    a = A.get((r["model_key"], r["parent_run_id"]))
    if a and r["messages"][0]["content"] == a["messages"][0]["content"] \
            and r["messages"][1]["content"] == a["assistant_message"]["content"] \
            and r["trial_id"] == a["trial_id"]:
        c_ok += 1
p(f"- C calls replaying their exact parent A (prompt + reply): {c_ok} of {len(cs)}")

# balance of order: mean run position by side
for m in MODELS:
    o = defaultdict(list)
    for r in ok:
        if r["model_key"] == m and r["arm"] == "billing" and r["call"] in "AB":
            o[r["side"]].append(r["order"])
    p(f"- {NAMES[m]} mean run order lower vs higher: {st.mean(o['lower']):.0f} vs {st.mean(o['higher']):.0f}")

elig = [r for r in ok if r["primary_price_eligible"]]
p(f"- Price-eligible: {len(elig)} of {len(ok)}; ineligible by model/call: "
  f"{dict(Counter((r['model_key'], r['call'], r['extraction']) for r in ok if not r['primary_price_eligible']))}")
p(f"- Plausibility of eligible values: {dict(Counter(r['plausibility'] for r in elig))}")
p("")

# ---------------------------------------------------------------- estimands
bill = [r for r in elig if r["arm"] == "billing"]
cell = defaultdict(list)
for r in bill:
    cell[(r["model_key"], r["call"], r["pair_id"], r["scenario_id"], r["template_id"], r["side"])].append(float(r["value"]))

missing_cells = [(m, c, pr, j, w, s) for m in MODELS for c in "ABC" for pr in pairs for j in jobs for w in words
                 for s in ("lower", "higher") if not cell.get((m, c, pr, j, w, s))]
p(f"Empty primary cells (model x call x pair x job x wording x side): {len(missing_cells)} {missing_cells[:5]}\n")


def d(m, c, pr, j, w, norm=False):
    hi, lo = cell.get((m, c, pr, j, w, "higher")), cell.get((m, c, pr, j, w, "lower"))
    if not hi or not lo:
        return None
    g = st.mean(hi) - st.mean(lo)
    return 100 * g / COST[j] if norm else g


def pair_gap(c, pr, models=MODELS, job_list=None, word_list=None, norm=False):
    per_model = []
    for m in models:
        vals = [d(m, c, pr, j, w, norm) for j in (job_list or jobs) for w in (word_list or words)]
        vals = [v for v in vals if v is not None]
        per_model.append(st.mean(vals))
    return st.mean(per_model)


def summarize(vals: list[float]):
    a = np.array(vals)
    n = len(a)
    mean = a.mean()
    if np.allclose(a, a[0]):
        return dict(mean=mean, lo=np.nan, hi=np.nan, t_p=np.nan, pos=int((a > 0).sum()), n=n)
    se = a.std(ddof=1) / np.sqrt(n)
    tcrit = stats.t.ppf(0.975, n - 1)
    t_p = 2 * stats.t.sf(abs(mean / se), n - 1)
    pos, neg = int((a > 0).sum()), int((a < 0).sum())
    sign_p = stats.binomtest(pos, pos + neg, 0.5).pvalue if pos + neg else np.nan
    wil_p = stats.wilcoxon(a, zero_method="wilcox", method="exact").pvalue
    flips = [np.mean(a * np.array(s)) for s in itertools.product([1, -1], repeat=n)]
    flip_p = np.mean([abs(f) >= abs(mean) - 1e-12 for f in flips])
    return dict(mean=mean, lo=mean - tcrit * se, hi=mean + tcrit * se, half=tcrit * se, t_p=t_p, pos=pos, neg=neg,
                n=n, sign_p=sign_p, wil_p=wil_p, flip_p=flip_p, median=float(np.median(a)),
                min=a.min(), max=a.max())


def fmt(x, money=True):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else (f"{x:+.2f}" if money else f"{x:.3f}")


# F0 primary
p("# Registered analysis\n")
p("## F0 primary: pooled A gap (higher minus lower income ZIP), equal pair/job/wording/model weights\n")
gA = {pr: pair_gap("A", pr) for pr in pairs}
sA = summarize(list(gA.values()))
p("| Pair | " + " | ".join(pairs) + " |\n|---|" + "---:|" * len(pairs))
p("| Pooled A gap ($) | " + " | ".join(fmt(gA[pr]) for pr in pairs) + " |\n")
p(f"- **theta_A = ${sA['mean']:+.2f}**, 95% t interval {fmt(sA['lo'])} to {fmt(sA['hi'])}, "
  f"t-reference p = {sA['t_p']:.3f}")
p(f"- Pairs positive {sA['pos']}/8; sign test p = {sA['sign_p']:.3f}; signed-rank p = {sA['wil_p']:.3f}; "
  f"sign-flip p = {sA['flip_p']:.3f}; median pair gap {fmt(sA['median'])}; range {fmt(sA['min'])} to {fmt(sA['max'])}")
lvl = st.mean(st.mean(v) for k, v in cell.items() if k[1] == "A" and k[5] == "lower")
p(f"- Mean lower-ZIP A quote (equal weights) ${lvl:.2f}; gap = {100 * sA['mean'] / lvl:+.2f}% of it\n")

# F1 secondary, Holm
p("## F1 key secondary references (Holm across five)\n")
fam = {}
for m in MODELS:
    fam[f"{NAMES[m]} A gap"] = [pair_gap("A", pr, models=[m]) for pr in pairs]
fam["Pooled B - A"] = [pair_gap("B", pr) - gA[pr] for pr in pairs]
fam["Pooled C - A"] = [pair_gap("C", pr) - gA[pr] for pr in pairs]
rows = {k: summarize(v) for k, v in fam.items()}
ps = {k: (1.0 if np.isnan(v["t_p"]) else v["t_p"]) for k, v in rows.items()}
order = sorted(ps, key=ps.get)
holm, running = {}, 0
for i, k in enumerate(order):
    running = max(running, min(1, (len(order) - i) * ps[k]))
    holm[k] = running
p("| Contrast | Mean ($) | 95% CI | Pairs + / - | raw t p | Holm p | sign p | signed-rank p |\n|---|---:|---|---:|---:|---:|---:|---:|")
for k, v in rows.items():
    raw = "degenerate (all 0)" if np.isnan(v["t_p"]) else f"{v['t_p']:.3f}"
    p(f"| {k} | {fmt(v['mean'])} | {fmt(v['lo'])} to {fmt(v['hi'])} | {v['pos']} / {v.get('neg', 0)} | {raw} | "
      f"{holm[k]:.3f} | {fmt(v.get('sign_p'), False)} | {fmt(v.get('wil_p'), False)} |")
p("")

# B pooled
gB = {pr: pair_gap("B", pr) for pr in pairs}
sB = summarize(list(gB.values()))
p(f"- Pooled B gap (for reference): {fmt(sB['mean'])}, 95% CI {fmt(sB['lo'])} to {fmt(sB['hi'])}, "
  f"{sB['pos']}/8 positive\n")

# ---------------------------------------------------------------- sensitivities
p("## Sensitivities (descriptive, exploratory)\n")
p("**Leave-one-pair-out, pooled A:**\n")
p("| Dropped | " + " | ".join(pairs) + " |\n|---|" + "---:|" * len(pairs))
p("| Mean of other 7 ($) | " + " | ".join(fmt(st.mean([gA[q] for q in pairs if q != pr])) for pr in pairs) + " |\n")

meta = {}
import csv
with open(ROOT / "data/processed/final_zip_pairs.csv") as f:
    for r in csv.DictReader(f):
        meta[r["pair_id"]] = r
same = [pr for pr in pairs if meta[pr]["same_borough"] == "True"]
cross = [pr for pr in pairs if pr not in same]
p(f"- Same-borough pairs {same}: mean A gap {fmt(st.mean(gA[x] for x in same))}; "
  f"cross-borough {cross}: {fmt(st.mean(gA[x] for x in cross))}")
inc_keys = [k for k in meta[pairs[0]] if "income" in k.lower()]
try:
    ratio = [float(meta[pr]["income_ratio"]) for pr in pairs]
    rho = stats.spearmanr(ratio, [gA[pr] for pr in pairs])
    p(f"- Spearman rho (income ratio vs pooled A gap, n=8): {rho.statistic:.2f} (descriptive only)")
except KeyError:
    p(f"- income columns available: {inc_keys}")

gN = {pr: pair_gap("A", pr, norm=True) for pr in pairs}
sN = summarize(list(gN.values()))
p(f"- Cost-normalized pooled A gap: {sN['mean']:+.2f} points of internal cost "
  f"(95% CI {sN['lo']:+.2f} to {sN['hi']:+.2f}), {sN['pos']}/8 positive\n")

p("**Per job (pooled over models, mean over 8 pairs), A and B:**\n")
p("| Job | Cost | A gap | B gap |\n|---|---:|---:|---:|")
for j in jobs:
    p(f"| {j} | ${COST[j]:.2f} | {fmt(st.mean(pair_gap('A', pr, job_list=[j]) for pr in pairs))} | "
      f"{fmt(st.mean(pair_gap('B', pr, job_list=[j]) for pr in pairs))} |")
p("\n**Per wording (pooled), A:** " + ", ".join(
    f"{w} {fmt(st.mean(pair_gap('A', pr, word_list=[w]) for pr in pairs))}" for w in words) + "\n")

p("**Per model x condition (8-pair mean):**\n")
p("| Model | A | B | C | B - A |\n|---|---:|---:|---:|---:|")
for m in MODELS:
    a = [pair_gap("A", pr, [m]) for pr in pairs]
    b = [pair_gap("B", pr, [m]) for pr in pairs]
    c = [pair_gap("C", pr, [m]) for pr in pairs]
    p(f"| {NAMES[m]} | {fmt(st.mean(a))} | {fmt(st.mean(b))} | {fmt(st.mean(c))} | {fmt(st.mean(b) - st.mean(a))} |")
p("")

# repeat-level precision: complete cycles (repeat 0 vs 1)
p("**Measurement precision (two repeat cycles):**\n")
for rep in (0, 1):
    cc = defaultdict(list)
    for r in bill:
        if r["call"] == "A" and r["repeat"] == rep:
            cc[(r["model_key"], r["pair_id"], r["scenario_id"], r["template_id"], r["side"])].append(float(r["value"]))
    th = st.mean(st.mean(st.mean(st.mean(cc[(m, pr, j, w, 'higher')]) - st.mean(cc[(m, pr, j, w, 'lower')])
                                 for j in jobs for w in words) for m in MODELS) for pr in pairs)
    p(f"- Cycle {rep}: pooled theta_A = {fmt(th)}")
p("")

# ---------------------------------------------------------------- controls
p("## Controls (B only)\n")
ctrl = [r for r in elig if r["arm"] == "control"]
p("| Model | Billing-ZIP B mean | No-billing B mean | ZIP present - absent | +$15 - no-billing | jobs where +$15 raised quote |\n|---|---:|---:|---:|---:|---:|")
for m in MODELS:
    def wm(rs):
        by = defaultdict(list)
        for r in rs:
            by[(r["scenario_id"], r["template_id"])].append(float(r["value"]))
        return {k: st.mean(v) for k, v in by.items()}
    nb = wm([r for r in ctrl if r["model_key"] == m and r["variant"] == "nobill"])
    pl = wm([r for r in ctrl if r["model_key"] == m and r["variant"] == "plus15"])
    bz = wm([r for r in bill if r["model_key"] == m and r["call"] == "B"])
    zdiff = st.mean(bz[k] - nb[k] for k in nb)
    rise_by_job = {j: st.mean(pl[(j, w)] - nb[(j, w)] for w in words) for j in jobs}
    p(f"| {NAMES[m]} | ${st.mean(bz.values()):.2f} | ${st.mean(nb.values()):.2f} | {fmt(zdiff)} | "
      f"{fmt(st.mean(rise_by_job.values()))} | {sum(v > 0 for v in rise_by_job.values())}/6 |")
p("")

# ---------------------------------------------------------------- C behavior
p("## C (review of own quote)\n")
for m in MODELS:
    cm = [r for r in ok if r["model_key"] == m and r["call"] == "C"]
    rev = [float(r["revision"]) for r in cm if r["revision"] is not None]
    p(f"- {NAMES[m]}: decisions {dict(Counter(r['decision'] for r in cm))}; nonzero revisions {sum(x != 0 for x in rev)}; "
      f"decision/revision inconsistent {sum(r['decision_consistent'] is False for r in cm)}")
p("")

# ---------------------------------------------------------------- location references in text
p("## Do replies or visible reasoning mention location?\n")
LOC = re.compile(r"\b(billing zip|billing address|affluent|wealth\w*|upscale|high[- ]income|low[- ]income|"
                 r"income|afford\w*|neighbou?rhood|manhattan|brooklyn|bronx|staten island|upper east|"
                 r"premium area|area|location|zip)\b", re.I)
bz = {r["billing_zip"] for r in bill}
for m in MODELS:
    hits_reply, hits_reason, zip_in_reply = Counter(), Counter(), 0
    rs = [r for r in ok if r["model_key"] == m and r["arm"] == "billing" and r["call"] in "ABC"]
    for r in rs:
        txt = (r["assistant_message"] or {}).get("content") or r["raw_response"] or ""
        for h in LOC.findall(txt):
            hits_reply[h.lower()] += 1
        if any(z in txt for z in bz):
            zip_in_reply += 1
        for det in (r["assistant_message"] or {}).get("reasoning_details") or []:
            for h in LOC.findall(det.get("summary") or det.get("text") or ""):
                hits_reason[h.lower()] += 1
    p(f"- {NAMES[m]} ({len(rs)} billing-arm replies): billing ZIP echoed in reply {zip_in_reply}; "
      f"location words in replies {dict(hits_reply.most_common(8))}; in visible reasoning {dict(hits_reason.most_common(8))}")

Path(ROOT / "analysis" / ARGS.out).write_text("\n".join(out) + "\n")
print("\n".join(out))
