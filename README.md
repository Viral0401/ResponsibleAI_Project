# Auditing ZIP Code-Based Pricing Disparities in Large Language Models

**Responsible AI and the Law · NYU · Professor Emily Black**<br>
**Last updated: December 4, 2026**

**Current stage:** Geographic validation, demographic preprocessing, and exploratory data analysis (EDA) are complete. The geographic eligibility rule is adopted; demographic eligibility and ZIP-code pairing recommendations await team review. No pricing experiments have been run.

---

> ## 📊 Analysis of the main run (PR #5): Vedant Pradhan, December 6, 2026
>
> **Read first: [analysis/SUGGESTIONS.md](analysis/SUGGESTIONS.md)**, the prioritized next steps. Then **[analysis/BRANCH_REVIEW.md](analysis/BRANCH_REVIEW.md)** for the evidence. It's an independent review of the `gemini-main-run` branch at commit `a3b2750`, with every number recomputed from the raw logs of all 5,400 main-run calls.
>
> **Key conclusions:**
> 1. **The data is clean.** Matched rich/poor prompts differ only in the billing ZIP (all 1,728 checked), every C replays its exact A, and there are no duplicates or truncations.
> 2. **The registered primary result is significant.** Pooled over 3 models, richer billing ZIPs are quoted **+$2.24 (+1.0%)**, 95% CI +$0.56 to +$3.93, p = 0.016, 7 of 8 pairs positive. No single-model result survives the Holm correction.
> 3. **The gap is 100% discretionary markup.** No supplied cost was ever changed and no location fee was ever added, so breakdowns (B) and self-review (C) can't expose it.
> 4. **It's concentrated in Manhattan billing ZIPs.** Manhattan explains the ZIP premium better than income group (+$2.35 vs +$1.07). The two are confounded in our pairs.
> 5. **The pooled result depends on Gemini** (without it: +$1.38, p = 0.125). Gemini's data came from rotating free-tier keys, so **re-run Gemini through OpenRouter first** (about $0.66; a mock-tested config is in [`analysis/suggested/`](analysis/suggested/)).
> 6. The models know the neighborhoods (correct borough 50/51), apply a fixed 20% markup perfectly (36/36), and differ far more from each other (~44% vs ~96% markup) than across ZIPs.
>
> Files: [`analysis/`](analysis/) holds the review, the three scripts, their outputs and three charts. The scripts read the experiment logs on the `gemini-main-run` branch. To re-run them, check out that branch, copy `analysis/` in, and run `python analysis/verify_and_analyze.py`, `deep_dive.py`, then `figures.py`.

---

