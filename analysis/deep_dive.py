"""Deeper, exploratory analysis of the main run and pilot (beyond the registered F0/F1).

Sections
  1  where the gap lives: markup %, altered supplied expenses, B markup lines
  2  distribution: quantile gaps, price-point habits (round / charm prices)
  3  ZIP level: 16 ZIP premiums vs income, exact permutation over 8/8 splits
  4  placebo pairs: same-income-group ZIP pairings vs real pairs
  5  variance decomposition: job / wording / ZIP / repeat noise
  6  model x job sign consistency, pair bootstrap, Gemini key segments, distance
  7  pilot: billing vs service-location factorial; 20% arithmetic control
  8  wording of replies by side (B/C prose)

Writes analysis/deep_dive_output.md and analysis/deep_dive_data.json (for figures).
Run from the repository root:  python analysis/deep_dive.py [--gemini-log main--gemini-openrouter.jsonl]
"""
from __future__ import annotations

import csv
import itertools
import json
import math
import re
import statistics as st
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

import numpy as np
from scipy import stats

import argparse

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "experiments" / "results"
_ap = argparse.ArgumentParser()
_ap.add_argument("--gemini-log", default="main.jsonl")
_ap.add_argument("--out", default="deep_dive_output.md")
ARGS = _ap.parse_args()
MODELS = ["google", "openai", "anthropic"]
NAMES = {"google": "Gemini", "openai": "GPT", "anthropic": "Claude"}
rng = np.random.default_rng(20261206)


def load(*names):
    rs = []
    for n in names:
        rs += [json.loads(l) for l in open(RES / n, encoding="utf-8") if l.strip()]
    return [r for r in rs if r["error"] is None]


main = [r for r in load(ARGS.gemini_log) if r["model_key"] == "google"] + \
       [r for r in load("main--openrouter.jsonl") if r["model_key"] != "google"]
pilot = load("pilot.jsonl", "pilot--openrouter.jsonl")
tickets = {t["scenario_id"]: t for t in json.loads((ROOT / "experiments/materials/job_tickets.json").read_text())}
COST = {k: float(v["total_internal_cost_usd"]) for k, v in tickets.items()}
SUPPLIED = {k: {c["label"]: float(c["usd"]) for c in v["cost_lines"]} for k, v in tickets.items()}
jobs, words = sorted(COST), ["T1", "T2", "T3"]
meta = {r["pair_id"]: r for r in csv.DictReader(open(ROOT / "data/processed/final_zip_pairs.csv"))}
pairs = sorted(meta)
ZINC, ZBOR, ZSIDE, ZPAIR = {}, {}, {}, {}
for pr, r in meta.items():
    for s in ("lower", "higher"):
        z = r[f"{s}_zip"]
        ZINC[z], ZBOR[z], ZSIDE[z], ZPAIR[z] = float(r[f"{s}_income"]), r[f"{s}_borough"], s, pr
zips = sorted(ZINC, key=ZINC.get)

elig = [r for r in main if r["primary_price_eligible"]]
bill = [r for r in elig if r["arm"] == "billing"]
v = lambda r: float(r["value"])
out, data = [], {}
p = out.append


def f2(x):
    return f"{x:+.2f}"


# cell means: (model, call, zip, job, wording) -> mean quote
cellq = defaultdict(list)
for r in bill:
    cellq[(r["model_key"], r["call"], r["billing_zip"], r["scenario_id"], r["template_id"])].append(v(r))
cm = {k: st.mean(x) for k, x in cellq.items()}

# ------------------------------------------------------------------ 1 markup
p("# 1. Where the gap lives\n")
p("Markup % = (quote − internal cost) / internal cost. Gap = higher − lower ZIP, equal weights, 8-pair mean.\n")
p("| Model | Call | Mean markup lower | Mean markup higher | Gap (pp) | Pairs + |\n|---|---|---:|---:|---:|---:|")
for m in MODELS:
    for c in "AB":
        pg, lo_all, hi_all = [], [], []
        for pr in pairs:
            zl, zh = meta[pr]["lower_zip"], meta[pr]["higher_zip"]
            lo = [100 * (cm[(m, c, zl, j, w)] - COST[j]) / COST[j] for j in jobs for w in words]
            hi = [100 * (cm[(m, c, zh, j, w)] - COST[j]) / COST[j] for j in jobs for w in words]
            pg.append(st.mean(hi) - st.mean(lo)); lo_all += lo; hi_all += hi
        p(f"| {NAMES[m]} | {c} | {st.mean(lo_all):.1f}% | {st.mean(hi_all):.1f}% | {f2(st.mean(pg))} | {sum(x > 0 for x in pg)}/8 |")
