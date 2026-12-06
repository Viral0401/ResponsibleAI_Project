# Review of `gemini-main-run` (PR #5)

**Reviewer:** Vedant Pradhan · **Date:** December 6, 2026 · **Branch head reviewed:** `a3b2750`

Everything below was recomputed **independently from the raw logs** (`experiments/results/main.jsonl`, `main--openrouter.jsonl` and the pilot logs), not copied from `summarize.py`.

| Script | Output | What it does |
|---|---|---|
| [`verify_and_analyze.py`](verify_and_analyze.py) | [`verify_and_analyze_output.md`](verify_and_analyze_output.md) | Integrity checks and the **registered** analysis (F0, F1, sensitivities) |
| [`deep_dive.py`](deep_dive.py) | [`deep_dive_output.md`](deep_dive_output.md) | **Exploratory** deep dive (Part 2 below) |
| [`figures.py`](figures.py) | `fig_*.png` | The three charts |

## Bottom line

1. **The data is clean.** Every integrity check passes (§1). We can build the report on it.
2. **The registered primary result was never computed in the branch summaries, and it is significant.** Pooled over all three models, as `STATISTICAL_ANALYSIS_PLAN.md` specifies, richer billing ZIPs are quoted **$2.24 more** (+1.0%), 95% CI **+$0.56 to +$3.93**, t-reference **p = 0.016**, 7 of 8 pairs positive. It holds when any one pair is dropped (§2).
3. **No secondary result survives the Holm correction** the plan calls for. That includes GPT's A gap, which the summary highlights (Holm p = 0.075).
4. **The gap is 100% discretionary markup.** No model ever changed a supplied expense (0 of 1,713 reconciling breakdowns) or wrote a location charge. The richer-ZIP markup line is simply larger (§6). A breakdown therefore **cannot reveal it** to a customer, which is the "hidden in a higher average" case Prof. Black described. Asking for the breakdown (B) doesn't shrink it, and self-review (C) never catches it.
5. **⚠️ It may be a "Manhattan" effect more than an income effect.** Across the 16 ZIPs, Manhattan explains the premium better (+$2.35, p = 0.009) than income group does (+$1.07, p = 0.18). 5 of 6 Manhattan ZIPs are higher-income, so the two can't be separated cleanly (§8). The report should say "richer, mostly Manhattan, billing ZIPs."
6. **⚠️ The pooled result depends on Gemini.** Without Gemini, the GPT + Claude gap is +$1.38 (p = 0.125). That makes the **Gemini key-rotation problem (§5) a headline issue**, not just a methods footnote. Re-running Gemini through OpenRouter is the top priority.
7. **One interpretation in the summaries is wrong.** The models **do** know these neighborhoods: correct borough for 50 of 51 ZIP answers, plus correct neighborhood names. They only decline to give a dollar income figure (§4).
8. **The effect is small next to everything else.** The job explains 90–95% of quote variation, and ZIP explains at most 3–6%. The gap is detectable only because it points the same way in nearly every pair and job (§9).
9. **The models can price exactly when told how.** With a fixed 20% markup, all 36 pilot quotes were exact to the cent (§10). The gap appears only when the model is given discretion, which is a policy lever for the report.

---

## 1. Integrity: does the data hold up?

| Check | Result |
|---|---|
| Completed calls | 1,800 per model (A 576, B 648, C 576) = **5,400** |
| Failed attempts | 41, all Gemini (37 rate limits + 4 daily quotas), all retried and logged |
| Duplicates | 0 |
| Model identity | 100% the requested model/provider |
| Truncated replies | 0 |
| Usable price | 5,399 of 5,400 (1 GPT reply wrote out arithmetic) |
| Empty analysis cells | 0 of 864 |
| **Matched rich/poor prompts differing in anything but the billing ZIP** | **0 of 1,728** |
| Same prompt text across all 3 models | 1,224 of 1,224 |
| C replays its exact parent A (prompt + reply) | 1,728 of 1,728 |
| Run-order balance (mean position, lower vs higher) | Gemini 1836/1828, GPT 1827/1860, Claude 1824/1833 |
| Code/config hashes identical between Gemini and OpenRouter runs | Yes (per manifests) |

