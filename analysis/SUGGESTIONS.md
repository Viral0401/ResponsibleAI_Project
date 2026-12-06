# Suggestions for moving forward

**From:** Vedant Pradhan · **Date:** December 6, 2026
**Based on:** `gemini-main-run` at `a3b2750`, the latest commit, with no newer commits or PR #5 comments as of this writing. Evidence for each point is in [BRANCH_REVIEW.md](BRANCH_REVIEW.md).

The items are in priority order. Items 1–3 should happen before we merge PR #5 and start writing.

---

## 1. Re-run Gemini through OpenRouter (highest priority)

**Why:**
- The Gemini main run rotated **4 free-tier keys** to get past Google's 500/day limit. Our own summary notes that Google's terms ask users not to work around usage limits. For a Responsible AI project, a grader may object.
- Gemini also ran on a **different service** (direct API) than GPT and Claude (OpenRouter).
- **The headline depends on it.** Pooled F0 is +$2.24, p = 0.016 with Gemini, and +$1.38, p = 0.125 without it.

**Cost and time:** about **$0.66**, estimated from Gemini's actual token usage (1.22M in, 0.12M out at $0.30/$2.50 per M). The run takes about 1–3 hours. The $25 ceiling has about $24 left.

**Ready to use:** [`suggested/config_gemini_openrouter.json`](suggested/config_gemini_openrouter.json). It's identical to `experiments/config.json` except that `google` uses `"api": "openrouter"`, slug `google/gemini-3.5-flash-lite`, host `google-ai-studio`, reasoning `minimal`. I tested it offline with the runner's mock mode: the full plan of 1,800 calls (A 576, B 648, C 576) runs, with C follow-ups and identity checks. **No live calls were made.**

**Steps** (on the `gemini-main-run` branch, with `OPENROUTER_API_KEY` set):

```bash
cp <this folder>/suggested/config_gemini_openrouter.json experiments/
CFG=experiments/config_gemini_openrouter.json
python experiments/run.py --plan smoke     --models google --config $CFG --run-name gemini-openrouter
python experiments/run.py --plan zip_check --models google --config $CFG --run-name gemini-openrouter
python experiments/run.py --plan main      --models google --config $CFG --run-name gemini-openrouter
```

- **Check the smoke reply first.** The provider name `Google AI Studio` is my best guess, as GPT's and Claude's names were before their smoke run. If the runner stops on identity, update `host` / `expected_providers` to what OpenRouter actually returns, then re-run smoke.
- Then re-analyze: `python analysis/verify_and_analyze.py --gemini-log main--gemini-openrouter.jsonl`, and the same flag for `deep_dive.py`.

**Decide this rule now, before seeing the new results, and write it in the decision sheet:**
> The OpenRouter Gemini run is the primary Gemini data. The free-tier run is reported in the appendix as a sensitivity check, with the key rotation disclosed. F0 is recomputed with the OpenRouter run and reported **whatever it shows**.

Fixing this rule in advance is what keeps the re-run from looking like cherry-picking.

## 2. Fix the summaries before merging PR #5

| Where | Change |
|---|---|
| `OPENROUTER_MAIN_SUMMARY.md`, top | Add the **registered primary result (F0)**: pooled over 3 models, +$2.24 (95% CI +$0.56 to +$3.93), t p = 0.016, 7/8 pairs. It's currently missing, and it's the outcome our analysis plan names as primary. |
| Same file, "What it shows" | Add **Holm-adjusted p** for the five F1 contrasts. GPT A becomes p = 0.075, so "the 95% interval over pairs excludes zero" should carry "(not significant after Holm correction)". |
| Both summaries, knowledge-check bullet | Replace *"a gap cannot be read as the model acting on known income"* with: *"Models gave the correct borough for 50 of 51 ZIP answers and correct neighborhood names, but declined to state a dollar income. They can tell these neighborhoods apart, though they don't report income figures."* |
| Both summaries | Note that **no supplied expense was ever changed** and **no location fee was ever added**. The entire gap is in the markup line. This is the main answer to the breakdown question. |

The fastest route is to merge [`analysis/`](.) into the PR branch, so the F0/F1 numbers come from a script anyone can re-run.