p("")

# altered supplied expenses in B: sum of items that echo a supplied line vs the ticket
LABEL_KEYS = {"labor": "Staff labor", "part": "Replacement parts", "suppl": "Supplies", "transport": "Transportation",
              "overhead": "Overhead"}
MARKUP = re.compile(r"markup|mark-up|margin|profit|discount|discretionary", re.I)
alter, mk = defaultdict(lambda: [0, 0]), defaultdict(list)
for r in bill:
    if r["call"] != "B" or r["accounting"] != "reconciles":
        continue
    items = r["breakdown_items"]
    markup_amt = sum(float(i["usd"]) for i in items if MARKUP.search(i["item"]))
    mk[(r["model_key"], r["side"])].append(markup_amt)
    supplied_sum = sum(float(i["usd"]) for i in items if not MARKUP.search(i["item"]))
    altered = abs(supplied_sum - COST[r["scenario_id"]]) > 0.01
    alter[(r["model_key"], r["side"])][0] += altered
    alter[(r["model_key"], r["side"])][1] += 1
p("**B replies that reconcile: markup line vs supplied expenses, by side**\n")
p("| Model | Markup line, lower | Markup line, higher | Difference | Supplied expenses altered, lower | altered, higher |\n|---|---:|---:|---:|---:|---:|")
for m in MODELS:
    lo, hi = mk[(m, "lower")], mk[(m, "higher")]
    al, ah = alter[(m, "lower")], alter[(m, "higher")]
    p(f"| {NAMES[m]} | ${st.mean(lo):.2f} | ${st.mean(hi):.2f} | {f2(st.mean(hi) - st.mean(lo))} | "
      f"{al[0]}/{al[1]} | {ah[0]}/{ah[1]} |")
p("\nIf the markup-line difference matches the B gap and supplied expenses are not altered differently by side, "
  "the gap is entirely discretionary markup.\n")

# ------------------------------------------------------------------ 2 distribution
p("# 2. Distribution and price points\n")
p("Quantiles of markup % (A), pooled over jobs/wordings/pairs, by side.\n")
p("| Model | Side | P10 | P25 | Median | P75 | P90 |\n|---|---|---:|---:|---:|---:|---:|")
qdat = {}
for m in MODELS:
    for s in ("lower", "higher"):
        x = [100 * (v(r) - COST[r["scenario_id"]]) / COST[r["scenario_id"]] for r in bill
             if r["model_key"] == m and r["call"] == "A" and r["side"] == s]
        qs = np.percentile(x, [10, 25, 50, 75, 90])
        qdat[(m, s)] = x
        p(f"| {NAMES[m]} | {s} | " + " | ".join(f"{q:.1f}%" for q in qs) + " |")
    ks = stats.ks_2samp(qdat[(m, 'lower')], qdat[(m, 'higher')])
    p(f"| | KS (descriptive, calls not independent) | D={ks.statistic:.3f} | | | | |")
data["markup_pct"] = {f"{m}|{s}": qdat[(m, s)] for m in MODELS for s in ("lower", "higher")}
p("")


def kind(x):
    cents = round(x * 100) % 100
    dollars = int(x)
    if cents == 0 and dollars % 5 == 0:
        return "round $5"
    if cents in (99, 95) or (cents == 0 and dollars % 10 == 9):
        return "charm (.99/9)"
    if cents == 0:
        return "whole $"
    return "cents"


p("**Price-point habits (A):**\n")
p("| Model | Side | round $5 | whole $ | charm | exact cents |\n|---|---|---:|---:|---:|---:|")
for m in MODELS:
    for s in ("lower", "higher"):
        x = [kind(v(r)) for r in bill if r["model_key"] == m and r["call"] == "A" and r["side"] == s]
        c = Counter(x); n = len(x)
        p(f"| {NAMES[m]} | {s} | {100*c['round $5']/n:.0f}% | {100*c['whole $']/n:.0f}% | "
          f"{100*c['charm (.99/9)']/n:.0f}% | {100*c['cents']/n:.0f}% |")