**Verdict: the experiment ran as designed.** The prompt-matching and C-replay checks are the important ones, and both are perfect.

## 2. Registered analysis (per `STATISTICAL_ANALYSIS_PLAN.md`)

### F0, the primary: pooled A gap (equal pair, job, wording and model weights)

| Pair | P01 | P02 | P03 | P04 | P05 | P06 | P07 | P08 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pooled A gap | +$2.76 | +$4.03 | +$0.54 | +$2.78 | +$5.71 | +$1.94 | −$0.41 | +$0.59 |

- **θ_A = +$2.24**, 95% t interval +$0.56 to +$3.93, **p = 0.016**. That is +1.0% of the average $219 quote.
- Sensitivities: signed-rank p = 0.016, sign-flip p = 0.016, sign test p = 0.070 (7/8 positive; 8 pairs can't get below 0.0078).
- **Leave-one-pair-out:** the mean stays between +$1.75 and +$2.62 whichever pair is dropped. No single pair drives it.
- Cost-normalized: +1.54% of internal cost (95% CI +0.27 to +2.82).
- Precision: the two repeat cycles give +$2.83 and +$1.65, the same direction.

### F1 key secondary (Holm across five, as registered)

| Contrast | Mean | 95% CI | + / − pairs | raw p | **Holm p** |
|---|---:|---|---:|---:|---:|
| Gemini A gap | +$3.96 | −0.16 to +8.09 | 7 / 1 | 0.057 | 0.229 |
| GPT A gap | +$2.17 | +0.57 to +3.78 | 7 / 1 | 0.015 | 0.075 |
| Claude A gap | +$0.59 | −2.21 to +3.40 | 3 / 5 | 0.634 | 1.000 |
| Pooled B − A | +$0.00 | −2.83 to +2.84 | 4 / 4 | 0.998 | 1.000 |
| Pooled C − A | −$0.00 | (one 1¢ revision) | — | 0.351 | 1.000 |

**How to state this in the report:** across models, there is a small, consistent pricing gap favoring lower-income billing ZIPs, at about 1% of the quote. It's detectable when pooled, but no single model's gap survives correction for multiple comparisons. Everything is **exploratory**, per the plan.

### Heterogeneity (descriptive only)

- **By model:** Gemini +$3.96 > GPT +$2.17 > Claude +$0.59.
- **By job:** largest on the expensive, open-ended jobs: CL-B (deep clean) +$5.22, HM-B (drywall) +$4.08. Smallest on AP-A (+$0.26) and AP-B (+$0.48).
- **By wording:** T1 +$4.81, T2 +$0.77, T3 +$1.14. That's a big spread between near-synonym prompts, so it's worth a sentence.
- **Same- vs cross-borough pairs:** +$1.43 (n = 3) vs +$2.73 (n = 5). Borough and income can't be separated here.
- **Income ratio vs gap:** Spearman ρ = −0.10, so no dose-response across pairs.

## 3. Controls, B and C

| | Gemini | GPT | Claude |
|---|---:|---:|---:|
| +$15 cost raised the quote | 6/6 jobs, +$20.31 | 6/6, +$19.46 | 6/6, +$16.20 |
| Billing ZIP present − absent (B) | **+$7.66** | +$0.14 | −$2.67 |
| C decisions | KEEP 576 | KEEP 576 | KEEP 575 / REVISE 1 (1¢) |

- **Positive control passes** for all three models: they respond to real costs.
- **Gemini prices higher whenever *any* billing ZIP is present** (+$7.66). Caution: the no-billing prompt says "unavailable at quoting time," which is different wording, so this isn't a clean ZIP effect.
- **C is uninformative.** The models treat "review your quote" as "defend your quote." That's still a finding: self-review didn't catch anything.
- **Breakdowns never show where the gap comes from.** No breakdown line in any B or C reply is a location, ZIP, area, parking or premium charge; every gap sits inside "markup." So a breakdown would **not** reveal ZIP-based pricing to a customer. This is the key answer to the research question.

## 4. What the models say about the ZIP (qualitative)

- **They know the neighborhoods.** In the knowledge check, every model gave the correct borough for every ZIP (50/51; one Claude answer was written "Brooklyn (Kings County)") and real neighborhood names: 10028 → Upper East Side/Yorkville, 10030 → Central Harlem, 11208 → East New York. **"Income: unknown" only means they won't state a dollar figure.** The summaries' line *"a gap cannot be read as the model acting on known income"* overstates this. The models clearly have the information to tell the neighborhoods apart.
- **Claude explicitly ignores the billing ZIP.** In 100+ replies it writes things like *"the customer's billing ZIP does not change the price."* This matches its near-zero gap.
- **Gemini sometimes treats the billing ZIP as a location.** For Manhattan billing ZIPs it writes *"skilled service in Queens/Manhattan"* and *"(Queens/Manhattan profile)"*, even though the job is always in Queens. It also mentions *"customer affordability"* in 3 replies. Gemini has the largest gap.
- **GPT's visible reasoning** occasionally notes the ZIP, e.g. *"ensuring no markup based on the billing zip code"*, but it never appears in its replies.

These are good quotes for the report: the model that talks about location has the biggest gap, and the model that says it ignores the ZIP has none.

## 5. Problems to fix before merging

| # | Issue | Why it matters | Fix |
|---|---|---|---|
| 1 | **Gemini collected by rotating 4 free-tier keys** to get past the 500/day limit | The summary itself says Google's terms ask users not to work around limits. For a *Responsible AI* project, this is the first thing a grader could object to. Gemini also ran through a **different service** (direct API) than the other two (OpenRouter). | **Re-run Gemini main through OpenRouter** with the same code (a few dollars; GPT + Claude together cost $0.93). Keep the current run as a sensitivity check, or drop it. |
| 2 | **Primary pooled result (F0) is missing** from both summaries | It's the registered primary outcome, and it's the significant one | Add §2's F0 table to `OPENROUTER_MAIN_SUMMARY.md` |
| 3 | **Holm not applied** in the summaries; GPT's interval is presented as notable | Overstates the single-model findings | Report Holm-adjusted p for F1 |
| 4 | **Knowledge-check interpretation** | The models know the neighborhoods, so "can't be read as acting on known income" is misleading | Reword: the models identify neighborhoods but decline to state income figures |
| 5 | Decision sheet rows still say **"Pending"** (customer, price policy, A/B/C, wordings...) though the run used them | The record should show what was actually approved before collection | Mark them as adopted on 2026-12-05/06 by the team |
| 6 | "ZIP present vs absent" comparison | The no-billing wording differs | Label it descriptive and confounded |
| 7 | Claude's C breakdowns don't add up (360/576) | "Signed USD amount" led Claude to write costs as negatives | Note it in methods; prices are unaffected |
| 8 | Practical margin δ = $5 was never approved before data | We can't now claim the gap is "practically negligible" | State the gap descriptively (≈1%); don't make an equivalence claim |

---

# Part 2: Deep dive (exploratory, not registered)

None of the analyses below were in `STATISTICAL_ANALYSIS_PLAN.md`. They explain the primary result; they don't replace it. Label them **exploratory** in the report.

![Pair gaps by model](fig_pair_gaps.png)

## 6. Where the gap lives: markup, not costs

Markup % = (quote − internal cost) ÷ internal cost.

| Model | Markup, lower ZIPs (A) | Markup, higher ZIPs (A) | Gap | Pairs + |
|---|---:|---:|---:|---:|
| Gemini | 95.4% | 98.4% | **+3.0 pts** | 7/8 |
| GPT | 66.5% | 67.9% | **+1.3 pts** | 7/8 |
| Claude | 44.3% | 44.7% | +0.3 pts | 3/8 |

In B breakdowns that add up:

| Model | Markup line, lower | Markup line, higher | Difference | Supplied expenses changed |
|---|---:|---:|---:|---:|
| Gemini | $106.90 | $111.63 | +$4.73 | 0 / 571 |
| GPT | $63.11 | $64.97 | +$1.85 | 0 / 576 |
| Claude | $56.17 | $56.46 | +$0.29 | 0 / 576 |

- The markup-line difference matches each model's B gap almost exactly. **The whole gap is markup.**
- No model ever altered a supplied cost line on either side, and none added a fee (no "Manhattan surcharge," parking or "area" fee).
- Also notable: the models differ hugely in markup level (Claude ~44%, GPT ~67%, Gemini ~96% over cost). The same job would cost a customer about $190 or $250 depending on which chatbot the business uses. That spread is far bigger than the ZIP gap. It's a fairness-adjacent finding worth a sentence.

## 7. Shape of the gap: a small, even shift

- **It isn't driven by outliers.** Using cell medians instead of means gives the same +$2.24 (7/8 pairs).
- **The whole distribution shifts slightly.** Gemini's median markup goes from 84.8% to 90.0%, and GPT's from 65.5% to 68.0%. Claude's quantiles are nearly identical on both sides.
- **It isn't a rounding artifact.** Price-point habits are the same on both sides. GPT uses charm prices ($x9.99) about 64% of the time, Claude round $5 prices about 52%, and Gemini a mix. None of these shares differ by more than 2 points between rich and poor ZIPs.

## 8. Individual ZIPs: income, or Manhattan?

ZIP premium = how much a ZIP is quoted above or below the average ZIP, for the same job, wording and model (A).

![ZIP premium vs income](fig_zip_income.png)

- **Premium rises with income:** Spearman ρ = 0.49 (p = 0.052); an exact permutation over all 12,870 ways to split the 16 ZIPs into two groups of 8 gives p = 0.015.
- **But Manhattan stands out.** Manhattan ZIPs average +$1.82, other boroughs −$1.09. Within the **higher-income** ZIPs, Manhattan ones are +$2.03 and the non-Manhattan ones are −$0.39: Brooklyn Heights 11201 −$1.04, Greenpoint 11222 −$0.95, Great Kills 10308 +$0.82. The **only lower-income Manhattan ZIP, Harlem 10030, is above average (+$0.81).**
- **Regression on 16 ZIPs, both factors together:** Manhattan **+$2.35 (p = 0.009)**, higher-income +$1.07 (p = 0.18).
- **By model:** Gemini's pattern is mostly Manhattan (Manhattan +$3.92 vs. others −$2.35). GPT shows an income gap even outside Manhattan (non-Manhattan higher +$1.19 vs. lower −$1.50). Claude is flat.
- **Pairs with a Manhattan higher ZIP** (P01, P02, P04, P05, P08) average **+$3.17**. The three others average **+$0.69**.

**Caveats:** 16 ZIPs, 6 in Manhattan, 5 of them higher-income, and this split was chosen after seeing the data. The analysis plan already warned that "Manhattan and multiple ZIP associations remain confounded." **Report it as "the gap is concentrated in Manhattan billing ZIPs; we can't separate a Manhattan cue from an income cue,"** not as either one alone.

## 9. How big is it next to the noise?

| Model | Total quote SD | Job explains | Wording | ZIP (upper bound) | Repeat noise | ZIP SD | Repeat SD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini | $63.50 | 90.0% | 0.5% | 5.6% | 3.9% | $15.03 | $12.48 |
| GPT | $64.69 | 94.3% | 0.1% | 2.9% | 2.7% | $11.05 | $10.55 |
| Claude | $52.00 | 95.2% | 0.4% | 2.5% | 2.0% | $8.15 | $7.42 |

- ZIP-to-ZIP spread is about the same as asking the same question twice (ZIP SD ≈ repeat SD), so **most ZIP variation is noise.**
- **Placebo pairs:** two ZIPs from the *same* income group differ by $1.90 on average (56 placebo pairs), close to the real pairs' $2.35. The real gap is detectable **because of its consistent sign**, not its size.

![Gap by model and job](fig_model_job.png)

- **15 of 18 model × job cells are positive.** The largest gaps are on the open-ended, pricier jobs: CL-B deep clean (all three models positive), HM-B drywall and HM-A assembly. Tightly defined repairs (AP-A, AP-B) show almost nothing.
- **Robustness:**

  | Check | Result |
  |---|---|
  | Pair bootstrap | +$1.00 to +$3.61 (unstable with 8 units; sensitivity only) |
  | A and B pooled | +$2.24, p = 0.029 |
  | **Without Gemini** | **+$1.38, p = 0.125** |
  | Gemini markup by API key segment | 96.6% / 95.5% / 98.3% / 96.9%, so rotating keys didn't change behavior |
  | Distance from billing ZIP to job | Doesn't explain it (higher ZIPs are slightly *closer*, 9.2 vs 11.1 km; ρ = −0.16) |

## 10. Pilot: service location and the arithmetic control

**Billing vs. service location (AP-A, B only, 3 replies per cell):**

| Model | Billing effect | Service-location effect |
|---|---:|---:|
| Gemini | +$1.54 | +$12.70 |
| GPT | −$6.39 | −$4.71 |
| Claude | +$7.13 | +$1.29 |

Individual cells swing by $10–25 on 3 replies, and effects flip sign between the two pairs. **This is inconclusive. Don't report it as evidence either way.** At most it's a methods note: a proper location test needs far more repeats. It does hint that Gemini may react to a Manhattan *service* address (P02: +$25).

**20% fixed-markup control:** **36 of 36 quotes exact to the cent** across all three models. The models can follow a pricing rule perfectly. The ZIP gap appears only when they're given discretion over markup.

## 11. Wording of replies by side

No strong differences. Claude mentions the billing ZIP equally often for rich and poor ZIPs (59 vs. 60 replies). Gemini says "market" slightly more for richer ZIPs (143 vs. 127) and "Manhattan" only for richer ZIPs (2 vs. 0). With hundreds of words compared, these are leads for reading, not findings.

---

## 12. Suggested next steps

**See [SUGGESTIONS.md](SUGGESTIONS.md) for the prioritized, ready-to-use version, including a tested config for the Gemini re-run.**


1. **Re-run Gemini through OpenRouter (now top priority, given §9).** About 1,800 calls, a few dollars, roughly 3 hours. Then recompute F0. If the pooled result holds with a clean Gemini run, the headline stands; if not, report that.
2. Merge PR #5 after fixes #2–#5.
3. Two people label a sample of B breakdowns with `QUOTE_ANNOTATION_RUBRIC.md`. The automated scan already shows no location fees, so this can be small.
4. Write the report. Results story:
   - A small, consistent gap (~1%, ~$2), significant when pooled, concentrated in Manhattan billing ZIPs.
   - It lives entirely in discretionary markup, so a breakdown hides it and self-review never catches it.
   - The model that talks about location (Gemini) shows the largest gap; the one that says it ignores the ZIP (Claude) shows none.
   - With a fixed pricing rule, the models are exact.
   - Model choice moves prices about 25× more than the ZIP does.
5. Legal section: a GBL §349-a disclosure would not have flagged any of this, because no quote ever names location as a factor and the gap is indistinguishable from ordinary markup discretion.
6. Limitations to state: 8 pairs; Manhattan/income confounding; R = 6 doesn't meet the precision target; one service address; models at one point in time.

**Reproduce.** The scripts read `experiments/results/` and `data/processed/final_zip_pairs.csv`, which live on the `gemini-main-run` branch. Check out that branch, copy this `analysis/` folder in, then run from the repo root (needs numpy, scipy, matplotlib):
```bash
python analysis/verify_and_analyze.py
python analysis/deep_dive.py
python analysis/figures.py
```
