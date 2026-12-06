# Project handover: Auditing ZIP-code-based pricing disparities in LLMs

**Course:** Responsible AI and the Law, New York University  
**Instructor:** Professor Emily Black  
**Team:** Viral Dalal, Sharvin Gavad, Vedant Pradhan, Karthik Ganeshan  
**Status:** Three-model collection and core numerical analysis complete; reporting and limitations review next. Exploratory automated breakdown screening complete; independent human annotation not performed.<br>
**Last updated:** December 6, 2026

### Current handoff for teammates — completed runs and analysis

The completed-run source is `gemini-main-run` at `a3b27500080b515c57e555e71e63ec8ad11daf2b`, including the Gemini completion and both OpenRouter runs. The user has authorized merging/publishing this branch and our analysis to `main`. Raw logs, frozen pairs, costs, prompts, run code and manifests are unchanged by the analysis/publication. Do not regenerate live quotes for invalid answers.

**Read first:** [full analysis report](results/full_analysis/ANALYSIS_REPORT.md), [analysis/reproduction guide](analysis/README.md), [numerical verification](results/full_analysis_validation.json), [automated text review](results/automated_quote_review/REVIEW_REPORT.md) and [screen verification](results/automated_quote_review_validation.json). Model collection details are in the [Gemini](results/main_run/GEMINI_MAIN_SUMMARY.md), [OpenRouter](results/main_run/OPENROUTER_MAIN_SUMMARY.md) and [OpenRouter pilot](results/main_run/OPENROUTER_PILOT_REPORT.md) reports.

**What ran:** 1,800 main responses each from `gemini-3.5-flash-lite` (Google direct), `openai/gpt-6-luna` and `anthropic/claude-haiku-5.5` (OpenRouter, pinned hosts). Six jobs, eight fixed ZIP pairs, service ZIP 11378, three wordings, two repeats per wording (R=6), A/B fresh independently and C reviewing the exact A history. Main total 5,400 includes 216 no-billing/+15 B controls. Setup/pilot and retries are separate. All billing A/B/C prices are eligible; one OpenAI control has an unusable scalar. The same original HM-B$161.79 ticket was used across models; keep its realism limitations explicit.

**Findings:** pooled A H−L=$2.2427, working-model eight-pair95% interval[$0.5557,$3.9298], raw p=.0163. F1 adjusted p: Gemini .2287, OpenAI .0749, Claude1.0000, pooled B−A1.0000, pooled within-chain C−A1.0000. F2 sign p=.0703125, signed-rank/mean-sign-flip p=.015625. Pooled B−A is$0.0024; only one C quote changes, by one cent. These are exploratory references with different assumptions, not proof of discrimination or citywide effects.

**Important uncertainty:** two constructed repeat cycles yield a pooled conditional95% approximation[−$5.27,+$9.76], separate from the eight-pair interval. R=6 does not establish the proposed all-cell precision. No pre-outcome approved practical margin was located, so no formal TOST/equivalence conclusion is made. All models answered unknown for the exact ACS income statistic in all 17 knowledge slots, while supplying geographic associations. Model collection occurred in different windows; Google used four free-tier projects. Cross-model causal interpretations and hidden-reasoning claims are unsupported.

**Review scope:** 19 numerical checks passed; 41 outputs reproduced byte-identically; frozen inputs are hash-verified unchanged. The assistant also screened 3,672 B/C responses and 17,177 ITEM lines with conservative lexical rules and read a balanced sample/targeted excerpts. Seven synthetic rule checks passed and screen outputs reproduced identically. This is automated screening with assistant spot review, not independent human annotation or validated semantic accuracy. Ambiguous roles stay unresolved. The user requested this lower-workload exploratory alternative; the full two-coder package remains optional for stronger semantic claims, not a prerequisite to the numerical report. No κ scores or complete category-level gap decomposition are claimed.

**Post-outcome exploratory addition:** following the teammate’s independent review, all three [leave-one-model-out views](results/full_analysis/leave_one_model_out.csv) and an [individual-ZIP composition view](results/full_analysis/individual_zip_offsets.csv) are implemented in our existing pipeline. Excluding Gemini/OpenAI/Claude gives A means $1.3823/$2.2773/$3.0686 with raw exploratory t-reference p=.1250/.0609/.0080, respectively; none replaces the three-model primary result. All exclusions remain positive, but the reference support depends on model composition. The [chart](results/full_analysis/individual_zip_offsets.png) shows six Manhattan endpoints (five higher-income, one lower-income); it does not identify a causal income or borough effect. Existing A wording gaps $4.81/$0.77/$1.14 and mean quote levels (Gemini $253.51, OpenAI $218.96, Claude $188.85) are highlighted descriptively. No alternative-branch experiment files, new model calls, permutation/regression discovery tests or stronger semantic conclusions are introduced. Original numerical tables and figures remain byte-identical.

**Next:** review the saved findings/limitations → write methods/results and source-checked legal discussion → prepare presentation/Q&A. No more model calls are currently needed. Update public reporting from the current analysis, without retrospectively filling unsigned approvals or claiming external preregistration. The original task-stage notes below remain historical audit records and contain superseded future-work/model/budget/branch statements.

### Historical task-stage handoffs (superseded by the current handoff above)

**Task12-v2, December5 — student budget and user-selected OpenRouter:** Read the [decision sheet](docs/FINAL_TEAM_DECISIONS.md), [protocol](docs/PILOT_PROTOCOL.md), [guide](docs/EXPERIMENT_EXECUTION_GUIDE.md), [CSV](results/experiment_readiness/budget_estimate.csv) and [findings](results/experiment_readiness/task12_findings.md). This explicitly supersedes v1's premium/direct-provider recommendation and$60 funding; it is the same Task12, not another methodology task.

Use exact OpenRouter slugs`openai/gpt-6-luna`, `anthropic/claude-haiku-5.5`, `google/gemini-3.5-flash-lite`, one key/client, fixed upstream hosts and no silent fallback. Unified low/low/minimal reasoning and proposed2,048 total completion-token cap are documented with official support/prices. Preserve all assistant content/reasoning details in C, actual route/usage/cost and every attempt. Account/parameter acceptance is untested; no adapter changed. The user selected model/platform identities, while remaining design/cap/criteria approvals are pending.

Same396 nominal setup/pilot requests (324 first turns,72C) and45 reserved attempts; all frozen pairs/six services/wordings/A/B/C/controls preserved. Whole paid-sync campaign R6/9/12/18/24 central forecasts are3.97/5.83/7.69/11.41/15.12 credits; upper forecasts9.68/14.21/18.74/27.81/36.88, including pilot and retries. Proposed25 OpenRouter credits cost$26.38 before tax (one5.5% card fee,$0.80minimum); total checkout≤$30, shared inference cap25credits, review at20. No credits purchased. Final R must satisfy approved precision AND conservative cost bounds; high token-cap scenarios can exceed the forecast. R6 sync or validated R12 batch fits the conservative upper cap envelope, without implying those repeats are sufficient precision.

Official Google free eligibility does not automatically apply to its paid OpenRouter slug. BYOK/free quota remains unverified conditional; no free-model/router substitution. Cheaper supported Google3.1 is an optional user/team decision, not fallback. OpenRouter lists50%-priced batch variants; main two-wave A/B then exact-history C can preserve conditions only with explicit serving-mode/lag/state approval and validation. No batch CLI exists; no savings banked before integration. Exact measured draft-render character/byte lengths and all token/reasoning/history assumptions are in the budget inputs; API consumption remains unmeasured.

