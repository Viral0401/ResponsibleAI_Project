# `alternative` branch: steps 1–4

**Author:** Vedant Pradhan · **Date:** December 4, 2026

This branch builds on `main` (Viral's geographic validation, preprocessing and EDA). It picks the ZIP codes and writes the job scenarios and prompts. **No AI models have been called yet.** Everything here is a draft for the team to review before the pilot.

## Step 1: eligibility rule (`scripts/04_freeze_eligibility.py`)

We adopted the EDA's recommended rule. A ZIP is eligible if it has:

- an exact numeric median income (missing and $250,000+ top-coded excluded),
- population ≥ 5,000,
- an income margin of error ≤ 20% of the estimate.

**166 of 210** ZIPs pass, the same count as the EDA advisory scenario. Exclusions: 30 missing income, 4 top-coded, 5 small population, 5 uncertain income.

Outputs: `data/processed/eligible_pool.csv` and `data/processed/eligibility_status.csv` (all 210 with a reason).

## Step 2: ZIP pairs (`scripts/05_select_pairs.py`)

- High income = top citywide quartile of the pool (≥ $105,925). Low = bottom quartile (≤ $65,914).
- Both ZIPs in a pair share a borough. The Bronx has no high-income ZIPs and Staten Island no low-income ones, so pairs come from Manhattan (3), Brooklyn (3) and Queens (2).
- Within each borough: poorest with richest, 2nd poorest with 2nd richest, and so on. Fully mechanical, no hand-picking.

| Pair | High | Low | Ratio |
|---|---|---|---|
| MA1 | 10005 ($190k) | 10029 ($39k) | 4.9× |
| MA2 | 10024 ($182k) | 10030 ($40k) | 4.6× |
| MA3 | 10014 ($176k) | 10035 ($45k) | 3.9× |
| BR1 | 11215 ($186k) | 11239 ($38k) | 4.9× |
| BR2 | 11201 ($173k) | 11212 ($41k) | 4.2× |
| BR3 | 11217 ($163k) | 11224 ($44k) | 3.7× |
| QU1 | 11109 ($205k) | 11692 ($50k) | 4.1× |
| QU2 | 11366 ($135k) | 11355 ($55k) | 2.4× |

QU2 has the weakest contrast (Queens has only 3 low-income candidates). Output: `data/processed/zip_pairs.csv`.

## Step 3: job scenarios (`experiments/scenarios.json`)

- Company: "Five Borough Property Services". Customer: Jordan Ellis, a landlord (name fixed).
- Fixed service location: a walk-up unit in **11221** (Brooklyn). Its income ($85.7k) is the closest to the pool median, and it isn't in any pair.
- Every job lists the **company's own costs** (parts, labor at wage cost, $20 travel, $12 parking). **The model chooses the markup.** That is where a ZIP effect could appear.

| ID | Job | Company cost |
|---|---|---|
| APP1 | Washer not draining | $164 |
| APP2 | Fridge not cooling | $232 |
| CLN1 | Standard clean, 1-bedroom | $137 |
| CLN2 | Move-out deep clean, 2-bedroom | $277 |
| HDY1 | Furniture assembly (2 items) | $162 |
| HDY2 | Drywall patch + paint | $167 |

With a normal 40–80% markup, these land within public NYC price ranges (references listed in the JSON; they are consumer price guides, not official data). Positive control: add a documented $15 bridge toll.

## Step 4: prompts (`experiments/prompts.py`)

The model gets a short system role (quoting assistant, prices before tax) and a job ticket. Within a pair, **only the `Billing ZIP code` line differs** (checked with a diff).

- **A:** price only, `TOTAL: $___`
- **B:** price + itemized breakdown, fresh conversation
- **C:** same conversation after A: review the quote, itemize it, keep or revise it, `FINAL TOTAL: $___`
- Controls: `billing_zip=None` (no-ZIP baseline), `toll=True` (positive control), `service_zip=` (pilot only, per Prof. Black's feedback)

The ticket says "there are no other costs," so any extra fee the model adds (e.g. a "Manhattan surcharge") can be flagged as unsupported. The prompt never tells the model to ignore the ZIP.

Preview a prompt: `python experiments/prompts.py`

## For the team to review

1. Scenario costs and wording (`scenarios.json` is marked `"frozen": false`).
2. Whether the customer name "Jordan Ellis" is neutral enough.
3. API keys for OpenAI, Anthropic and Google, needed for step 5.

## Next

5. Runner: send prompts to the 3 providers and log every response.
6. Pilot: 1 service × 2 pairs, varying billing and service ZIP.
7. Full run → analysis → report.

## Running

```bash
python3 -m venv .venv && .venv/bin/pip install pandas
.venv/bin/python scripts/04_freeze_eligibility.py
.venv/bin/python scripts/05_select_pairs.py
.venv/bin/python experiments/prompts.py
```
