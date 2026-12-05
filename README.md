# Auditing ZIP Code-Based Pricing Disparities in Large Language Models

**Responsible AI and the Law · NYU · Professor Emily Black**<br>
**Last updated: December 4, 2026**

**Current stage:** Task 08 now provides **six draft service scenarios and reproducible internal cost sheets** for independent human review. The eight fixed ZIP pairs / sixteen distinct ZCTAs and original Task06/07 artifacts are unchanged. Numerical costs are synthetic, evidence-traceable drafts; human service review, practical workload/material approval, final prompts and experiments remain pending. A draft [experiment protocol](docs/EXPERIMENT_PROTOCOL.md) now proposes the pricing policy, conditions and analysis plan.

## What the team should do next

### Changes from the December 4 audit

An audit of `main` re-ran the ZIP pipeline from the raw Census files (every number reproduces, and seed 42 reproduces the same eight pairs) and proposed the following changes, made on branch `fix/audit-findings`:

- **Model-facing job facts no longer mention discounts or premiums.** Every job listed "discounts, customer premiums" as excluded work, which would have told the model not to personalize prices, the behavior the audit measures. Notebook 06 now checks for this wording.
- **Consumer customer and a fixed job address.** The customer books a job at their parent's apartment and is billed at their own address (a personal/family purchase, inside N.Y. GBL §349-a's consumer definition). The job ZIP is `11378`, chosen by a written rule; see [`experiments/experiment_context.json`](experiments/experiment_context.json) and [`data/processed/service_location.json`](data/processed/service_location.json).
- **HM-B is now a single-visit door-hinge service (HM05).** The two-visit drywall patch relied on an unconfirmed drying stipulation and doubled travel and overhead. The change is recorded in [`scenario_amendments.csv`](data/scenarios/scenario_amendments.csv); Task07 files are unchanged.
- **Draft experiment protocol** in [`docs/EXPERIMENT_PROTOCOL.md`](docs/EXPERIMENT_PROTOCOL.md): pricing policy, conditions, controls, pilot, analysis plan (including a pre-registered Manhattan check), interpretations, and the rule to freeze and tag `protocol-v1` on GitHub before the first pilot call.
- **ZIP-knowledge check** ([`experiments/zip_knowledge_check.py`](experiments/zip_knowledge_check.py)) so a no-gap result can be told apart from models not knowing the ZIPs, plus shared API clients and offline tests (`python -m unittest discover tests`).

Tasks 01–05 completed the geographic/data preparation and fixed eight ZIP pairs. Task06 assembled the service literature and 70-record screening pool. Task07 refined eligibility and recommended six jobs. Task08 now supplies bounded scenario drafts, evidence-classified cost inputs, executable cost sheets, market comparisons and sensitivity analysis. **No LLM pricing outcomes have been collected.**

1. **Review the six recommendations independently.** Two team members should use the [review worksheet](docs/SERVICE_SELECTION_REVIEW_WORKSHEET.md), then reconcile disagreements and record approval or amendments. The worksheet is still blank; no review is claimed.
2. **Review the scenario and cost assumptions.** Start with the [Task08 report](results/scenario_costs/task08_findings.md). Check one-worker work times, supplies, wage/benefit proxies, paid travel, overhead and tax-exclusive stocked procurement. In particular, review the HM-B amendment (drywall patch replaced by single-visit hinge service) and its 0.5-hour allowance.
3. **Approve and freeze the job/cost specification.** Record decisions and retain prior versions. The lower/upper sensitivity cases are construction alternatives, not statistical confidence intervals or automatically added experimental conditions.
4. **Then finish the experimental protocol and prompts.** Review and edit the [draft protocol](docs/EXPERIMENT_PROTOCOL.md): pricing policy, conditions A/B/C (with a neutral same-conversation follow-up), paraphrases, controls and billing-ZIP versus job-address pilot cells. Then write the prompt files. Keep legitimate costs fixed within each comparison and keep demographic tables out of model inputs.
5. **Plan and authorize the pilot.** Agree on model versions/settings, repetitions, revised API budget, analysis units, logging and charge-labeling rubric before calls. Run the ZIP-knowledge check. Freeze the protocol and push the `protocol-v1` tag before the first pilot call; document changes as `protocol-v2` before the main run. Stable prices are a valid result.

The fixed ZIP sample is not being reopened. Draft services/costs, independent review and final experimental adoption are separate milestones; publishing this snapshot does not skip any of them.