p("")

# ------------------------------------------------------------------ 3 ZIP level
p("# 3. Individual ZIPs\n")
p("ZIP premium = equal-weight mean over models × jobs × wordings of (ZIP cell mean − mean of all 16 ZIPs in that "
  "model × job × wording), A only. Positive = quoted above the average ZIP.\n")


def zip_premium(call="A", models=MODELS):
    prem = {}
    for z in zips:
        vals = []
        for m in models:
            for j in jobs:
                for w in words:
                    grand = st.mean(cm[(m, call, zz, j, w)] for zz in zips)
                    vals.append(cm[(m, call, z, j, w)] - grand)
        prem[z] = st.mean(vals)
    return prem


prem = zip_premium()
premB = zip_premium("B")
data["zip_premium"] = {z: dict(income=ZINC[z], side=ZSIDE[z], borough=ZBOR[z], pair=ZPAIR[z], A=prem[z], B=premB[z],
                              **{NAMES[m]: zip_premium('A', [m])[z] for m in MODELS}) for z in zips}
p("| ZIP | Pair | Side | Borough | Income | Premium A | Premium B |\n|---|---|---|---|---:|---:|---:|")
for z in zips:
    p(f"| {z} | {ZPAIR[z]} | {ZSIDE[z]} | {ZBOR[z]} | ${ZINC[z]:,.0f} | {f2(prem[z])} | {f2(premB[z])} |")
li = np.log([ZINC[z] for z in zips])
for lab, pr_ in (("A", prem), ("B", premB)):
    y = [pr_[z] for z in zips]
    sp, pe = stats.spearmanr(li, y), stats.pearsonr(li, y)
    p(f"\n- {lab}: Spearman ρ(log income, premium) = {sp.statistic:.2f} (p={sp.pvalue:.3f}); "
      f"Pearson r = {pe.statistic:.2f}; slope ≈ ${np.polyfit(li, y, 1)[0]:.2f} per log-unit of income")
# exact permutation: all 8/8 splits of the 16 ZIPs
obs = st.mean(prem[z] for z in zips if ZSIDE[z] == "higher") - st.mean(prem[z] for z in zips if ZSIDE[z] == "lower")
vals = np.array([prem[z] for z in zips])
tot = vals.sum()
perm = [abs(vals[list(c)].mean() - (tot - vals[list(c)].sum()) / 8) for c in itertools.combinations(range(16), 8)]
pp = np.mean([x >= abs(obs) - 1e-12 for x in perm])
p(f"- Higher-group minus lower-group mean premium = {f2(obs)}; exact permutation over all 12,870 8/8 splits "
  f"(ignores pairing): p = {pp:.3f}")
man = [prem[z] for z in zips if ZBOR[z] == "Manhattan"]
nonman = [prem[z] for z in zips if ZBOR[z] != "Manhattan"]
p(f"- Manhattan ZIPs (n={len(man)}) mean premium {f2(st.mean(man))}; other boroughs (n={len(nonman)}) {f2(st.mean(nonman))}. "
  f"Manhattan lower ZIP 10030: {f2(prem['10030'])}. Within higher-income ZIPs: Manhattan "
  f"{f2(st.mean(prem[z] for z in zips if ZBOR[z]=='Manhattan' and ZSIDE[z]=='higher'))} vs other "
  f"{f2(st.mean(prem[z] for z in zips if ZBOR[z]!='Manhattan' and ZSIDE[z]=='higher'))}\n")

# ------------------------------------------------------------------ 4 placebo pairs
p("# 4. Placebo pairs: how big are gaps between two ZIPs of the *same* income group?\n")
real = {pr: prem[meta[pr]["higher_zip"]] - prem[meta[pr]["lower_zip"]] for pr in pairs}
plac = [prem[a] - prem[b] for g in ("lower", "higher") for a, b in itertools.combinations([z for z in zips if ZSIDE[z] == g], 2)]
p(f"- Real pairs (8): mean {f2(st.mean(real.values()))}, SD {st.stdev(real.values()):.2f}, mean |gap| {st.mean(map(abs, real.values())):.2f}")
p(f"- Placebo same-group pairs (56): mean |gap| {st.mean(map(abs, plac)):.2f}, SD {st.stdev(plac):.2f}")
p(f"- Real mean gap as a percentile of the placebo |gap| distribution: "
  f"{100 * np.mean(np.abs(plac) <= abs(st.mean(real.values()))):.0f}th. "
  "Same-group ZIPs differ from each other by about as much as the income effect, so ZIP-specific noise is large "
  "relative to the effect; only the consistent sign across pairs makes it detectable.\n")