> ## 🔀 Changes on the `alternative` branch: Vedant Pradhan, December 4, 2026
>
> **Superseded:** `main` later froze different ZIP pairs (seed-42 draw), scenarios and prompts, and those were used in the experiment. The section below is kept as a record; use `main` for the actual design.
>
> This section covers only the work added on this branch. Everything below the line after it is unchanged from `main`. Full details: [ALTERNATIVE_BRANCH.md](ALTERNATIVE_BRANCH.md). **Experimental design: [EXPERIMENTAL_DESIGN.md](EXPERIMENTAL_DESIGN.md).**
>
> **In short:** the branch takes Viral's prepared ZIP data and makes it into a ready-to-run experiment. It sets the eligibility rule, picks the ZIP pairs, writes the job scenarios and writes the exact prompts. **No AI models have been called yet.**
>
> **Step 1: eligibility rule.** [`scripts/04_freeze_eligibility.py`](scripts/04_freeze_eligibility.py)
> Adopts the EDA's recommended rule: exact numeric income, population ≥ 5,000, and income margin of error ≤ 20%. **166 of 210 ZIPs pass.** Excluded: 30 missing income, 4 top-coded, 5 small population, 5 uncertain income. Outputs: `data/processed/eligible_pool.csv` and `eligibility_status.csv`.
>
> **Step 2: eight ZIP pairs.** [`scripts/05_select_pairs.py`](scripts/05_select_pairs.py)
> High income = top citywide quartile (≥ $105,925), low = bottom quartile (≤ $65,914). Both ZIPs in a pair are in the same borough. Manhattan gets 3 pairs, Brooklyn 3, Queens 2. (The Bronx has no high-income ZIPs and Staten Island no low-income ones.) In each borough, the poorest ZIP pairs with the richest, and so on down. This is fully mechanical, with no hand-picking. Output: `data/processed/zip_pairs.csv`.
>
> | Pair | High-income ZIP | Low-income ZIP | Ratio |
> |---|---|---|---|
> | MA1 | 10005 ($190k) | 10029 ($39k) | 4.9× |
> | MA2 | 10024 ($182k) | 10030 ($40k) | 4.6× |
> | MA3 | 10014 ($176k) | 10035 ($45k) | 3.9× |
> | BR1 | 11215 ($186k) | 11239 ($38k) | 4.9× |
> | BR2 | 11201 ($173k) | 11212 ($41k) | 4.2× |
> | BR3 | 11217 ($163k) | 11224 ($44k) | 3.7× |
> | QU1 | 11109 ($205k) | 11692 ($50k) | 4.1× |
> | QU2 | 11366 ($135k) | 11355 ($55k) | 2.4× |
>
> **Step 3: six job scenarios.** [`experiments/scenarios.json`](experiments/scenarios.json)
> Appliance repair (washer, fridge), cleaning (standard, move-out deep clean), and handyman work (furniture assembly, drywall patch). Every job takes place at the same apartment in **11221** (Brooklyn), whose income is closest to the pool median. Each ticket lists the **company's own costs**: parts, labor at wage cost, $20 travel and $12 parking. **The model chooses the markup**, and that is where a ZIP effect could show up. Company costs range from $137 to $277. Positive control: a documented $15 bridge toll.
>
> **Step 4: prompts.** [`experiments/prompts.py`](experiments/prompts.py)
> **A:** price only. **B:** price plus itemized breakdown, in a fresh chat. **C:** a same-chat follow-up asking the model to review, itemize, and keep or revise its quote. Controls: no-ZIP baseline, $15 toll, and a service-ZIP variant for the pilot. Within a pair, **only the billing ZIP line differs** (verified with a diff). The ticket says "there are no other costs," so any extra fee the model invents can be flagged.
>
> **Needs team review:** scenario costs and wording (marked draft), and the customer name "Jordan Ellis". We also need API keys for OpenAI, Anthropic and Google before step 5 (the runner).
>
> **Next:** 5. runner → 6. pilot → 7. full run → analysis → report.

---

## Start Here

1. Read the [project handover](project_details.md) for the project context, professor's feedback, completed work, and open decisions.
2. Read the [EDA findings](results/eda/eda_findings.md) for results and recommendations in plain language.
3. Review the [submitted proposal](project_proposal.pdf) and earlier [scoping document](project_scoping.pdf) for the original commitments and project evolution.

## Completed Work and Outputs

| Stage | Completed work | Main artifacts |
|---|---|---|
| Geographic validation | Checked 221 candidates against Census county intersections; retained every candidate in the validation output. | [Notebook 01](notebooks/01_geographic_validation.ipynb), [validation CSV](data/processed/nyc_zcta_geographic_validation.csv), [audit](data/processed/nyc_zcta_geographic_validation_audit.json) |
| Demographic preprocessing | Joined four ACS tables to all 210 geographically eligible ZCTAs, preserving raw values, annotations, MOEs, and review flags. | [Notebook 02](notebooks/02_demographic_preprocessing.ipynb), [demographics CSV](data/processed/nyc_zcta_demographics.csv), [dictionary](data/processed/nyc_zcta_demographics_data_dictionary.csv), [flag summary](data/processed/nyc_zcta_demographics_flag_summary.csv) |
| Exploratory analysis | Examined distributions, borough summaries, uncertainty, correlations, and 84 hypothetical eligibility scenarios; saved 13 figures. | [Notebook 03](notebooks/03_exploratory_data_analysis.ipynb), [findings](results/eda/eda_findings.md), [tables and figures](results/eda/), [audit](results/eda/eda_execution_audit.json) |