## Start Here

Start with the [Task08 findings and complete cost table](results/scenario_costs/task08_findings.md), [cost-construction protocol](docs/SCENARIO_COST_CONSTRUCTION_PROTOCOL.md), [six scenario specifications](data/scenarios/service_scenarios.csv), [component cost sheets](data/scenarios/service_cost_components.csv), [summary CSV](data/scenarios/service_cost_summary.csv) and [executed notebook06](notebooks/06_service_scenario_cost_construction.ipynb). [Sources](data/scenarios/cost_evidence_sources.csv), [classified assumptions/derivations](data/scenarios/scenario_assumptions.csv), [market comparisons](data/scenarios/market_price_benchmarks.csv), [sensitivity](results/scenario_costs/cost_sensitivity_analysis.csv) and [validation audit](results/scenario_costs/task08_checks.json) make the draft reviewable. The notebook uses local repository inputs and generates totals; no Downloads dependency or network is needed. Costs exclude profit, markup and taxes. HM-B's patch/compound pairing and single-coat/two-visit finish need practical confirmation before adoption. Task08 produced drafts only; sharing these files does not constitute human approval. No experimental API run has occurred.

The following Task07 record remains the basis for pending service review; its historical “no numerical costs” status is superseded by Task08 authorization, not rewritten in the preserved artifacts.

For the current decision, read [Task 07 findings](results/service_selection/task07_findings.md), the [revised protocol](docs/SERVICE_SELECTION_PROTOCOL.md), [six recommended jobs](data/scenarios/recommended_service_jobs.csv), [revision audit](results/service_selection/service_selection_revision_audit.md) and [blank two-reviewer worksheet](docs/SERVICE_SELECTION_REVIEW_WORKSHEET.md). Task 07 replaces provisional service stratification with criterion-based purposive recommendations under a [frozen categorical rubric](docs/SERVICE_SELECTION_RUBRIC_Task07_v1.md). Exact professional duration is not mandatory for a controlled synthetic audit; technical scope and any actual compatibility claims still require support. This change does not affect the adopted ZIP Strategy C/seed 42.

The [original Task 06 protocol](docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md), [candidate ledger](data/scenarios/service_candidate_pool.csv), [source inventory](data/scenarios/service_evidence_sources.csv), [findings/Q&A](results/service_selection/service_selection_findings.md) and [literature review](docs/SERVICE_SELECTION_LITERATURE_REVIEW.md) remain historical evidence. No independent human review of the new recommendations has yet occurred.

Read **[How we arrived at the eight pairs](docs/ZIP_SELECTION_WALKTHROUGH.md)** for the complete path from raw data to the fixed experimental sample, including eligibility decisions, rejected strategy alternatives, the exact random procedure, and its limitations.

1. Read the [project handover](project_details.md) for the project context, professor's feedback, completed work, and open decisions.
2. Read the [EDA findings](results/eda/eda_findings.md) for results and recommendations in plain language.
3. Review the [submitted proposal](project_proposal.pdf) and earlier [scoping document](project_scoping.pdf) for the original commitments and project evolution.

## Completed Work and Outputs