## 3. Bring the decision sheet up to date

`docs/FINAL_TEAM_DECISIONS.md` still marks most rows **"Pending,"** although the main run used them. Before writing, record what was actually used and when, so the methods section matches the record:

- Customer framing, service ZIP 11378, price policy, A/B/C wording, the three wordings, controls, primary outcome (A dollar gap), inference plan: **used in the main runs, 2026-12-05/06.**
- Practical margin δ = $5 and precision h = $2.50: **never approved before data.** So we **should not claim equivalence** ("the gap is negligible"); report the size descriptively.
- The Gemini decision from item 1, written down **before** the re-run.

## 4. How to frame the results in the report

Each point below is backed by numbers in BRANCH_REVIEW.md. Write the text yourselves; this is only the shape.

1. **Main result:** a small, consistent gap (about $2, 1% of the quote) favoring lower-income billing ZIPs, significant only when pooled. All exploratory, per our plan.
2. **Where it lives:** entirely in discretionary markup. Breakdowns can't expose it, and self-review never catches it (1 revision of 1¢ out of 1,728).
3. **Geography caveat:** it's concentrated in **Manhattan** billing ZIPs. We can't separate a Manhattan cue from an income cue with these pairs. Our own analysis plan predicted this confound.
4. **Model differences:** Gemini > GPT > Claude. Claude explicitly says the billing ZIP doesn't affect price. Gemini sometimes treats a Manhattan billing ZIP as a location ("Queens/Manhattan profile").
5. **Rules vs. discretion:** with a fixed 20% markup, all 36 quotes were exact. The gap appears only when the model chooses the markup. That's a concrete policy lever.
6. **Bigger issue:** the choice of model moves the price by about $60 for the same job (Claude ~44% markup vs. Gemini ~96%), against a $2 ZIP gap.
7. **What not to claim:** that the pilot's service-location test shows anything (3 replies per cell, inconclusive); that the gap is caused by income or race; that it's legally actionable; that the gap is "negligible" (no margin was approved in advance).

## 5. Legal section

The points that follow from the data:
- A **GBL §349-a** disclosure ("this price was set by an algorithm using your personal data") wouldn't have flagged anything here. No quote ever names location as a factor, and the gap is indistinguishable from normal markup discretion.
- The transparency remedy (an itemized breakdown) also fails: the gap moves into the "markup" line, so itemization exposes nothing.
- Limit the claims to the simulation (the proposal already says this).

## 6. Optional, only if items 1–3 are done and time remains

| Option | What | Cost | Caution |
|---|---|---|---|
| A. Manhattan vs. income follow-up | A small separate run that adds Manhattan lower-income ZIPs (e.g. 10029, 10035) and non-Manhattan higher-income ZIPs, same jobs | ~$1, a few hours | **Must be labeled a separate, post-hoc follow-up**, with its rule written before running. It doesn't change the frozen 8 pairs or F0. |
| B. More repeats | R = 12 instead of 6 for all three models | ~$2 | Narrows intervals; doesn't add geographic units. Only if decided before looking. |
| C. Breakdown annotation | Two of us label ~60 B replies with `QUOTE_ANNOTATION_RUBRIC.md` | Time only | The automated scan found no location fees, so a small sample with κ is enough. |

## 7. Repository housekeeping

- **PR #3 (`review-fixes`)** is still open with requested changes, but the experiment ran on `main`'s design. Close it with a note, or merge only the parts still wanted.
- **`alternative`** (my branch) holds this analysis. Its older steps 1–4 are marked superseded. Once the analysis is merged into the PR, the branch can be left as a record.
- Pin a single place for final numbers (suggest `results/main_run/`) so the report and slides don't cite different versions.

---

**Summary of asks:**

| Who | What | When |
|---|---|---|
| Whoever has the OpenRouter key | Item 1: decide the rule, then re-run Gemini (~$0.66) | First |
| Sharvin | Item 2: summary fixes in PR #5 | Before merge |
| Anyone | Item 3: decision sheet | Before merge |
| Team | Items 4–5: report and legal section | After merge |