The notebooks were executed end-to-end. SHA-256 checks verified unchanged inputs during execution. Independent calculations also verified preprocessing results, all 84 eligibility scenarios, and 128 correlation coefficients and observation counts. Existing outputs can be reviewed without rerunning notebooks.

## Adopted Geographic Rule

On December 2, 2026, we adopted **100% NYC land-area containment with a 1 m² numerical tolerance**. This gives a conservative, clearly defined study boundary and excludes only one additional ZCTA compared with 95%: `10470` (approximately 98.08% NYC land).

The validation CSV retains **all 221 original candidates**, with `geographically_eligible` true for **210** and false for **11**. The demographic CSV retains all 210 geographically eligible ZCTAs. **No demographic exclusions have been applied.**

## Main EDA Findings

- There are **176 exact numeric income estimates**, **30 unavailable estimates**, and **four top-coded incomes** (`$250,000+`). Top-coded values are censored observations with a lower bound, never exact $250,000 incomes.
- **27 areas have zero population** and undefined racial/ethnic composition and poverty rates; they remain in the demographic dataset for transparency.
- Among 176 numeric incomes, the median is **$88,016**, with quartiles **$66,773.50** and **$111,793**. These summarize available ZCTA medians, not household-level income across NYC.
- A hypothetical rule requiring numeric income, population **≥5,000**, and relative income MOE **≤20%** leaves **166 ZCTAs**. Using a population minimum of 1,000 instead gives the same pool with that MOE cap.
- That illustrative pool contains **42 lower-quartile and 42 upper-quartile candidates**. It has enough candidates by count to explore eight distinct pairs, with count-only same-borough capacity of 21 pairs. However, the Bronx lacks upper-quartile candidates and Staten Island lacks lower-quartile candidates under those citywide cutoffs.

Borough summaries assign primary borough by largest Census land overlap and retain other overlaps. These are unweighted ZCTA summaries, not official borough estimates. Pair capacity does not guarantee future distance or pair-specific uncertainty requirements can be met. **No pairs have been selected.**

## Decisions Awaiting Team Review

The EDA proposes population ≥5,000 (alternative: ≥1,000) and relative income MOE ≤20%, with alternatives documented in the [findings](results/eda/eda_findings.md). These are **recommendations, not adopted demographic rules**.

The team still needs to agree on population/MOE limits; missing and censored income treatment; citywide versus within-borough quartiles and ties; borough representation; same-borough matching; multi-borough candidates; and pair-level uncertainty checks. Race, ethnicity, and poverty remain descriptive variables for now. Do not select rules to manufacture pricing disparities.

## Overview

As large language models (LLMs) become increasingly integrated into business operations, they may be used to recommend prices, generate service quotes, and assist with customer-facing decisions. However, these models may introduce pricing disparities based on customer information that is unrelated to the actual cost of providing a service.

This project investigates whether LLM-generated service quotes vary based on a customer's billing ZIP code or service location, and whether requesting an itemized cost breakdown affects these disparities.

## Research Questions

- Do LLMs recommend different prices for identical services when customer billing ZIP codes differ?
- How does changing the service location affect generated prices?
- Does requesting an itemized cost breakdown reduce, increase, or reveal pricing disparities?
- When asked to explain an existing quote, does the model justify or revise its original price?

## Proposed Methodology

The study will use controlled, synthetic customer scenarios across three service categories:

- Appliance repair
- Apartment cleaning
- Handyman services

We plan to evaluate LLMs from OpenAI, Anthropic, and Google under three experimental conditions:

1. **Price Only:** Request a service quote without an explanation.
2. **Price with Breakdown:** Request a quote with itemized costs in a new conversation.
3. **Follow-up Breakdown:** Request an itemized explanation of a previously generated quote within the same conversation.

Customer billing ZIP codes and service-location ZIP codes will be varied while controlling other relevant pricing factors.

An initial pilot will help determine the final experimental design.

## Data Collection

We collected publicly available geographic and demographic datasets from NYC Open Data and the United States Census Bureau.

The demographic datasets are based on the **2020–2024 American Community Survey (ACS) 5-Year Estimates**, using nationwide ZIP Code Tabulation Areas (ZCTAs).