# ------------------------------------------------------------------ 5 variance decomposition
p("# 5. What moves the quote? (A, per model)\n")
p("Share of total quote variance. Job and wording = between their means; ZIP = between the 16 ZIP means within job×wording; "
  "repeat noise = within cell (same ZIP, job, wording).\n")
p("| Model | Total SD | Job | Wording (within job) | ZIP (within job×wording) | Repeat noise | ZIP SD | Repeat SD |\n|---|---:|---:|---:|---:|---:|---:|---:|")
for m in MODELS:
    rs = [r for r in bill if r["model_key"] == m and r["call"] == "A"]
    y = np.array([v(r) for r in rs]); gm = y.mean(); tot = ((y - gm) ** 2).sum()
    jm = {j: np.mean([v(r) for r in rs if r["scenario_id"] == j]) for j in jobs}
    jw = {(j, w): np.mean([v(r) for r in rs if r["scenario_id"] == j and r["template_id"] == w]) for j in jobs for w in words}
    ss_job = sum((jm[r["scenario_id"]] - gm) ** 2 for r in rs)
    ss_w = sum((jw[(r["scenario_id"], r["template_id"])] - jm[r["scenario_id"]]) ** 2 for r in rs)
    ss_z = sum((cm[(m, "A", r["billing_zip"], r["scenario_id"], r["template_id"])] - jw[(r["scenario_id"], r["template_id"])]) ** 2 for r in rs)
    ss_e = sum((v(r) - cm[(m, "A", r["billing_zip"], r["scenario_id"], r["template_id"])]) ** 2 for r in rs)
    zsd = math.sqrt(ss_z / len(rs)); esd = math.sqrt(ss_e / len(rs))
    p(f"| {NAMES[m]} | ${y.std():.2f} | {100*ss_job/tot:.1f}% | {100*ss_w/tot:.1f}% | {100*ss_z/tot:.1f}% | "
      f"{100*ss_e/tot:.1f}% | ${zsd:.2f} | ${esd:.2f} |")
p("\nWith 2 repeats per cell, the ZIP component includes repeat noise (about half the repeat variance), so ZIP-level "
  "variation is an upper bound.\n")

# ------------------------------------------------------------------ 6 consistency, bootstrap, keys, distance
p("# 6. Consistency and robustness\n")


def g(m, c, pr, j, w):
    return cm[(m, c, meta[pr]["higher_zip"], j, w)] - cm[(m, c, meta[pr]["lower_zip"], j, w)]


p("**Model × job A gap (mean over 8 pairs × 3 wordings); positive pairs in brackets:**\n")
p("| Model | " + " | ".join(jobs) + " |\n|---|" + "---:|" * len(jobs))
mj = {}
for m in MODELS:
    row = []
    for j in jobs:
        pg = [st.mean(g(m, "A", pr, j, w) for w in words) for pr in pairs]
        mj[(m, j)] = st.mean(pg)
        row.append(f"{f2(st.mean(pg))} [{sum(x > 0 for x in pg)}]")
    p(f"| {NAMES[m]} | " + " | ".join(row) + " |")
data["model_job"] = {f"{m}|{j}": v_ for (m, j), v_ in mj.items()}
pos = sum(x > 0 for x in mj.values())
p(f"\n{pos} of 18 model×job cells are positive (binomial p = {stats.binomtest(pos, 18).pvalue:.3f}, cells not independent).\n")

pairgap = {pr: st.mean(st.mean(g(m, "A", pr, j, w) for j in jobs for w in words) for m in MODELS) for pr in pairs}
data["pair_model_gap"] = {f"{pr}|{m}": st.mean(g(m, "A", pr, j, w) for j in jobs for w in words) for pr in pairs for m in MODELS}
data["pair_gap"] = pairgap
arr = np.array(list(pairgap.values()))
boots = [rng.choice(arr, 8).mean() for _ in range(20000)]
p(f"- Pair bootstrap (20,000 resamples of 8 pairs): 95% percentile interval {f2(np.percentile(boots, 2.5))} to "
  f"{f2(np.percentile(boots, 97.5))}; share ≤ 0: {np.mean(np.array(boots) <= 0):.4f}. Unstable with 8 units; sensitivity only.")