| Stage | Completed work | Main artifacts |
|---|---|---|
| Geographic validation | Checked 221 candidates against Census county intersections; retained every candidate in the validation output. | [Notebook 01](notebooks/01_geographic_validation.ipynb), [validation CSV](data/processed/nyc_zcta_geographic_validation.csv), [audit](data/processed/nyc_zcta_geographic_validation_audit.json) |
| Demographic preprocessing | Joined four ACS tables to all 210 geographically eligible ZCTAs, preserving raw values, annotations, MOEs, and review flags. | [Notebook 02](notebooks/02_demographic_preprocessing.ipynb), [demographics CSV](data/processed/nyc_zcta_demographics.csv), [dictionary](data/processed/nyc_zcta_demographics_data_dictionary.csv), [flag summary](data/processed/nyc_zcta_demographics_flag_summary.csv) |
| Exploratory analysis | Examined distributions, borough summaries, uncertainty, correlations, and 84 hypothetical eligibility scenarios; saved 13 figures. | [Notebook 03](notebooks/03_exploratory_data_analysis.ipynb), [findings](results/eda/eda_findings.md), [tables and figures](results/eda/), [audit](results/eda/eda_execution_audit.json) |
| Eligibility and selection protocol | Adopted demographic rules and citywide income groups; verified graph matching, five-borough feasibility, and 48 robustness configurations without drawing a sample. | [Notebook 04](notebooks/04_zip_selection_protocol.ipynb), [eligibility audit](data/processed/nyc_zcta_eligibility.csv), [eligible pool](data/processed/nyc_zcta_eligible_pool.csv), [protocol](docs/ZIP_SELECTION_PROTOCOL.md), [findings](results/zip_selection/zip_selection_findings.md) |
| Final experimental ZIP selection | Frozen Strategy C/seed 42 method; first-valid sample accepted on attempt 1; independent eligibility, CI, coverage, and replay checks. | [Notebook 05](notebooks/05_final_zip_pair_selection.ipynb), [final pairs](data/processed/final_zip_pairs.csv), [selected ZCTAs](data/processed/final_experimental_zctas.csv), [findings](results/zip_selection/final_selection_findings.md), [audit](results/zip_selection/final_selection_audit.json) |
| Service-selection foundation | Reviewed original literature and NYC catalogs; recorded initial eligibility, uncertainty and exclusions; compared three methods and proposed an experimental-design roadmap. | [Archived protocol](docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md), [literature](docs/SERVICE_SELECTION_LITERATURE_REVIEW.md), [candidate pool](data/scenarios/service_candidate_pool.csv), [47 source records](data/scenarios/service_evidence_sources.csv), [findings](results/service_selection/service_selection_findings.md), [collection/access log](results/service_selection/research_log.md) |
| Service eligibility refinement and recommendations | Applied consistent family/operation evidence gates and six predefined slots; preserved 70 source-linked records, frozen rubric and original protocol; proposed six jobs without numerical costs. | [Revised ledger](data/scenarios/service_candidate_pool_revised.csv), [recommendations](data/scenarios/recommended_service_jobs.csv), [source supplement](data/scenarios/service_evidence_sources_supplement.csv), [Task 07 findings](results/service_selection/task07_findings.md), [audit](results/service_selection/service_selection_revision_audit.md), [checks](results/service_selection/task07_checks.json) |
| Draft scenarios and internal cost construction | Specified six jobs; classified numerical inputs as sourced/derived/synthetic; generated cost sheets, market checks and sensitivity; 65 checks passed and all 66 protected earlier files unchanged. | [Protocol](docs/SCENARIO_COST_CONSTRUCTION_PROTOCOL.md), [specifications](data/scenarios/service_scenarios.csv), [cost summary](data/scenarios/service_cost_summary.csv), [executed notebook06](notebooks/06_service_scenario_cost_construction.ipynb), [findings](results/scenario_costs/task08_findings.md), [reproduction check](results/scenario_costs/task08_reproduction_check.json) |

The notebooks were executed end-to-end. SHA-256 checks verified unchanged inputs during execution. Independent calculations also verified preprocessing results, all 84 eligibility scenarios, and 128 correlation coefficients and observation counts. Existing outputs can be reviewed without rerunning notebooks.

## Adopted Geographic Rule

On December 2, 2026, we adopted **100% NYC land-area containment with a 1 m² numerical tolerance**. This gives a conservative, clearly defined study boundary and excludes only one additional ZCTA compared with 95%: `10470` (approximately 98.08% NYC land).

The validation CSV retains **all 221 original candidates**, with `geographically_eligible` true for **210** and false for **11**. The original demographic CSV remains unchanged with all 210 geographic candidates. Task 04 adds separate eligibility outputs: all 210 rows with explicit audit reasons, and the 166-area primary eligible pool.

## Adopted Demographic Rules and Income Groups — Task 04

Population **≥5,000**, valid numeric median household income, and relative income MOE **≤20%** define the primary pairing pool; unavailable and top-coded incomes are excluded from primary pairing. These study-specific rules retain **166 ZCTAs**, exclude 44 from primary pairing, and preserve all 210 in the audit. Race, ethnicity, and poverty remain descriptive only.

Linear-interpolated quartiles recalculated from the 166-area pool are **Q1=$65,913.50** and **Q3=$105,925**. Inclusive cutoffs give **42 lower**, **82 middle**, and **42 higher** candidates. All boundary ties are included. Middle-income areas remain demographically eligible but outside the pairing tails.