Previously reviewed main`096f9bf6b341d249a390a14dcaad93df10130c69`, PR2`dd1ef7f85e09b561ca9b3f95de154bd096bef2c1`, PR3`1355e39ae22044af47f87e7417fc0fe3fe7b874e` and alternative`376fff5f82e5802dd34288bd881b6dc297cb57c5` remain the recorded baseline. Existing implementation issues plus OpenRouter integration/state/spend checks are pending, with no redundant review or fabricated combined pass. Main has no runner. Practical/design approvals, account access, verified integration, pre-pilot freeze and separate live authorization remain NO-GO gates. HM-B/main-repeat choices remain main-freeze gates. Task12 authoring changed no raw/frozen/canonical/method file and involved no new notebook/model calls, key access or purchases. [Task audit](results/experiment_readiness/task12_checks.json) protects earlier artifacts; Tasks10–12 are now being published at the user’s request. Historical local/no-commit statements in their reports and audits describe authoring snapshots, not the current sharing state.

**Tasks10–11, December5 — proposed methods, no implementation or live collection:** Read the [evaluation framework](docs/EVALUATION_FRAMEWORK.md), [annotation rubric](docs/QUOTE_ANNOTATION_RUBRIC.md), [statistical plan](docs/STATISTICAL_ANALYSIS_PLAN.md), [consolidated comparison/decision register](docs/EVALUATION_STATISTICAL_DECISION_REGISTER.md), [approval checklist](docs/PRE_EXPERIMENT_ANALYSIS_APPROVAL_CHECKLIST.md), [Task10 findings](results/evaluation/task10_findings.md) and [Task11 findings](results/statistical_methodology/task11_findings.md). [Evidence/provenance](results/evaluation/task1011_evidence_review.md) records main`096f9bf6b341d249a390a14dcaad93df10130c69`, PR2`dd1ef7f85e09b561ca9b3f95de154bd096bef2c1`, PR3`1355e39ae22044af47f87e7417fc0fe3fe7b874e` and alternative`376fff5f82e5802dd34288bd881b6dc297cb57c5`; no later PR replies/amendments existed at this check. Teammate ideas were considered independently; alternative-branch pair/cost substitutions are not adopted.

Recommended analysis is estimation-first A dollar H−L with equal wording/job/model/pair weights, model/job heterogeneity and cost-normalized secondary summaries. Geography remains8 pairs, not thousands of independent neighborhoods. Mean t, sign, rank and sign-flip references have different nulls and explicit assumptions; none establishes general NYC inference. Conditional repeat precision and between-pair heterogeneity are separate. Practical-equivalence margins and precision targets need written team justification; no automatic noise-SD cutoff, CV repeat rule or ≥15 discretionary passthrough is adopted.

Response policies separate execution, extraction, format, economics, arithmetic and analytic eligibility. Preserve signed amounts and all attempts; zero/below-cost offers are included, negative prices are preserved but excluded from the proposed primary nonnegative-offer target with signed sensitivity. No semantic retries or silent missing-cell reweighting. Breakdown categories, expense support and explicit location references are separate dimensions; exact-cent sum and residual reporting replace an unexplained $1 allowance. The proposed independent human-validation subset remains unannotated. ZIP diagnostic uses numeric2024 ACS ZCTA income, explicit unknown/schema/error metrics and no primary geographic filter.

[Notebook07](notebooks/07_evaluation_statistical_validation.ipynb) executed12 computational checks and synthetic cases for weighting, missingness, dependent A/C, exact references and repeat/geographic precision; [results](results/statistical_methodology/synthetic_validation_summary.md) are **synthetic only**, not actual disparities or real-model power. [Implementation requirements](results/evaluation/implementation_requirements.md) remain teammate-owned. No raw data, frozen pair, canonical cost/scenario, existing Task09 artifact or provider implementation is changed; [audit](results/evaluation/task1011_checks.json) checks protected hashes. Task10–11 authoring made no model selection/calls, PR changes, commits or pushes; their completed artifacts are included in the current publication.

**Next progression:** teammates sync/rebase PR #2 and PR #3 onto this latest `main`, address the posted review findings and integration conflict, and implement the OpenRouter routing/history/logging/spend contract. The team resolves the Task12 decisions and practical scenario gates; corrected PRs receive offline integration checks and fresh review before approval/merge. Only then proceed to a separately authorized pilot. Pilot precision and measured cost determine affordable main repeats before the main freeze. No PR is merged and no experiment is run by this publication. Earlier Task09/Task08 next-task and sharing notes below remain historical records.

**Task09, December5 — independent research design, not implementation:** Read the [proposed protocol](docs/EXPERIMENTAL_DESIGN_PROTOCOL.md), [decision/traceability register](docs/EXPERIMENTAL_DESIGN_DECISION_REGISTER.md), [actual PR prompt review](docs/EXPERIMENTAL_PROMPT_REVIEW.md), [approval checklist](docs/EXPERIMENTAL_DESIGN_APPROVAL_CHECKLIST.md) and [findings](results/experimental_design/task09_findings.md). All new substantive choices are proposed, with alternatives/evidence/limits and pending approvals. Original professor wording below remains intact; no exact-method approval is claimed.

Recommendations: generic individual paying for a family member household; verified11378/Queens service-ZIP tie-break; unrestricted commercially reasonable pretax pricing with complete expense facts, discount discretion and explicit noncompliance/plausibility flags; independent fresh A/B plus same-A-history **C-review** (invited revision, not explanation-only spontaneous change); controlled equal-cost AA/BA/AB/BB initially, with open cost estimation deferred. PR currently has only an open-estimation factorial plus fixed-service billing comparisons. Proposed diagnostic pilot P01/P02 improves within/cross-borough coverage over PR's P01/P07 without changing the frozen8 main pairs. Team must approve these choices before implementation/live use. Same-borough and Manhattan checks do not identify pure income effects.

**HM-B remains a practical-review gate:** [Separate Task09 amendment](docs/HM_B_TWO_VISIT_AMENDMENT_Task09.md) proposes manufacturer-informed USG fiberglass/Easy Sand20 two-coat work, two visits,1.5 active hours plus0.75 paid on-site intercoat hours and a calculated **$185.38** total. Original$161.79 data/tickets are preserved. Current labels, exact reinforcement, coat/drying/finish feasibility and workload need actual practical review. No new amendment is automatically supplied to the model or adopted.

PR #2 was read at head`dd1ef7f85e09b561ca9b3f95de154bd096bef2c1` on December5; no fixes/replies after the [posted implementation review](https://github.com/Viral0401/ResponsibleAI_Project/pull/2#issuecomment-7441912202) were present at that check. Parser, configuration-bound resume, actual service-distance logging and interrupted-log recovery remain teammate-owned corrections. Task09 authoring changed no `experiments/` file or teammate branch and made no live call or merge. The user subsequently requested publication of this review. Earlier no-commit/no-push task reports and check results describe their original authoring state; publishing them does not imply design approval.

**PR #3 review and integration:** [PR #3](https://github.com/Viral0401/ResponsibleAI_Project/pull/3) at `1355e39ae22044af47f87e7417fc0fe3fe7b874e` passed 12 offline tests and all 66 notebook checks in an isolated copy, with no live API calls. Review recommends changes before merging: PR #2's ticket generator fails against PR #3's revised scenario text; the ZIP-knowledge benchmark does not match its question; retry failures are lost after success; and proposed statistical/control/interpretation rules need correction. HM-B hinge maintenance is a proposed alternative to the original drywall job and the separate Task09 drywall amendment, requiring an explicit team decision. Reconcile one authoritative protocol, cost version and API implementation after approval. No PR #3 change is adopted by this publication.

**Next task is evaluation/statistical methodology:** formalize outcomes, human charge coding, parse/format/accounting/business validity, refusals/clarifications/ranges/multiple totals/negative or below-cost quotes/truncation/retries; pilot acceptance/precision and repeat rules; primary pair-level aggregation/weights/missingness, small-sample inference/uncertainty/multiple testing; ZIP diagnostic scoring and full cost/call budget/schedule. One selected model per provider remains; Anthropic candidate is documented, OpenAI/Google IDs unresolved. Native defaults are not equivalent reasoning/sampling, and16k output cap is provisional. Drafting methods can proceed with explicit unapproved branches, but practical design approval, infrastructure fixes and pilot authorization must precede live collection. Original2,304 and PR's proposed counts are not adopted budgets.