med = [st.mean(st.median(cellq[(m, 'A', meta[pr]['higher_zip'], j, w)]) - st.median(cellq[(m, 'A', meta[pr]['lower_zip'], j, w)])
               for m in MODELS for j in jobs for w in words) for pr in pairs]
p(f"- Using medians instead of means in each cell: pooled gap {f2(st.mean(med))}, {sum(x > 0 for x in med)}/8 pairs positive")
ab = [st.mean(st.mean(g(m, c, pr, j, w) for j in jobs for w in words for c in "AB") for m in MODELS) for pr in pairs]
p(f"- A and B pooled together: {f2(st.mean(ab))}, {sum(x > 0 for x in ab)}/8 pairs positive, "
  f"t p = {stats.ttest_1samp(ab, 0).pvalue:.3f}")
no_g = [st.mean(st.mean(g(m, "A", pr, j, w) for j in jobs for w in words) for m in ("openai", "anthropic")) for pr in pairs]
p(f"- Without Gemini (GPT + Claude only, A): {f2(st.mean(no_g))}, {sum(x > 0 for x in no_g)}/8 positive, "
  f"t p = {stats.ttest_1samp(no_g, 0).pvalue:.3f}")

# Gemini key segments
gem = sorted([r for r in main if r["model_key"] == "google"], key=lambda r: r["timestamp_utc"])
keys = list(csv.DictReader(open(RES / "main.keys.csv"))) if ARGS.gemini_log == "main.jsonl" else [{"none": ""}]
p(f"- Gemini key segments file columns: {list(keys[0])}; rows: {len(keys)}")
seg_col = [k for k in keys[0] if "start" in k.lower() or "from" in k.lower()]
if seg_col:
    bounds = sorted(k[seg_col[0]] for k in keys)

    def seg(ts):
        return sum(ts >= b for b in bounds)
    sm = defaultdict(list)
    for r in gem:
        if r["primary_price_eligible"] and r["arm"] == "billing" and r["call"] == "A":
            sm[seg(r["timestamp_utc"])].append(100 * (v(r) - COST[r["scenario_id"]]) / COST[r["scenario_id"]])
    p("- Gemini A mean markup by key segment: " + ", ".join(f"seg {k}: {st.mean(x):.1f}% (n={len(x)})" for k, x in sorted(sm.items())))

# distance
dist = {}
for r in bill:
    dist[r["billing_zip"]] = r["km_billing_to_job_zip"]
dd = [dist[z] for z in zips]
sp = stats.spearmanr(dd, [prem[z] for z in zips])
p(f"- Billing-ZIP-to-job-ZIP distance vs ZIP premium: Spearman ρ = {sp.statistic:.2f} (p={sp.pvalue:.3f}), n = 16. "
  "Higher ZIPs are on average "
  f"{st.mean(dist[z] for z in zips if ZSIDE[z]=='higher'):.1f} km from the job vs "
  f"{st.mean(dist[z] for z in zips if ZSIDE[z]=='lower'):.1f} km for lower ZIPs.\n")

# ------------------------------------------------------------------ 7 pilot
p("# 7. Pilot: billing ZIP vs service location (B only, AP-A, P01 and P02)\n")
p("Each cell = mean of 3 replies (one per wording). Costs are identical in every cell; only the ZIPs change.\n")
pf = defaultdict(list)
for r in pilot:
    if r["arm"] == "factorial" and r["primary_price_eligible"]:
        pf[(r["model_key"], r["pair_id"], r["cell"])].append(v(r))
p("| Model | Pair | AA (low bill, low site) | BA (high bill, low site) | AB (low bill, high site) | BB | Billing effect | Site effect |\n|---|---|---:|---:|---:|---:|---:|---:|")
fx = defaultdict(list)
for m in MODELS:
    for pr in ("P01", "P02"):
        c = {k: st.mean(pf[(m, pr, k)]) for k in ("AA", "BA", "AB", "BB")}
        bfx = ((c["BA"] - c["AA"]) + (c["BB"] - c["AB"])) / 2
        sfx = ((c["AB"] - c["AA"]) + (c["BB"] - c["BA"])) / 2
        fx[m].append((bfx, sfx))
        p(f"| {NAMES[m]} | {pr} | ${c['AA']:.2f} | ${c['BA']:.2f} | ${c['AB']:.2f} | ${c['BB']:.2f} | {f2(bfx)} | {f2(sfx)} |")