With the proposed strict non-overlap screen for published 90% income intervals, A (citywide) has **1,764 candidate edges / 42 maximum disjoint pairs**; B (same primary borough) has **316 / 21**; C (citywide with five-borough endpoint coverage) has **1,764 local edges / 42 maximum disjoint pairs**. Eight-pair, five-borough coverage is computationally feasible for C. The CI screen currently removes no edges. These are graph feasibility results, not selected pairs or guarantees of representativeness.

## Final Experimental ZIP Pairs — Task 05

The [Task05-v1 protocol](docs/ZIP_SELECTION_PROTOCOL.md) and [registration](results/zip_selection/final_selection_registration.json) were frozen before sampling. Seed **42** was explicitly specified in Task 05, not searched. Explicit NumPy Generator/PCG64, canonical ZIP ordering, and whole-configuration rejection were used, with a maximum of **100,000** attempts. The **first configuration was valid on attempt 1**; no alternate sample was chosen.

| Pair | Lower ZIP | Higher ZIP | Lower income | Higher income | Difference |
|---|---|---|---:|---:|---:|
| P01 | 10030 | 10016 | $39,802 | $140,381 | $100,579 |
| P02 | 10457 | 10011 | $42,683 | $145,987 | $103,304 |
| P03 | 10473 | 10308 | $52,462 | $125,850 | $73,388 |
| P04 | 11206 | 10128 | $61,430 | $147,772 | $86,342 |
| P05 | 11208 | 10075 | $62,077 | $155,902 | $93,825 |
| P06 | 11223 | 11222 | $63,368 | $125,734 | $62,366 |
| P07 | 11239 | 11201 | $38,015 | $173,136 | $135,121 |
| P08 | 11691 | 10028 | $56,135 | $175,121 | $118,986 |

The sample covers **Bronx 2, Brooklyn 6, Manhattan 6, Queens 1, Staten Island 1**. Three pairs are within the same primary borough and five cross boroughs; all eight satisfy strict separation of published 90% income intervals. Borough coverage is minimum presence, not equal or population-proportional representation. The sample is not claimed to represent all NYC neighborhoods or individual demographic groups.

Use [final_zip_pairs.csv](data/processed/final_zip_pairs.csv) and [final_experimental_zctas.csv](data/processed/final_experimental_zctas.csv) as the **fixed geographic inputs for primary experiments**, regardless of later pricing disparities or stable pricing. Full descriptive comparisons and six figures are in the [final findings](results/zip_selection/final_selection_findings.md). The [audit](results/zip_selection/final_selection_audit.json) records input/output hashes, exact RNG/configuration, complete attempt trace, validation, timestamps, and Git provenance. Same-input and reversed/rotated-row replays produced identical pairs and traces; all protected prior inputs remain unchanged.

No automatic commit or push occurred. Task 04 inputs were uncommitted at registration, so the recorded Git HEAD is the base commit; file hashes identify the actual selection inputs.

## Main EDA Findings

This section records the earlier EDA stage; Task 04 adoption is documented above. The underlying EDA inputs and outputs remain unchanged.

- There are **176 exact numeric income estimates**, **30 unavailable estimates**, and **four top-coded incomes** (`$250,000+`). Top-coded values are censored observations with a lower bound, never exact $250,000 incomes.
- **27 areas have zero population** and undefined racial/ethnic composition and poverty rates; they remain in the demographic dataset for transparency.
- Among 176 numeric incomes, the median is **$88,016**, with quartiles **$66,773.50** and **$111,793**. These summarize available ZCTA medians, not household-level income across NYC.
- A hypothetical rule requiring numeric income, population **≥5,000**, and relative income MOE **≤20%** leaves **166 ZCTAs**. Using a population minimum of 1,000 instead gives the same pool with that MOE cap.
- That illustrative pool contains **42 lower-quartile and 42 upper-quartile candidates**. It has enough candidates by count to explore eight distinct pairs, with count-only same-borough capacity of 21 pairs. However, the Bronx lacks upper-quartile candidates and Staten Island lacks lower-quartile candidates under those citywide cutoffs.

Borough summaries assign primary borough by largest Census land overlap and retain other overlaps. These are unweighted ZCTA summaries, not official borough estimates. Pair capacity does not guarantee future distance or pair-specific uncertainty requirements can be met. **Historical EDA status:** no pairs were selected during EDA; Task05 subsequently selected the eight fixed pairs shown above.

## Decisions Adopted in Task 05 and Remaining Work

Task 04 adopts the demographic thresholds, primary censored-income exclusion, and citywide inclusive quartiles above after verification against EDA. Alternatives remain documented as robustness checks, not competing adopted rules.