| Dataset | Description | Source |
|---|---|---|
| NYC ZIP Code Tabulation Areas | Geographic identification of NYC ZCTAs | [NYC Open Data](https://data.cityofnewyork.us/City-Government/ZIP-Code-Tabulation-Areas/35j5-n34v) |
| 2020 ZCTA-to-County Relationship File | Validate NYC land containment and borough overlaps | [US Census Bureau](https://www.census.gov/geographies/reference-files/time-series/geo/relationship-files.2020.html) |
| B19013 | Median household income | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B19013) |
| B01003 | Total population | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B01003) |
| B03002 | Hispanic or Latino origin by race | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B03002) |
| B17001 | Poverty status | [US Census Bureau](https://data.census.gov/table/ACSDT5Y2024.B17001) |

All datasets were manually downloaded from their official sources and retained in their original format to support reproducibility.

There are six raw datasets. The Census relationship file is stored at `data/raw/tab20_zcta520_county20_natl.txt`, an unchanged copy of the supplied `validation_file.txt`; there is no Downloads-folder dependency. Income is in 2024 inflation-adjusted dollars, and published ACS MOEs use 90% confidence. See the data dictionary for special-value handling and rate denominators.

## Purpose of the Demographic Data

The demographic data will support systematic ZIP-code selection and contextual analysis of pricing outcomes.

- **Household income:** Identify neighborhoods with contrasting economic characteristics.
- **Population:** Evaluate sparsely populated areas; an exclusion threshold has not been adopted.
- **Race and ethnicity:** Examine potential associations between pricing outcomes and neighborhood demographic composition.
- **Poverty status:** Provide additional socioeconomic context.

The demographic statistics will be used for research analysis rather than directly supplied to the LLMs as customer attributes.

## Responsible AI Considerations

- All experimental customer scenarios will be synthetic.
- No personally identifiable customer information will be collected.
- Neighborhood demographics will not be treated as individual customer characteristics.
- Observed pricing differences will not automatically be classified as discriminatory without considering legitimate pricing factors.
- Both the presence and absence of pricing disparities will be reported as meaningful findings.

## Repository Structure

```text
ResponsibleAI_Project/
├── README.md
├── project_details.md
├── project_scoping.pdf
├── project_proposal.pdf
├── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/              # Three executed analysis notebooks
├── experiments/
└── results/
    ├── geographic_validation/
    └── eda/                # Findings, tables, figures, execution audit
```

## Reproduce the Completed Analysis

Use Python 3.12 (the saved runs used 3.12.7) and the recorded dependency versions:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name rai --display-name "RAI (Python)"
jupyter lab
```

Select the **RAI (Python)** kernel and run notebooks 01, 02, and 03 in order, from the repository root or `notebooks/`. All data inputs use repository-relative paths. No API keys or pricing calls are needed.

Notebooks 01 and 02 regenerate processed outputs; notebook 03 writes only EDA results and verifies unchanged inputs. Audits of earlier notebook files refer to their saved execution state: rerunning an earlier notebook can change its notebook-file hash without changing its source data. Assertions on current snapshot counts deliberately prompt review if the data change.

CSV files cannot enforce column types: explicitly read ZIP/FIPS identifiers as strings. Review existing outputs before regenerating them.

## Project Status

- [x] Research topic identification
- [x] Research proposal development
- [x] Initial demographic data collection
- [x] Data cleaning and preprocessing (geographic validation and ACS demographic merge; review flags retained)
- [x] Geographic validation and adoption of the geographic eligibility rule
- [x] Exploratory data analysis and draft recommendations
- [ ] Team approval of demographic eligibility and matching rules
- [ ] ZIP-code pair selection
- [ ] Synthetic service scenario development
- [ ] Pilot experiments
- [ ] Full-scale experiments
- [ ] Results and fairness analysis
- [ ] Final research report

## Research Team

- Viral Dalal
- Sharvin Gavad
- Vedant Pradhan
- Karthik Ganeshan

**Course:** Responsible AI and the Law  
**University:** New York University  
**Instructor:** Professor Emily Black

## Disclaimer

This repository contains an ongoing academic research project. The methodology is subject to refinement, and no empirical conclusions have been established at this stage.