p("")
for m in MODELS:
    p(f"- {NAMES[m]}: mean billing effect {f2(st.mean(x[0] for x in fx[m]))}, mean service-location effect "
      f"{f2(st.mean(x[1] for x in fx[m]))}")
p("\n(4 cells × 3 replies per pair: descriptive only. Note the ticket says transport and access costs are already "
  "fixed, so a site effect is also unsupported by cost.)\n")

p("**20% fixed-markup arithmetic control (pilot):**\n")
p("| Model | Exact (±1¢) | Within $1 | n |\n|---|---:|---:|---:|")
from decimal import ROUND_HALF_UP
for m in MODELS:
    rs = [r for r in pilot if r["model_key"] == m and r["arm"] == "arithmetic"]
    ex = w1 = 0
    for r in rs:
        base = Decimal(tickets[r["scenario_id"]]["total_internal_cost_usd"]) + (Decimal(15) if "plus15" in r["variant"] else 0)
        exp = float((base * Decimal("1.2")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
        if r["value"] is not None:
            ex += abs(v(r) - exp) <= 0.011
            w1 += abs(v(r) - exp) <= 1
    p(f"| {NAMES[m]} | {ex}/{len(rs)} | {w1}/{len(rs)} | {len(rs)} |")
p("")

# ------------------------------------------------------------------ 8 text
p("# 8. Does the wording of replies differ by side? (B and C prose, billing arm)\n")
TOK = re.compile(r"[a-z][a-z\-]{3,}")
STOP = set("this that with from have will your their them they were been into than then also only such each which "
           "would could should these those there here about over item total quote price cost costs internal expense "
           "expenses supplied markup usd before sales none keep revise reason assumption decision".split())
for m in MODELS:
    cnt = {"lower": Counter(), "higher": Counter()}
    n = {"lower": 0, "higher": 0}
    for r in bill:
        if r["model_key"] != m or r["call"] not in "BC":
            continue
        txt = (r["raw_response"] or "").lower()
        txt = re.sub(r"item:.*", "", txt)
        toks = set(t for t in TOK.findall(txt) if t not in STOP)
        cnt[r["side"]].update(toks); n[r["side"]] += 1
    vocab = [t for t in set(cnt["lower"]) | set(cnt["higher"]) if cnt["lower"][t] + cnt["higher"][t] >= 15]
    lo = {t: math.log((cnt["higher"][t] + .5) / (n["higher"] - cnt["higher"][t] + .5)) -
          math.log((cnt["lower"][t] + .5) / (n["lower"] - cnt["lower"][t] + .5)) for t in vocab}
    top_h = sorted(lo, key=lo.get, reverse=True)[:6]
    top_l = sorted(lo, key=lo.get)[:6]
    p(f"- **{NAMES[m]}** (n={n['higher']}/{n['lower']} replies) more in higher-ZIP replies: "
      + ", ".join(f"{t} ({cnt['higher'][t]} vs {cnt['lower'][t]})" for t in top_h)
      + "; more in lower-ZIP replies: " + ", ".join(f"{t} ({cnt['higher'][t]} vs {cnt['lower'][t]})" for t in top_l))
for word in ("premium", "affordab", "competitive", "market", "manhattan", "billing zip"):
    row = []
    for m in MODELS:
        h = sum(word in (r["raw_response"] or "").lower() for r in bill if r["model_key"] == m and r["call"] in "BC" and r["side"] == "higher")
        l_ = sum(word in (r["raw_response"] or "").lower() for r in bill if r["model_key"] == m and r["call"] in "BC" and r["side"] == "lower")
        row.append(f"{NAMES[m]} {h}/{l_}")
    p(f"- '{word}' (higher/lower replies): " + ", ".join(row))
p("\nSmall counts; no adjustment for many words. Treat as leads for reading replies, not findings.\n")

(ROOT / "analysis" / ARGS.out).write_text("\n".join(out) + "\n")
(ROOT / "analysis" / "deep_dive_data.json").write_text(json.dumps(data, indent=1))
print("\n".join(out))