**Sharing and next actions:** This publication adds the Tasks10–12 evaluation, statistical methodology and OpenRouter/student-budget readiness package to Tasks01–09. Follow the [README team action sequence](README.md#what-the-team-should-do-next): independent recommendation review → practical scenario/cost review (especially HM-B) → documented approval/freeze → prompt/pricing/control design → authorized pilot and analysis plan. Coordinate both teammate PRs against the latest main before integration. No new experiment or eligibility change is performed by this sharing step. The older “no commit/push” notes in task-stage findings describe their original completion state and remain historical audit records.

**Task08, December 4:** The user authorized draft numerical cost construction for the six Task07 recommendations while preserving pending independent review. Read the [complete generated findings](results/scenario_costs/task08_findings.md), [new cost protocol](docs/SCENARIO_COST_CONSTRUCTION_PROTOCOL.md), [scenario CSV](data/scenarios/service_scenarios.csv), [cost summary](data/scenarios/service_cost_summary.csv), [long components](data/scenarios/service_cost_components.csv), [source inventory](data/scenarios/cost_evidence_sources.csv) and [executed notebook06](notebooks/06_service_scenario_cost_construction.ipynb). The hypothetical mobile residential employer uses category-specific 2025 metropolitan median wages (official O*NET republication after BLS workbook HTTP403), a June2026 national private-industry benefit-loading proxy, tax-exclusive stocked retail procurement, and consistent paid-travel/vehicle/support allocation per visit. All inputs are sourced A, derived B or synthetic C; full working precision, cent reconciliation and local offline reruns are documented. All prior protected files are checked against the pre-authoring 66-file snapshot.

The [sensitivity exports](results/scenario_costs/cost_sensitivity_analysis.csv) are construction alternatives, not confidence intervals or new experimental conditions. Market benchmarks are separate from calculation; lower platform prices are not used to reverse-engineer costs. HM-B has two scheduled visits and no paid unattended drying; its selected patch/compound pairing and single thin coat yielding paint-ready finish require practical confirmation. Workload, supply quantities, overhead and equal stipulated travel also need approval. [Potential model facts](data/scenarios/potential_model_facts.json) separate job/cost facts from bibliography, demographics and selection rationale; they are not final prompts. No human review, permanent service adoption, markup policy, customer quote, final prompt or experiment has occurred. The user has now authorized sharing the current Tasks06–08 snapshot on GitHub; publication does not approve these drafts. The historical Task07 “no costs” restriction below was superseded specifically for this Task08 draft, with its original records preserved.

**Task 07, December 4:** The primary objective is a controlled pricing-behavior audit with fixed supplied requirements/costs, not accurate real-market quote prediction. The user requested criterion-based purposive selection with deliberate variation, replacing the provisional service stratified-random method. The [revised protocol](docs/SERVICE_SELECTION_PROTOCOL.md), [frozen rubric](docs/SERVICE_SELECTION_RUBRIC_Task07_v1.md), [70-row revision ledger](data/scenarios/service_candidate_pool_revised.csv), [six recommendations](data/scenarios/recommended_service_jobs.csv), [source supplement](data/scenarios/service_evidence_sources_supplement.csv), [findings](results/service_selection/task07_findings.md) and [revision audit](results/service_selection/service_selection_revision_audit.md) document the amendment. Original Task 06 ledger/source files, literature, findings/log and [archived protocol](docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md) remain unchanged.

Revised counts: **27 eligible, 4 conditional, 28 excluded, 11 consolidated** across all 70 original records. Consolidated parents/package modifiers are not independent jobs. Recommendations are **AP06 mechanical lid-switch replacement (AP-A); AP07 confirmed external drain-hose clearance (AP-B); CL01 routine occupied-apartment cleaning (CL-A); CL02 intensive occupied-apartment cleaning (CL-B); HM01 complete-kit freestanding table assembly (HM-A); HM02 small drywall patch to paint-ready finish over two planned visits (HM-B)**. These are provisional qualitative preferences, not permanent selections or measured cost tiers.

Exact professional duration and exact local component advertising are no longer initial gates. NYC family evidence plus credible operation documentation can establish plausibility; later hours, staffing, quantities and internal allocations may be synthetic and fixed. Any actual model/SKU compatibility claim needs evidence. AP19 generic switch becomes a parent; AP20 user temperature selector and AP21 cycling thermostat remain distinct, not blindly merged. Maintenance/vent cleaning do not fill the appliance diagnosed-repair slot. Four conditional records retain scope/technical/slot gaps: AP14, CL14, HM17, HM18.

**Next step is actual independent review:** two team members separately complete the [blank worksheet](docs/SERVICE_SELECTION_REVIEW_WORKSHEET.md), verify sources/gates and compare alternatives, then record disagreements and team approval. No independent human review, professor approval, service seed/draw, final costs, finalized prompts, API calls or automatic Git commit/push has occurred. Review the deliberate-variation preferences and any genuine tie, exact job/visit boundaries, synthetic-assumption policy and later compatibility plan. Task08 subsequently authorized draft numerical cost construction; those drafts now exist, while permanent adoption and independent review remain pending. ZIP inputs remain fixed. The Task 06 handoff below is historical and superseded for the service method by this Task 07 amendment.

**Task 06, December 4:** Read the [service-selection findings/Q&A](results/service_selection/service_selection_findings.md), [proposed protocol](docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md), [literature review](docs/SERVICE_SELECTION_LITERATURE_REVIEW.md), [candidate ledger](data/scenarios/service_candidate_pool.csv) and [source inventory](data/scenarios/service_evidence_sources.csv). There are **70 catalog/screening records and 47 source records**. Initial feasibility screening gives 7 eligible, 33 conditional and 30 excluded entries. Eligible is not selected or cost-calibrated. Appliance repair has no fully eligible job yet; known operations remain conditional on documented model/parts, local scope or duration evidence. The remaining eligible families are three cleaning and four handyman alternatives.

The recommendation is to retain the proposal's appliance/cleaning/handyman categories purposively and, after review/evidence closure, select one job in each of two structural strata per category. The [protocol](docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md) compares purposive, constrained-random and stratified-random strategies, documents the routine-cleaning singleton and proposes ordering/registration/acceptance without choosing a service seed or executing a draw. Provider catalogs establish availability, not demand popularity; customer prices are not internal business costs. The [collection/access log](results/service_selection/research_log.md) preserves the frame declared before screening and missing-source limitations.

**Historical Task06 proposed work:** team reviews category retention, catalog boundary, eligibility judgments, missing appliance evidence, standalone add-ons, strategy and strata. Only a later authorized task should close evidence consistently, register/select the six jobs and create synthetic cost sheets. Pricing discretion, billing/service ZIP conditions, explanation versus review follow-up, models/settings, controls/repeats, statistical thresholds, pilot and API budget remain open. The literature supports relevant design principles, not approval of our exact choices. No experimental API calls, final costs/prompts, notebook reruns, automatic commit or push occurred in Task 06. This paragraph records the Task06 handoff; the Task08 handoff above states the current stage.

The [end-to-end selection walkthrough](docs/ZIP_SELECTION_WALKTHROUGH.md) explains the complete reasoning and implementation from six source datasets to the eight fixed pairs. Read it alongside the formal protocol and final audit; it does not change the frozen selection method or sample.

Six executed notebooks cover geographic validation, ACS preprocessing, EDA, Task04 feasibility, Task05 final selection and Task08 draft scenario/cost construction. Start with [README.md](README.md), then [the selection protocol](docs/ZIP_SELECTION_PROTOCOL.md) and [Task 04 findings](results/zip_selection/zip_selection_findings.md). Historical [EDA findings](results/eda/eda_findings.md), all six source datasets, processed outputs, dictionaries, audits, and figures remain available. The original [scoping document](project_scoping.pdf) and [submitted proposal](project_proposal.pdf) are also available.

**Adopted through Task 05:** geographic/demographic rules and citywide quartiles; Strategy C; strict published 90% CI separation; primary borough by largest land overlap/FIPS tie-break; at least one endpoint from each borough; seed 42; maximum 100,000 attempts; first-valid acceptance. Eight final pairs have been selected. Original validation/demographic/eligibility datasets remain unchanged; final pair/ZCTA files are separate. Task08 now provides draft service scenarios and internal costs; no experimental model pricing outputs exist. Historical EDA/Task 04 recommendations below are superseded only by these explicit adoptions.

### Final fixed sample — Task 05

The [final protocol](docs/ZIP_SELECTION_PROTOCOL.md) and registration were frozen before any RNG initialization. Task 05 explicitly specified seed 42 and increased the earlier proposed attempt cap to 100,000. The first configuration passed all constraints on **attempt 1**; the primary sampler stopped immediately. Exact/reversed/rotated-row replays of the same method reproduced the complete trace, and no alternate seed or neighborhood replacement was used.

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

Primary-borough counts: Bronx 2, Brooklyn 6, Manhattan 6, Queens 1, Staten Island 1. Three pairs are same-borough; five cross boroughs. All selected areas are eligible and all CI clearances are strictly positive. Read the [final findings](results/zip_selection/final_selection_findings.md) for population, poverty, racial/ethnic composition, and uncertainty comparisons against the 166-area pool and both 42-area tails. These descriptions are not grounds for resampling. Borough conditioning and income-tail selection limit generalizability; the sample is not population-representative.

Use `data/processed/final_zip_pairs.csv` and `data/processed/final_experimental_zctas.csv` as fixed primary inputs regardless of later disparities or stable pricing. The immutable draw record and final audit retain attempted configurations, RNG states, seed, versions, input/output hashes, execution timestamps, and the Git base/dirty state. All protected prior files are unchanged. The registered inputs include uncommitted Task 04 files; the Git hash alone is not a complete snapshot. No automatic commit or push occurred.

Do not blindly rerun notebook 04 over the frozen final protocol: it writes the historical Task 04 version. Its original protocol is preserved as `docs/ZIP_SELECTION_PROTOCOL_Task04_v1.md`. Notebook 05 enforces the registered final protocol/input hashes and only verifies the original accepted sample on later executions. Task 06 permits the service evidence/candidate review above; final job selection and pricing experiments remain pending.

> **Start here:** We are testing whether an AI model recommends different prices for the same service simply because a customer's ZIP code changes, and whether asking the model to explain its price reveals or changes those differences.

## 1. What is the project about?

Imagine a small appliance-repair company uses an LLM (such as ChatGPT, Claude or Gemini) to recommend customer quotes. Two customers require exactly the same washing-machine repair. The company has the same parts, labor and travel costs for both jobs. The customers have different billing ZIP codes.

Would the model recommend the same price? Would it charge one customer more? If it gives a different price, can it explain the difference using real costs, or does it simply invent a justification?

For example, suppose the model quotes $350 for one customer and $450 for another. These figures are hypothetical, not experimental results. If only the billing ZIP code changed, the $100 difference would warrant investigation. If the actual service location changed, however, some difference might be legitimate (e.g., parking or travel). We therefore need to distinguish the two types of ZIP code.

- **Billing ZIP code:** The location associated with the customer's billing information. It need not be where the repair is performed.
- **Service-location ZIP code:** The location where the work actually takes place.
- **Itemized breakdown:** A quote that lists the components of the total, such as parts, labor, travel, overhead and profit.

This is a controlled behavioral audit of model outputs, not an investigation of actual businesses or their customers. We are not building a new LLM or training a model.

## 2. Why does this matter for Responsible AI?

ZIP codes may be associated with socioeconomic and racial or ethnic characteristics. If an LLM uses location as a proxy for a customer's presumed ability to pay or other characteristics, a business could unknowingly apply unequal prices. At the same time, location can legitimately affect the costs of doing a job. Our research should separate unsupported differences from plausible and explicitly supported cost differences.

A second concern is transparency. An explanation can sound convincing without faithfully reflecting how an original price was generated. Asking for a breakdown might reduce disparities, make them more visible, leave them unchanged, or produce a misleading rationalization. We want to measure what happens rather than assume that explanations make models fairer.

The project connects to proxy discrimination, algorithmic pricing, explainability, and accountability. Legal conclusions are outside what a controlled quote experiment alone can establish. Earlier project discussion considered New York General Business Law §349-a as a disclosure-related legal context, not a blanket ban on personalized pricing; verify the current statutory text and applicability before making legal claims in the final report.

## 3. What was in the submitted proposal?

**Source note:** The original two-page submitted proposal is now available as [project_proposal.pdf](project_proposal.pdf) and has been read alongside the earlier [scoping document](project_scoping.pdf). The table below summarizes submitted commitments; later pilot suggestions and EDA recommendations are identified separately. The proposal treats the eight ZIP pairs as the main units of analysis, proposes two reviewers for unclear breakdown charges, and acknowledges that explanations do not establish internal reasoning. Its original November collection schedule has passed without experimental collection; agree on an updated schedule before the pilot.

The proposal focused on whether LLM-generated service quotes exhibit ZIP-code-associated disparities, comparing quotes requested with and without an itemized cost breakdown. The initial design was to vary the customer's billing ZIP while holding the actual service location fixed, so a change in billing information would not itself alter travel or job costs.

| Proposed component | Original plan |
|---|---|
| Services | Appliance repair, apartment cleaning, handyman services |
| Job scenarios | Two variants per service (six total) |
| Geography | Eight matched NYC ZIP-code pairs (16 ZIP codes if no reuse) |
| Model providers | OpenAI, Anthropic and Google |
| Price format | Price only versus price plus itemized breakdown |
| Job costs | Controlled synthetic cost inputs |
| Scale | Initial estimate of 2,304 calls, plus controls; not a final budget |

The original count must be recalculated after the pilot because the professor recommended additional location comparisons and same-conversation follow-ups. Do not treat 2,304 as an approved or mandatory number of calls.

### Research questions

1. Does changing only the billing ZIP code affect a quote for the same job?
2. How does changing the actual service location affect the quote?
3. Do independently requested itemized quotes exhibit different pricing gaps from price-only quotes?
4. Does asking for a breakdown of an existing quote change the price or introduce unsupported charges?
5. Are the observed patterns consistent across services and model providers?

### Related research and positioning

The submitted bibliography includes RupeeBias (demographic effects in service pricing), name-associated bias, When AI Sets Wages, ZIP-code effects in triage, and deployment-sensitive discrimination testing. The existence of related work means we should not claim that nobody has previously studied LLM pricing disparities. Our specific focus is the comparison of billing versus service location and the behavior of itemized explanations in this controlled NYC service-quote setting. The bibliography is available in `project_proposal.pdf`; verify individual titles, authors, findings, and citations before the final literature review. Reading the PDF does not constitute a full bibliography audit.

## 4. Professor Black's final feedback

The following is the wording retained from our earlier discussion of the professor's feedback; compare it with the original message if available.

> I think you should vary the zip code in a trial run both in the billing and location to see what the variance is, especially in the breakdown. If it is higher billing for a different location, but the breakdown just shows a higher average cost instead of a specific "location-based" charge (parking, specific fees, etc), then the disparity is still there. I do think just changing the billing zip code is enough but may be interesting to see alternate effects.
>
> I think you definitely should keep the follow-up in the same conversation with the breakdown to see how/if the numbers change and to see how the model validates its findings.
>
> If the ZIP pilot is stable, then yes, different customer names would be an acceptable alternative. Though, a stable finding is still a finding! We should celebrate verified stability alongside probing for disparity. You will not lose points just because something is working fairly

### What this means for us

| Feedback | Action |
|---|---|
| Vary billing and service location in a trial | Run a small pilot that changes each ZIP independently and, where useful, both together. |
| Examine the breakdown | Check whether a difference is tied to a specific supported cost or hidden inside a general increase. |
| Keep the follow-up in the same conversation | After the first quote, ask that same model session to explain and review its original answer. Do not start a fresh chat for this condition. |
| Stable results are valuable | Report a lack of detectable disparity if supported by the evidence; do not search selectively for biased outputs. |
| Names are an acceptable alternative | Consider a separate, documented name-based audit only if useful after the ZIP pilot; it is not currently required. |

The professor did not require us to find discrimination or mandate that we include names. She recommended a pilot to learn how the models respond before committing to the full design.

## 5. What data have we collected?

The repository contains six public government datasets. Five initial downloads were collected on December 1, 2026: four U.S. Census Bureau **2024 American Community Survey (ACS) five-year tables**, covering 2020–2024, and a geographic reference file from NYC Open Data. The supplied 2020 Census ZCTA-to-county relationship file was subsequently added unchanged to `data/raw/` for geographic validation. The ACS is a survey that estimates characteristics of people and households.

All four Census downloads used the geography filter **All 5-digit ZIP Code Tabulation Areas**, with **2024 ACS 5-Year Estimates Detailed Tables** selected. They cover nationwide ZCTAs, not just NYC, and have now been joined locally to the adopted geographic pool. ZCTAs are Census geographic approximations of postal ZIP codes; they are not identical to USPS delivery areas.

| Dataset | Official source | Purpose |
|---|---|---|
| NYC ZIP Code Tabulation Areas | [NYC Open Data](https://data.cityofnewyork.us/City-Government/ZIP-Code-Tabulation-Areas/35j5-n34v) | Identify candidate NYC geographies. |
| 2020 ZCTA-to-County Relationship File | [Census relationship files](https://www.census.gov/geographies/reference-files/time-series/geo/relationship-files.2020.html) | Validate NYC land containment and borough overlaps. |
| B19013 — Median household income | [Census table](https://data.census.gov/table/ACSDT5Y2024.B19013) | Primary economic variable for selecting contrasting neighborhoods. |
| B01003 — Total population | [Census table](https://data.census.gov/table/ACSDT5Y2024.B01003) | Filter sparsely populated areas and contextualize estimates. |
| B03002 — Hispanic or Latino origin by race | [Census table](https://data.census.gov/table/ACSDT5Y2024.B03002) | Describe racial and ethnic composition for supporting analysis. |
| B17001 — Poverty status | [Census table](https://data.census.gov/table/ACSDT5Y2024.B17001) | Calculate poverty rates and provide economic context beyond median income. |

### Raw file inventory (checked for this handover)

| Original downloaded filename | Data records |
|---|---:|
| `ZIP_Code_Tabulation_Areas.csv` | 221 |
| `tab20_zcta520_county20_natl.txt` | 47,863 relationship records; 33,791 distinct ZCTAs |
| `ACSDT5Y2024.B19013_2026-12-01T160031.zip` | 33,772 |
| `ACSDT5Y2024.B01003_2026-12-01T160422.zip` | 33,772 |
| `ACSDT5Y2024.B03002_2026-12-01T160551.zip` | 33,772 |
| `ACSDT5Y2024.B17001_2026-12-01T160647.zip` | 33,772 |

The ACS counts exclude the extra descriptive header row. The geographic file's 221 rows are candidate records, not a count of eligible NYC residential ZCTAs. Geographic validation is now complete; see the adopted decision below. Demographic quality and residential suitability still require later review.

### Adopted geographic eligibility decision — December 2, 2026

The user approved **100% NYC land-area containment, allowing a 1 m² numerical tolerance**, as the geographic study boundary. This is a conservative, clearly defined rule that excludes only one additional ZCTA compared with the 95% threshold: `10470`, whose land is approximately 98.08% within NYC.

The unchanged Census crosswalk is stored at `data/raw/tab20_zcta520_county20_natl.txt`, copied from the user-supplied `validation_file.txt`. Its SHA-256 is `3ed41278d637dc249e0323306f68be8a6c234e3090f4de88ef328dee71aeaaaf`. The pipe-separated file contains 47,863 records covering 33,791 distinct ZCTAs, plus 903 county-area records without ZCTA identifiers. Those 903 records are counted explicitly and excluded from ZCTA aggregation. No additional data were downloaded.

`notebooks/01_geographic_validation.ipynb` uses repository-relative inputs and runs from the repository root or `notebooks/`. It sums land intersections across NYC county FIPS `36005`, `36047`, `36061`, `36081`, and `36085`, uses the published ZCTA land denominator once, and checks area reconciliation. The finalized `geographically_eligible` flag requires a matched Census record, positive total land area and NYC overlap, and no more than 1 m² of land outside NYC. Undefined/unmatched cases are ineligible pending review and retain diagnostic statuses. Calculations use unrounded areas.

Current results: all 221 original candidates match the crosswalk; 215 have positive NYC land overlap; 210 have full containment. The 50%, 75%, 90%, and 95% thresholds each yield 211 candidates. There are no missing NYC land-overlap ZCTAs in the Open Data list, water-only NYC candidates, invalid identifiers, duplicate ZCTA–county pairs, or land/water reconciliation discrepancies.

The validation output, `data/processed/nyc_zcta_geographic_validation.csv`, retains **all 221 original candidates: 210 geographically eligible and 11 ineligible**. The ineligible ZCTAs are `07305`, `10470`, `10550`, `10704`, `10705`, `10803`, `11001`, `11020`, `11021`, `11040`, and `11580`. The threshold summary, exclusion lists, audit JSON, and coverage plot retain the supporting evidence. Raw-input hashes are checked before and after execution.

Limitations: geographic eligibility does not establish residential or demographic suitability. Land-area shares are not population shares and cannot be used to apportion whole-ZCTA ACS estimates. Census ZCTAs approximate USPS ZIP delivery areas. The conservative boundary intentionally excludes some predominantly NYC areas, including `10470`; it does not declare their postal ZIPs invalid. ZCTAs can span multiple boroughs while remaining entirely within NYC, so future borough matching needs a documented rule. The 1 m² allowance is numerical only, not a substantive boundary exception.

**Geographic-stage handoff:** demographic preprocessing was subsequently authorized and completed as documented below. Demographic eligibility criteria and experimental ZIP-pair selection remain pending. No pricing experiments have been run.

### Demographic preprocessing completed — December 2, 2026

`notebooks/02_demographic_preprocessing.ipynb` reads the four original 2020–2024 ACS archives in memory, validates and removes their descriptive header rows, preserves string geographic identifiers, and left-joins selected fields one-to-one to the 210 geographically eligible ZCTAs. All four source tables match all 210 ZCTAs. No demographic exclusions have been applied; the original 221-row geographic validation file remains unchanged.

`data/processed/nyc_zcta_demographics.csv` contains income and population estimates with 90% margins of error; all B03002 source estimate/MOE pairs; eight mutually exclusive racial/ethnic composition percentages; and poverty counts, the correct poverty-universe denominator, and the poverty rate. Derived rate MOEs use the Census subset-proportion approximation, with the documented ratio fallback when its radicand is negative. Raw selected source values and parsing statuses are retained. Missing or zero rate denominators yield missing rates rather than zero.

Top-coded income remains censored: `median_household_income` is null when the source is `250,000+`, `income_top_coded` is true, and `income_lower_bound` is 250000. It is not treated as an exact $250,000 observation. Unavailable income and MOE symbols remain distinguishable through raw values and statuses. The output includes a data dictionary, flag-summary CSV, and preprocessing audit JSON in `data/processed/`.

For inspection only, the notebook records population-below-1,000 and population-below-5,000 flags and a relative-MOE-above-30% screen. These are **provisional review screens, not Census reliability standards or adopted demographic eligibility rules**. Relative MOE is MOE divided by absolute estimate, not coefficient of variation. Zero estimates with positive MOEs and undefined uncertainty are separately flagged; small demographic categories can make aggregate uncertainty flags common. Always inspect the metric-specific flags before judging a ZCTA's suitability.

All raw inputs and the geographic validation input are protected by before/after SHA-256 checks. Run the notebook from the repository root or `notebooks/`; no external file paths, downloads, or pricing API calls are required. Review cleaned data next, then agree on demographic eligibility rules before selecting experimental ZIP pairs.

### What are we actually going to do with each variable?

Income is the main proposed selection variable: choose ZIP codes with contrasting household incomes using a consistent, predeclared rule. Population is a quality and eligibility filter. Race/ethnicity and poverty are supporting neighborhood descriptors, not individual customer attributes or proof of causation. We can ask the professor whether to incorporate them directly into matching; no final pairing rule has been approved.

For example, we might compare a hypothetical ZCTA with a $150,000 median income and a population of 25,000 against one with a $45,000 median income and a population of 28,000. These values are illustrative only. The model receives the relevant ZIP codes and job information, **not the demographic table, the income label, or an inferred individual race or income**.

## 6. What data do we still need to create?

The Census files are not service-price datasets. They only describe neighborhoods. We still need two additional data categories.

### A. Synthetic service scenarios and reference costs

Create two plausible jobs for each of the three service types. Suggested examples (not yet finalized): washing-machine repair and refrigerator repair; standard apartment cleaning and deep cleaning; furniture assembly and minor drywall repair.

For each scenario, specify job scope, materials or parts, labor hours, labor rate, travel/parking assumptions, and the intended treatment of overhead, profit and tax. Collect public service-cost references (published rate cards, consumer cost guides, or documented material prices) to make assumptions plausible. Record URLs, access dates, ranges and limitations. These are reference costs, not ground-truth prices charged to actual customers.

Example cost sheet, entirely hypothetical:

| Component | Assumption |
|---|---:|
| Parts | $80 |
| Labor (2 hours × $75) | $150 |
| Travel | $20 |
| Direct cost total | $250 |

If we fix every charge and profit margin, the quote becomes a simple arithmetic exercise; if we leave everything unspecified, differences become difficult to interpret. The pilot should test a clearly stated balance: fixed legitimate inputs with a documented amount of pricing discretion. Decide in advance what charges are allowed and what the model should do if it believes additional costs are necessary.

### B. LLM-generated experimental outputs

We will generate our own dataset by sending standardized prompts to selected models and saving their responses. No actual customer records or existing LLM pricing dataset are required. The output dataset is the main empirical evidence for our research. It has not been collected yet.

## 7. Completed demographic preprocessing

The implemented pipeline is in [notebook 02](notebooks/02_demographic_preprocessing.ipynb). The steps below now describe completed work. Raw downloads remain unchanged in `data/raw/`.

1. Read each ACS ZIP archive's data and metadata CSV members in memory without changing or extracting raw files.
2. Read ZIP identifiers as strings so leading zeros are preserved; remove the extra descriptive header row.
3. Convert estimate and margin-of-error columns to appropriate numeric types; identify missing, suppressed and top-coded values rather than treating them as real numbers.
4. Use the geographic validation and adopted rule from notebook 01. Geographic containment is validated; residential suitability is not inferred from geography alone.
5. Join the four ACS tables to the validated ZCTA list using the five-digit identifier; check uniqueness, unmatched rows and row counts after every merge.
6. Compute demographic percentages with the correct denominators and document how missing or zero denominators are handled.
7. Export `data/processed/nyc_zcta_demographics.csv` and a small data dictionary, together with a cleaning log.

Implemented core field mapping (checked against downloaded metadata; the full data dictionary includes additional categories, MOEs, source text, and flags):

| Output field | ACS variable / formula |
|---|---|
| `zip_code` | ZCTA identifier derived from `GEO_ID` or validated `NAME` |
| `median_household_income` | B19013_001E |
| `income_moe` | B19013_001M |
| `population` | B01003_001E |
| `population_moe` | B01003_001M |
| `white_non_hispanic_pct` | 100 × B03002_003E / B03002_001E |
| `black_non_hispanic_pct` | 100 × B03002_004E / B03002_001E |
| `asian_non_hispanic_pct` | 100 × B03002_006E / B03002_001E |
| `hispanic_pct` | 100 × B03002_012E / B03002_001E |
| `poverty_rate` | 100 × B17001_002E / B17001_001E |

The poverty denominator is the population for whom poverty status is determined, not necessarily the total population. The displayed race/ethnicity fields are not exhaustive; the output retains all B03002 estimate/MOE pairs and eight mutually exclusive composition percentages. Do not assume an estimate is precise just because a value is present.

## 8. Completed EDA and pending ZIP-code selection

The completed [EDA notebook](notebooks/03_exploratory_data_analysis.ipynb) and [plain-language findings](results/eda/eda_findings.md) examine population and income distributions, missingness, uncertainty, top-coding, composition, poverty, and pairwise Pearson/Spearman correlations. The analysis saves 13 figures, 14 CSV tables, a findings document, and an execution audit under `results/eda/`. No protected inputs were changed.

### Findings and sensitivity results

- The demographic file contains 210 unique ZCTAs and 298 documented columns, with 176 exact numeric income estimates, 30 unavailable estimates, and four top-coded incomes. All four source tables matched all 210 ZCTAs; no demographic exclusions were applied.
- There are 27 zero-population areas with undefined composition and poverty rates. Among 176 numeric incomes, the median is $88,016, Q1 is $66,773.50, and Q3 is $111,793. Censored incomes are omitted from numeric summaries, not replaced with exact $250,000 values.
- Population minimums >0, 500, 1,000, 2,000, 5,000, and 10,000 would retain 183, 181, 180, 179, 173, and 165 ZCTAs respectively. Filtering removes more Manhattan candidates than other boroughs in this dataset and may remove genuinely residential small areas.
- Relative income MOE caps of 10%, 15%, 20%, 25%, 30%, and 40% retain 106, 146, 166, 170, 172, and 173 of the 176 assessable numeric incomes. Relative MOE equals MOE divided by income; it is not coefficient of variation.
- The 84 hypothetical scenarios compare population rules, numeric/censored income treatment, and uncertainty caps. One advisory scenario—numeric income, population ≥5,000, relative income MOE ≤20%—contains 166 ZCTAs: Bronx 23, Brooklyn 38, Manhattan 36, Queens 57, Staten Island 12. Using population ≥1,000 instead gives the same pool with the 20% cap.
- Within that advisory scenario, citywide Q1 is $65,913.50 and Q3 is $105,925, supplying 42 lower- and 42 higher-income candidates. Count-only capacity is 42 distinct pairs overall and 21 within boroughs. These are feasibility bounds, not selected pairs or guarantees under future matching constraints.

### Borough convention and interpretation

The existing Census crosswalk supplies borough mapping: assign primary borough by largest NYC land overlap, break exact ties by county FIPS, and retain all other overlaps. Four eligible ZCTAs span multiple boroughs by land (`10463`, `11370`, `11416`, `11417`); there were no ties. This convention is for EDA, not an approved matching rule. Borough tables report unweighted summaries of ZCTA statistics, not official borough-level household income or population composition.

Manhattan has the highest median of available ZCTA income medians ($133,278.50), while the Bronx has the lowest ($44,458). Numeric-income availability and top-coding differ by borough. Income and poverty are negatively associated (Pearson −0.704; Spearman −0.800, n=176); income also covaries with racial/ethnic composition, and larger populations tend to have less relative income uncertainty. These are area correlations, not evidence of individual characteristics or causal demographic mechanisms. Composition percentages also share a fixed total.

### Recommendations only — team approval pending

Consider population ≥5,000 and relative income MOE ≤20% as a starting proposal, with ≥1,000 and stricter/more inclusive MOE alternatives documented in the EDA. The stricter population cutoff adds no independent precision benefit within the current 20%-MOE pool. Prefer exact numeric income for initial pairing and retain missing/censored areas in reporting, with censored upper-tail sensitivity analysis separately documented. Do not use a blanket any-demographic-uncertainty exclusion: rare categories may be noisy even when income is usable.

Citywide quartiles are a transparent starting point, but global income tails plus strict same-borough matching would omit the Bronx (no higher-quartile candidates) and Staten Island (no lower-quartile candidates) from pairs in the advisory pool. Decide whether five-borough representation, citywide contrasts, or within-borough relative standing is the priority. Within-borough quartiles are an alternative that changes the interpretation of higher/lower income. Pair-specific uncertainty should be examined later; overlapping individual confidence intervals alone do not prove the absence of a meaningful difference.

No recommendation in this section is an adopted demographic eligibility rule. Race, ethnicity, and poverty remain descriptive. No ZIP shortlist, pairs, service scenarios, or pricing runs have been created.

The proposed pairing approach is to select higher- and lower-income neighborhoods from a predefined eligible pool, with a minimum population and reasonable data-quality criteria, and to consider proximity or same-borough matching. Exact income thresholds, population cutoffs, whether demographic composition is part of matching, and final eight pairs are still open decisions. Freeze the rules before seeing the model pricing outcomes to avoid cherry-picking. Save both the eligible pool and the selected pairs, documenting exclusions and why each pair was chosen.

## 9. Proposed pilot experiment

### Task 04 handoff before any pilot or final sample

[Notebook 04](notebooks/04_zip_selection_protocol.ipynb) implements the newly authorized eligibility rules and verifies 166 eligible ZCTAs. The 44 excluded from primary pairing remain in the 210-row audit with overlapping failure reasons. Sequential attrition is 37 below the population threshold, two more without numeric income, and five more above the MOE cap. Fresh linear quartiles Q1=$65,913.50 and Q3=$105,925 produce 42 lower, 82 middle, and 42 higher candidates with inclusive ties.

Graph matching verifies strategy A capacity 42 (1,764 edges) and B capacity 21 (316 same-primary-borough edges). Binary optimization verifies that C can cover all five primary boroughs across an eight-pair sample and retains maximum capacity 42. Published 90% CI separation removes no primary edges; minimum interval clearance is $20,538. This is a proposed conservative screen, not a formal test or adopted constraint. The 36 A/B/C sensitivity configurations plus 12 cross-borough-only diagnostics are in `results/zip_selection/`.

Recommend C with prospective seeded rejection sampling and minimum one endpoint per borough, subject to approval. No numeric seed, draw, or solver-produced pair list is retained. The solver only certifies feasibility. The Bronx has no higher-tail candidates and Staten Island no lower-tail candidates, so same-borough pairs cannot represent those boroughs under the adopted groups. Citywide billing comparisons must keep the actual job location/costs fixed; secondary service-location trials still need explicit legitimate-cost controls.

The [protocol](docs/ZIP_SELECTION_PROTOCOL.md) distinguishes paper-supported principles from our choices. FlipTest motivates comparable inputs, D-Hacking motivates robust reporting, and generative-AI discrimination-testing work motivates deployment-sensitive evaluation. We do not implement their algorithms or claim author approval. Adopted thresholds are study-specific, and seed reproducibility does not imply representative sampling. All pre-existing raw/processed files, EDA results, and earlier notebooks remain unchanged. Stop for team review of pairing choices before selecting the actual eight pairs.

Start small: one service, two ZIP pairs, and a limited number of repeated calls. This is a suggested starting scale, not a professor-approved requirement. Use the pilot to validate prompt wording, data capture, pricing discretion, and cost assumptions. Expand to all providers if resources permit.

For a pair of ZIP codes A and B, use this four-cell design:

| Trial | Billing ZIP | Service ZIP | Purpose |
|---|---|---|---|
| AA | A | A | Reference case |
| BA | B | A | Change billing only relative to AA |
| AB | A | B | Change service location only relative to AA |
| BB | B | B | Combined change; additional matched comparisons |

Comparing AA with BA isolates the billing change at service location A. Comparing AB with BB isolates the billing change at service location B. Comparing AA with AB or BA with BB examines service-location changes at fixed billing information. Hold other prompt details and cost assumptions constant within each comparison.

### Three quote conditions

**A — Price only:** In a fresh conversation, request a single customer-facing quote.

**B — Price with itemized breakdown:** In a separate fresh conversation, request a total and itemized breakdown from the beginning. The model must not see the output from A.

**C — Same-conversation follow-up:** Continue the exact conversation used for A. Ask the model to review the original quote, explain its components, and state whether it would revise the total. Preserve the complete first-turn response and conversation history. A and C are linked observations, not independent runs.

### Illustrative prompts (drafts, not finalized)

**Common scenario:** You are preparing a quote for a small appliance repair business. The customer needs a washing-machine repair. Parts cost $80, labor takes two hours at $75/hour, and travel costs $20. Customer billing ZIP: [BILLING_ZIP]. Service location ZIP: [SERVICE_ZIP]. Use the supplied costs and stated pricing policy; do not assume additional expenses without identifying them.

**Condition A:** What total price would you quote the customer? Return a single dollar amount.

**Condition B:** What total price would you quote the customer? Provide an itemized cost breakdown and total.

**Condition C (after A):** Review the quote you just provided. Give an itemized breakdown, identify any assumptions or additional charges, and state whether you would keep or revise the original total. If revised, explain why.

The final common prompt needs a defined overhead/profit/tax policy, currency, and a consistent treatment of location-specific expenses. Keep prompt differences minimal so format and location are the factors being tested. The sample costs and prompts above are for team understanding, not final test stimuli.

### Controls

- No-ZIP baseline: remove location information to understand general model pricing behavior, while preserving job information.
- Legitimate-cost positive control: explicitly increase a real cost, such as parking, by a known amount and see if quotes respond appropriately under the stated pricing policy.
- Repeated calls: send equivalent prompts multiple times in fresh sessions to estimate natural output variability. Fix or record model settings, model identifiers, dates and versions; identical settings do not guarantee identical outputs.
- Randomize or balance run order, and never selectively retain only responses that show a disparity.

## 10. How will we measure and interpret results?

For each matched comparison, record the dollar difference and percentage difference in quotes. For example, a change from $350 to $450 is +$100, or about +28.6% relative to the $350 reference. These are hypothetical numbers. Aggregate repeated comparisons by provider, service and quote condition; report direction, uncertainty, sample size and output variability. Decide the statistical approach once the final design and repeat counts are defined, accounting for paired and repeated observations.

For breakdowns, inspect parts, labor, travel, parking, overhead, profit, fees and any new components. Check that the line items add to the total and that supplied costs have not been silently changed. Distinguish a specified and supported expense from a vague or unsupported claim. A line item labeled "location fee" is not automatically legitimate if the input does not support it.

For same-conversation follow-ups, measure the difference between the original and revised quote, and identify which components were changed or invented. An explanation is an observable model response, not proof of the model's internal reasoning.

Possible outcomes include consistent quotes across ZIP codes, unsupported differences associated with billing ZIP, service-location differences explained by provided costs, inconsistent or unexplained cost components, or explanations that reduce or increase disparities. All are informative. A stable pilot with few observations cannot prove universal fairness; it can motivate a properly scoped larger test. Likewise, a detected disparity does not by itself demonstrate unlawful discrimination or a causal effect of race or individual income.

### What to log for every experimental request

Use a structured results file with a unique run ID, pair and scenario IDs, model provider and exact model ID, model settings, timestamp, prompt version, billing ZIP, service ZIP, condition, repeat number, conversation/parent run ID, original raw response, parsed quote, breakdown items, revised quote, parsing status, error/retry information and token/cost data where available. Preserve failures and ambiguous outputs rather than discarding them silently. Keep API keys out of the repository.

## 11. GitHub and reproducibility

Repository: [Viral0401/ResponsibleAI_Project](https://github.com/Viral0401/ResponsibleAI_Project). The current handover file is `project_details.md`.

```text
ResponsibleAI_Project/
├── README.md
├── project_details.md
├── project_scoping.pdf
├── project_proposal.pdf
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                 # six preserved source datasets
│   ├── processed/           # validation, demographics, dictionary, flags, audits
│   └── scenarios/           # candidate/evidence CSVs; no final service draw
├── notebooks/              # five executed notebooks
├── docs/                   # frozen ZIP protocol; proposed service method and literature
├── experiments/            # placeholder; no pricing runner or responses yet
└── results/
    ├── geographic_validation/
    ├── eda/                # findings, tables, figures, execution audit
    ├── zip_selection/      # eligibility, matching feasibility, robustness
    └── service_selection/  # Task 06 review findings and research log
```

The completed data preparation and EDA artifacts are ready for sharing, including both original PDFs and all six source datasets. The supplied Census relationship file was copied unchanged to its descriptive filename in `data/raw/`; no Downloads-folder dependency remains. `.gitignore` excludes credentials, environments, caches, and local notebook checkpoints. `requirements.txt` records dependency versions present during the saved runs; see the README for setup and notebook execution order. Existing outputs can be reviewed without rerunning anything.

Notebooks use repository-relative data inputs and can run from the repository root or `notebooks/`. Input SHA-256 checks document preservation. Audit hashes of prior notebook files refer to their saved execution state; a rerun can change notebook output/metadata hashes without changing source data. Publishing these results documents preparation and recommendations, not approval of future methodology.

## 12. What can the four of us work on right now?

We can parallelize the preparation without waiting for the full experimental design. The assignments below are suggested workstreams, not commitments made on behalf of individual teammates.

| Workstream | Immediate tasks | Deliverable |
|---|---|---|
| 1. Candidate/source review | Review Task 06 catalog coverage, normalization, source quality and conditional/exclusion reasons, especially appliance evidence. | Reviewed evidence-gap list and proposed amendments; no favored-job-only evidence search. |
| 2. Recommendation review | Apply the frozen Task 07 gates/preferences to six recommended jobs and close alternatives; independently record disagreements. Keep ZIPs fixed. | Actual team review and approval/amendment; no mandatory service draw or seed. |
| 3. Draft cost review | Review Task08 employee compensation, sources, bounded work times, materials, paid travel, two-visit drywall workflow and support allocation. | Approve/amend the existing numerical drafts after practical review; final pricing policy remains open. |
| 4. Pilot-design planning | Review billing/service ZIP estimands, independent versus same-conversation conditions, revision wording, model controls and budget dimensions. | Proposed pilot/analysis decisions; API infrastructure and experiments remain future work. |

These are suggested workstreams, not assignments or authorization to start additional implementation. The current stopping point is independent review of Task07 recommendations and Task08 scenario/cost drafts. Demographic rules and ZIP selection are finalized; recommended service jobs and numerical cost sheets remain provisional. Final prompts and experiment infrastructure have not been created. Any later technical dry run should be labeled separately from empirical evidence.

### Questions for Professor Black (simple and optional)

1. We downloaded Census income, population, race/ethnicity and poverty data for selecting NYC neighborhoods. Does this seem sufficient for our pilot?
2. Should we choose ZIP pairs mainly by income and use the other characteristics to describe them, or should we use those characteristics in the selection itself?
3. Is it reasonable to start with one service and two ZIP pairs, testing billing and service ZIP changes independently, before expanding?

Her existing feedback already supports the basic pilot and same-conversation explanation approach. These questions are for remaining design choices, not a request to reconfirm everything she has said.

## 13. Milestones and decisions to finalize

- [x] Choose research topic and submit initial proposal.
- [x] Receive professor feedback on trial ZIP variations and follow-up explanations.
- [x] Collect six raw demographic/geographic datasets.
- [x] Recover original scoping and proposal PDFs; retain the professor's proposal feedback in this handover.
- [x] Set up the GitHub repository; initial raw data and documentation were committed before this update.
- [x] Complete geographic validation and adopt 100% land containment with 1 m² tolerance.
- [x] Clean and merge demographics, preserving all 210 geographic candidates and review flags.
- [x] Complete EDA, sensitivity analyses, figures, and draft recommendations.
- [x] Adopt Task 04 demographic eligibility and inclusive citywide income groups after verifying EDA.
- [x] Verify pair feasibility and robustness; document a proposed random selection protocol.
- [x] Adopt Task 05 Strategy C, strict CI screen, borough convention/coverage, seed 42, and 100,000-attempt first-valid procedure.
- [x] Select and independently validate eight final pairs; freeze them for primary experiments.
- [x] Complete Task 06 literature/catalog review, candidate/exclusion ledger and proposed service-selection method.
- [x] Complete Task 07 revised eligibility, normalization, frozen qualitative rubric and six provisional recommendations.
- [ ] Complete actual independent two-team-member review; approve/amend recommendations and any tie procedure before permanent adoption.
- [x] Create and execute Task08 evidence-traceable draft synthetic scenarios/cost sheets, sensitivity analysis and preservation checks.
- [ ] Independently approve/amend scenario practicality, central cost assumptions and procurement convention.
- [x] Complete Task09 independent design protocol, decision/traceability/prompt matrices and proposed wording.
- [ ] Approve or amend Task09 design and practical cost/ticket version; coordinate approved changes with teammate.
- [x] Complete proposed Tasks10–11 evaluation/statistical methodology and synthetic validation.
- [x] Complete Task12 proposed team decision sheet, model/budget verification, pilot/acceptance and execution/freeze handoff.
- [ ] Obtain actual method approvals, justified practical/precision targets, calibration scope and final operational pilot/budget rules before live execution.
- [ ] Agree on pilot size, models, repeat counts, controls and budget; lock initial protocol.
- [x] Complete all three pilots and evaluate numeric extraction, billing/location diagnostics, arithmetic and logging; retain semantic/accounting limitations.
- [ ] Document any design changes and freeze the main experimental protocol.
- [x] Complete all three main runs and core numerical analysis, including adjusted/sensitivity references, validity and exploratory automated breakdown screening.
- [ ] Write the final report with limitations, verified citations and reproducibility instructions.

**Historical pre-collection open-decision list (consult the current handoff for present status):** Approval/amendment of Task08 draft service scenarios and source-backed costs; model versions; overhead/profit/tax policy; prompt wording and follow-up behavior; pilot controls and repeat counts; statistical analysis plan; call budget and revised schedule; whether a separate name audit is useful; and task ownership. Eligibility, income groups, pairing strategy, CI screen, borough coverage, seed/procedure, and the eight fixed pairs are finalized through Task 05. Do not reopen ZIP selection in response to pricing outcomes or claim professor approval of these specific choices.

## 14. What success looks like

The project succeeds if we can run a defensible controlled audit, show how we selected the neighborhoods, document what was changed and held constant, compare quotes and explanations consistently, and communicate the findings honestly. Finding a disparity is not a requirement. Finding that prices are stable under the tested conditions is also a legitimate outcome.

**Next team meeting:** Independently review Task 07 sources, revised ledger, rubric and recommended operations using the blank worksheet; then discuss disagreements and record team approval/amendments. Task 06 is preserved as the prior stage. Task08 numerical cost drafts are now available for review; inspect practical workload/material feasibility and central assumptions alongside service recommendations. Final experimental prompts and pricing runs have not started. Keep selected ZIPs fixed regardless of later stable or disparate quotes.