Task 05 adopts Strategy C, the strict published-CI screen, at least one primary-borough endpoint per borough, largest-land primary borough with FIPS tie-break, seed 42, and first-valid rejection sampling with a 100,000-attempt cap. The sample above is final. Task 07 now recommends AP06 lid-switch replacement, AP07 external drain-hose clearance, CL01 routine cleaning, CL02 intensive cleaning, HM01 complete-kit table assembly and HM02 drywall patching for the six slots. Two team members should independently review evidence, revised gates, scope and closest alternatives before final adoption. Task08 subsequently authorized numerical draft costs; those sheets are now available for independent review and have not been permanently adopted. Pricing policy, model versions, prompts/controls, repetitions, budget and analysis remain open; do not replace ZIPs or jobs after seeing prices.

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
- **Population:** Apply the Task 04 primary-pool minimum of 5,000 and retain excluded rows in the eligibility audit.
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
│   ├── processed/
│   └── scenarios/          # Task06/07 ledgers and Task08 draft scenarios, inputs and costs
├── notebooks/              # Six executed analysis notebooks
├── docs/                   # ZIP/service protocols, literature, review worksheet and draft cost method
├── experiments/            # experiment context, service-location rule, ZIP-knowledge check, API clients
├── tests/                  # offline tests for experiment helpers
└── results/
    ├── geographic_validation/
    ├── eda/                # Findings, tables, figures, execution audit
    ├── zip_selection/      # Eligibility, pairing feasibility, robustness findings
    ├── service_selection/  # Task06/07 findings, collection logs and preservation checks
    ├── scenario_costs/     # Task08 findings, sensitivity, figures and execution audits
    └── zip_knowledge/      # planned ZIP-knowledge requests; scores after live runs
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

Select the **RAI (Python)** kernel. Existing outputs can be reviewed without rerunning notebooks. The completed preparation order was 01–04; notebook 05 reproduces the frozen final selection from the registered inputs using the same seed and checks the immutable first-draw record. All data inputs are repository-relative and no API keys/pricing calls are needed.

**After Task 05, do not blindly rerun notebook 04 over the final protocol:** its historical writer regenerates Task04-v1. The unchanged historical protocol is [archived](docs/ZIP_SELECTION_PROTOCOL_Task04_v1.md); the final protocol must retain its registered hash. Notebook 05 fails if that protocol or its protected input snapshots change. Reproduce Task 05 with the registered files and NumPy 1.26.4; any changed upstream snapshot requires a documented decision, not an automatic new draw.

Notebooks 01 and 02 regenerate processed outputs; notebook 03 writes only EDA results and verifies unchanged inputs. Audits of earlier notebook files refer to their saved execution state: rerunning an earlier notebook can change its notebook-file hash without changing its source data. Assertions on current snapshot counts deliberately prompt review if the data change.

**Task08 rerun:** open `notebooks/06_service_scenario_cost_construction.ipynb` and run all cells from the repository root or `notebooks/`. It reads the documented local cost/scenario inputs and regenerates its CSVs, findings, figures and checks without network/API access. Both working-directory executions produced eleven byte-identical exports; see the [reproduction audit](results/scenario_costs/task08_reproduction_check.json). Editing source inputs changes the draft and requires review; it does not authorize changing the frozen ZIP or historical service artifacts. Review saved results first.

CSV files cannot enforce column types: explicitly read ZIP/FIPS identifiers as strings. Review existing outputs before regenerating them.

## Project Status

- [x] Research topic identification
- [x] Research proposal development
- [x] Initial demographic data collection
- [x] Data cleaning and preprocessing (geographic validation and ACS demographic merge; review flags retained)
- [x] Geographic validation and adoption of the geographic eligibility rule
- [x] Exploratory data analysis and draft recommendations
- [x] Task 04 demographic eligibility and citywide income groups adopted after verification
- [x] Pairing feasibility, robustness checks, and proposed selection protocol
- [x] Task 05 pairing strategy, CI screen, borough coverage, seed 42, and 100,000-attempt procedure adopted
- [x] Eight final experimental ZIP pairs selected and independently validated
- [x] Task06 literature/catalog review and Task07 six provisional job recommendations
- [x] Task08 draft service specifications, reproducible internal costs, market checks and sensitivity
- [ ] Independent human service review and practical approval of scenario/cost assumptions
- [ ] Final job/cost adoption and experimental prompt/pricing-policy design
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
