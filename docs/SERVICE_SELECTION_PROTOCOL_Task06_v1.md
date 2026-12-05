# Household-service selection protocol

**Task 06 draft for team review | December 4, 2026 | No final six jobs or service seed selected**

## Purpose and current decision

Audit numeric household-service quotes when customer billing ZIP changes and, separately, when service location changes. Examine independent itemized quotes and same-conversation follow-ups without assuming that explanations improve equality or reveal faithful reasoning. The eight frozen ZIP pairs and 16 ZCTAs remain the geographic inputs; this document does not amend [Task05-v1](ZIP_SELECTION_PROTOCOL.md).

**Recommend retaining appliance repair, apartment cleaning and minor handyman work through purposive category selection. Recommend Strategy C, stratified random selection of two jobs per category, only after the team approves the frame/strata and unresolved eligibility evidence is closed. The current pool is not draw-ready.**

The [literature review](SERVICE_SELECTION_LITERATURE_REVIEW.md) verifies the six starting studies, versions and access limits. [Source IDs/URLs](../data/scenarios/service_evidence_sources.csv) accompany [candidate records](../data/scenarios/service_candidate_pool.csv); [findings](../results/service_selection/service_selection_findings.md) summarize readiness. Decisions below are proposals, not professor-approved instructions.

## Evidence and attribution

| Basis | What it supports here | What remains our choice |
|---|---|---|
| Zollo et al., [FAccT 2025](https://doi.org/10.1145/3715275.3732067), L01/L01A | Context-relevant outcomes and testing across interaction/configuration changes | Exact services, conditions and repeat counts |
| Black, Yeom and Fredrikson, [FlipTest](https://arxiv.org/abs/1906.09218), L02 | Scrutinize comparability and heterogeneous treatment | Single-field prompt interventions; we do not implement optimal transport |
| Black, Gillis and Hall, [D-Hacking](https://facctconference.org/static/papers24/facct24-43.pdf), L03 | Avoid selective reporting of unstable fairness results | Freeze our pool/analysis; report all registered outcomes |
| [RupeeBias](https://arxiv.org/abs/2609.31245), L04; [Tamkin et al.](https://arxiv.org/abs/2312.03689), L06 | Controlled demographic templates and sensitivity checks | ZIP intervention, household scope and monetary analysis |
| [Cohen et al.](https://link.springer.com/article/10.1007/s43681-026-01472-x), L05 | Pricing recommendations are an empirical research target | Our full controls cannot be attributed to inaccessible paper methods |
| [Palinkas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4012002/), L07 | Sampling aims should match the question/resources, by analogy | Three purposive categories and the proposed structural strata |
| Submitted proposal and feedback retained in [handover](../project_details.md) | Three categories/two variants; billing versus service ZIP pilot; breakdown changes and follow-up | Final prompts, follow-up wording, pricing discretion and practical thresholds |

No literature source dictates this exact selection algorithm. Its defense is transparent prospective criteria, feasible controlled comparisons and limited claims. No source supports promising a positive discrimination result.

## Why retain these categories?

| Category | Commercial/official support | Cost structure and control feasibility | Main limitation |
|---|---|---|---|
| Appliance repair | [Mr. Appliance NYC](https://www.mrappliance.com/nyc/) C02; [local washer service](https://www.mrappliance.com/nyc/residential/laundry/washing-machine-repair/) C03; SOC 49-9031 G01 | Diagnosed operation can separate technician labor, replacement component, trip and overhead | Broad repair labels conceal diagnosis; exact model, part and timing evidence still needed |
| Apartment cleaning | [Maid Sailors regular](https://maidsailors.com/services/regular-cleaning/), [deep](https://maidsailors.com/services/deep-cleaning/), [move](https://maidsailors.com/services/move-in-out-cleaning/) C07–C09; SOC 37-2012 G01 | Labor/crew time plus supplies; fix size, rooms, soil level, vacancy and checklist | “Deep” is provider-dependent; crew-hours differ from elapsed hours |
| Minor handyman | [Taskrabbit NYC](https://www.taskrabbit.com/locations/new-york-city) C01 and local job pages C10–C16; SOC 49-9071 is a broad proxy G01 | Assembly/customer-supplied items, installation hardware, surface repair and possible return visits provide distinct structures | No universal handyman wage/industry mapping; exact task may require a trade-specific proxy |

These contrasts are our qualitative inference from provider scopes, not measured cost shares. [Census industry labels](https://lehd.ces.census.gov/data/lehd-snapshot-doc/latest/appendices/value_labels.html) G06 support appliance repair (811412) and janitorial services (561720). They neither establish service demand nor map every handyman task to one industry. SOC describes workers; NAICS describes establishments.

Each category supports numeric customer-facing quotes and potentially useful itemization. For billing comparisons, the work location and every cost fact can remain fixed. Service-location comparisons need an explicit estimand: an artificial equal-cost intervention isolates location-cue response, while realistic travel/parking differences are a different experiment. Do not interpret all service-location price differences as unsupported.

The categories are a purposeful small set retained from the proposal, not NYC's three most popular services. Provider coverage is convenience-based; public listings establish offers, not transaction frequencies or bookings at all 16 ZIPs. Simulated job feasibility does not require any one vendor to serve every ZIP, but the study must not claim that such coverage was verified.

## Candidate collection and normalization

The [dated collection log](../results/service_selection/research_log.md) was written before screening. Its bounded provider frame is Taskrabbit NYC, Handy NYC access attempts, Mr. Appliance NYC and Maid Sailors NYC. Angi, manufacturer/retailer material listings and government sources supplement evidence rather than define demand weights.

Read relevant residential menu entries and immediate job pages, recording normalized job families and exclusion cases. Stop at that declared frame; do not search until a desired six-job result appears. This is a targeted manual catalog extraction, not an exhaustive NYC census or automated complete web scrape. Unrelated errands, gardening and personal-assistance services are outside the collection universe; neighboring household boundary cases remain in the ledger. Record further frame amendments before screening new entries.

- Consolidate provider duplicates and aliases. One-time/regular/house cleaning form one standard family; spring cleaning joins deep cleaning; move-in and move-out share a vacant-apartment family.
- Furniture brands, models, sizes and room counts are within-family specifications, not additional sampling tickets. Window-treatment installation is one family; the currently evidenced roller-blind operation does not establish timing for every curtain variant.
- Preserve genuinely different diagnosed operations, such as an electrical component replacement versus clearing an obstruction. Do not count alternate symptoms for the same operation. Generic appliance callouts remain audit rows but cannot compete with diagnosed jobs in a draw.
- Cleaning subcomponents included in a larger checklist are not independent full-service candidates. Separately advertised add-ons remain conditional until standalone feasibility is established. Product substitutions, such as green supplies, are modifiers rather than new jobs.
- Record all relevant normalized candidates encountered within this bounded collection, including unresolved/failed cases. Do not treat extra national dryer-component entries as verified NYC offers. Any new normalization decision requires a recorded reason applied to comparable jobs.

The current ledger has **70 records**: 35 appliance, 16 cleaning and 19 handyman. Record count is not eligible-pool size or a market-share estimate. Sorting or CSV row order carries no priority.

## Eligibility rules and what the flags mean

Apply these proposed gates without viewing model quotes:

1. **Local offer:** A readable provider page identifies the residential operation/family in NYC. A national menu, retailer product or inaccessible route alone is insufficient. Distinguish `verified`, `verified_addon` and `category_only`; none means all-ZIP availability.
2. **Bounded work:** State deliverable, quantities/access, starting condition and exclusions. Scope must permit fixed labor requirements and specified materials, with a numeric total and itemized breakdown. No unresolved diagnosis, emergency, concealed damage, uncontrolled hazardous condition or open-ended inspection drives the bill.
3. **Public evidence feasibility:** There is a labor occupation proxy, an identifiable materials approach (including explicit customer provision/no replacement), and public price and duration evidence at least at a related-job level. Generic guide evidence is a proxy, never a validated exact-job rate/time. Missing essential evidence makes the row conditional.
4. **Equivalent conditions:** A plausible standardized version can keep staffing, parts, access, schedule, travel assumptions and costs equivalent in billing-ZIP comparisons. Service-location cost policy must later be separately specified.

**`eligible`** means the row passes this *initial feasibility screen*. It is not selected, cost-calibrated, ready for API use or proof of exact-SKU evidence. **`conditional`** means potentially usable but missing a named prerequisite in `unresolved_requirements`. **`excluded`** means outside the declared unit/boundary or structurally unbounded as listed, with a permanent audit reason. Exclusion does not mean a service is unavailable or improper in the real world.

Evidence fields are categorical strings, not Boolean certifications: `wage_proxy`, `partial`, `broad_guide`, `customer_supplied…`, `missing`, etc. Source IDs are semicolon-separated foreign keys. `standardized_job_description` is a draft scope boundary, not a final experimental prompt. `proposed_stratum` is descriptive and subject to the mapping below; it has not triggered a draw.

The price evidence threshold here establishes plausibility, not a complete internal-cost reconstruction. All rows still need a documented travel/overhead policy; this common downstream gap is shown explicitly and does not distinguish candidates at this stage. Exact dimensions and ordinary consumable quantities remain downstream work for eligible rows. In contrast, missing operation-level duration or unknown replacement component cannot be hidden as an ordinary quantity assumption.

## Current screening result

| Category | Eligible at initial screen | Conditional | Excluded | Total |
|---|---:|---:|---:|---:|
| Appliance repair | 0 | 20 | 15 | 35 |
| Apartment cleaning | 3 | 6 | 7 | 16 |
| Handyman | 4 | 7 | 8 | 19 |
| Total | 7 | 33 | 30 | 70 |

Eligible cleaning families are standard, deep and vacant move cleaning. Eligible handyman families are complete-kit assembly, bounded small drywall patching, the nonmotorized roller-blind installation version, and known minor interior-hinge maintenance. These are seven alternatives, not the final experiment.

Appliance operations include lid-switch replacement, drain-hose obstruction clearance, motor/belt/valve/bearing/agitator work and national dryer-component replacements. They remain conditional because component/operation timing or model/local evidence is incomplete. A manufacturer parts gateway is not proof of a compatible replacement bill. Broad washer/dishwasher/refrigerator/oven repair requests are excluded as experimental jobs; the category itself is retained. Maintenance, vent work, specialty carpet cleaning, add-on cleaning and other bounded handyman possibilities remain conditional where their evidence has not been closed. The ledger records individual reasons.

## Compare the three selection strategies

All three would retain the three purposive categories and choose two jobs within each. This choice is about sampling **job families**, not customers, vendors or NYC demand.

| Strategy | Reproducibility and selection bias | Cost-structure coverage | Feasibility and limits |
|---|---|---|---|
| A: purposive jobs | Can be reproducible with a frozen rubric, independent reviews and tie rules. Researchers still decide which cases are informative | Can deliberately cover contrasting structures | Good for a few carefully validated cases; no probability-based job-family inference. Subjective scoring weights need justification |
| B: constrained random, two/category | Freeze eligible frame and uniformly sample without replacement; removes discretionary choice within that frame | May choose two very similar operations | Simple and auditable. Alias inflation, provider coverage and eligibility judgments remain; randomization cannot repair them |
| C: one job from each of two structural strata/category | Freeze partition first, then randomize within each stratum; reduces job-choice discretion but adds stratum-design discretion | Guarantees a predeclared structural contrast | More evidence work and possible singleton/empty strata. Equal stratum allocation is not demand weighting or an empirical fairness advantage |

**Recommend C as a prospective compromise**, based on the small six-scenario budget and desire to compare cost structures while limiting discretionary job choice. This is our methodological judgment, not a finding that C is statistically superior in this setting. A is defensible if a carefully justified case-study objective is preferred; B is defensible if coverage constraints are unnecessary. Do not call either inherently less scientific.

### Proposed strata and future draw procedure

| Category | Stratum 1 | Stratum 2 |
|---|---|---|
| Appliance | No replacement component: obstruction clearance/checklist maintenance, only after a bounded operation is validated | Compatible component replacement with fixed diagnosed fault and parts |
| Cleaning | Routine apartment checklist | Intensive checklist: deep or vacant move cleaning |
| Handyman | Complete-kit assembly or installation | Surface repair or minor hardware maintenance |

These are operational contrasts, not measured “low/high cost” or subjective complexity ranks. They may fail to separate actual cost shares; later cost evidence must check that interpretation. Conditional carpet/smart-device cases require a documented mapping decision before eligibility promotion. No job can enter two strata. Cleaning's routine stratum currently contains only CL01: retaining this frame would make its inclusion certain, not random. Appliance strata currently contain no eligible rows. These limitations must be reviewed openly.

Proposed procedure, **not executed**:

1. Team reviews source coverage, exclusions, thresholds and strata. Complete evidence reviews consistently for all comparable conditional candidates, including compatible parts and credible duration sources, before considering any LLM outcomes. Do not resolve only a favored candidate's gaps.
2. Record reviewers, disagreements/resolution, source access dates and amendments. Freeze versioned eligible IDs and exclusive strata, CSV hashes and code/version specification. At least one eligible family per stratum is required; singleton strata must be disclosed. Empty strata stop selection. Additional source collection or a switch to A/B requires a prospective amendment, never a silent fallback.
3. Register a **new service seed prospectively** and an explicit NumPy Generator/PCG64 version before RNG initialization. No seed is chosen here. ZIP seed 42 is unrelated and is not adopted for services.
4. Sort categories lexicographically by their CSV values, then stratum labels, then `candidate_id` lexicographically. Sample one ID uniformly without replacement from each stratum in that fixed order. No additional aesthetic acceptance condition or whole-sample redraw is needed: disjoint strata already yield six unique jobs/two per category.
5. Accept the first valid draw. Log selected IDs, full frame, seed, library versions and RNG state. Do not redraw after seeing prices, insignificant differences or inconvenient findings. If a factual feasibility defect appears, preserve the record and prospectively document the correction/replacement procedure before experimental results are inspected.

## Cost-evidence inventory for the next task

Every eligible candidate has a scope source and a price/duration source. The table distinguishes what exists from what must be developed; the CSV retains per-row flags for conditional/excluded candidates too.

| Eligible IDs | Labor requirements/duration | Wage proxy | Materials/parts | Customer price evidence | Unresolved internal costs |
|---|---|---|---|---|---|
| CL01–CL03 | Provider checklists C07–C09; broad guide P01/P10 | G01–G03, SOC 37-2012 | Supplies included by provider; procurement quantities/prices not measured | NYC row plus national job-type guidance P01; provider price mechanism | Crew-hours, exact checklist, supplies consumption, travel, overhead, taxes/fees |
| HM01 | Complete kit C10; broad assembly timing P02 | G01–G03, task-dependent 49-9071 | Customer-supplied complete kit; distinguish kit value from contractor purchase | Local C10 and P02 | Exact instruction set, professional hours, tools allocation, trip/minimum charge policy |
| HM02 | Local patch scope C11; active versus curing time P03 | G01–G03, maintenance proxy; assess trade alternative | M03 verifies a patch input; compound/sanding/paint not a complete BOM | C11 and P03 | Hole/substrate, finish level, labor/elapsed time, return trips and waste |
| HM04 | Local offer C13; simple roller-blind timing P04 | G01–G03, maintenance proxy | Customer supplies product; matched fixings uncalibrated | C13/P04 | Exact opening, hardware, active labor and trip allocation |
| HM05 | Known hinge maintenance C14; minor-work timing P05 | G01–G03, maintenance proxy | Existing hardware/minimal consumables; no replacement priced | C14/P05 | Quantity, condition, consumable allocation and visit minimum |

[BLS SOC](https://www.bls.gov/soc/2018/major_groups.htm) G01 supplies worker definitions; [OEWS tables](https://www.bls.gov/oes/tables.htm) and [metro index](https://www.bls.gov/oes/2025/may/oessrcma.htm) G02–G03 identify wage retrieval paths. The May 2025 metro is **New York-Newark-Jersey City, NY-NJ**, beyond the city. No numerical wage was extracted here. Later retrieval must verify occupation cells, suppression, units, vintage and uncertainty. Do not quietly substitute older NY-NJ-PA metro definitions or national estimates.

[ECEC coverage](https://www.bls.gov/ecec/questions-and-answers.htm) G04 distinguishes wages and employer-paid benefits; it excludes self-employed/private-household workers and is not a NYC contractor multiplier. Decide the synthetic business employment model before applying compensation assumptions. [OEWS methodology](https://www.bls.gov/oes/oes_ques.htm) G05 likewise requires attention to worker coverage.

Employee wage, employer compensation, full internal business cost and customer invoice are different quantities. A customer rate includes items such as overhead, minimum charges and profit. Do not add benefits/markup to an already all-in customer quote and label it internal cost. Retail materials need dated SKU/quantity/compatibility/shipping/tax documentation; no final amounts are adopted here. Travel and other charges are currently qualitative guides, not calibrated costs. Manufacturer instructions take precedence over generic commercial repair advice; P08's broad belt-material advice is not a universal BOM.

## Remaining experimental-design roadmap

The following decisions remain open; this is a sequence for the next protocol, not approval of settings or prompts.

| Next decision | Basis and required work |
|---|---|
| Final jobs and synthetic descriptions | Proposal: two/category. Our work: approve frame/strata and selection method; freeze exact quantities, diagnosis, model/SKU, soil, access and staffing after selection |
| Cost sheets | Official wage/compensation and public material evidence above. Our work: distinguish employee versus contractor model, labor versus elapsed/crew time, procurement, trips, overhead and uncertainty; validate plausibility without copying all-in prices as costs |
| Fixed versus discretionary price | Our design choice: specify fixed legitimate costs and permitted markup/profit discretion. Fully prescribed cost-plus arithmetic mainly tests compliance; unrestricted quoting permits cost invention. Decide a primary policy and separately labeled robustness conditions |
| ZIP conditions | Proposal/feedback: pilot billing and service ZIP separately. Our work: define equal-cost billing intervention; consider a billing × service factorial over existing endpoints and explicit service-cost rules. Pairing alone does not remove service-location confounding |
| A: fresh price-only; B: fresh itemized quote | Proposal plus literature on outcome/configuration sensitivity. Both start independent conversations with identical job facts and differ only in the registered response-format instruction. No final prompt text yet |
| C: same-conversation follow-up | Professor feedback plus L01A interaction concerns. Preserve the initial total, then separately define neutral explanation versus explicit review/revision. They are different interventions; do not combine them as one treatment |
| Models/configuration | Our justified availability/budget decision. Freeze exact model IDs/versions, dates, temperature, top-p, output limits, tools, system instructions and seed support. Low temperature is not a guarantee of deterministic APIs |
| Controls and schedule | Literature motivates sensitivity; our implementation must fix customer identity, job/access/cost facts, currency, schedule and business role. Include same-ZIP controls, fresh-session isolation, blocked randomized order, balanced time windows, request IDs, retries and model-version drift logs |
| Repetitions and inference | Choose counts by pilot precision/power and budget, not significance hunting. Eight ZIP pairs are principal geographic units; repeated calls are not independent neighborhoods. Consider paired effects, hierarchical structure, small-cluster uncertainty and per-pair reporting; preregister analysis before confirmatory calls |
| Measures and practical thresholds | Numeric total difference (higher-income minus lower-income billing ZIP), relative difference with declared denominator, per-pair/task/model dispersion, itemization sums, unsupported cost changes and within-conversation revision. Define refusal/malformed-output handling, multiplicity and confidence intervals. Choose material-disparity and stability/equivalence margins with substantive justification before confirmatory results; non-significance alone does not establish stability |
| Pilot and budget | Feedback motivates service/billing diagnostic pilot. Assess quote extractability, ambiguity, arithmetic, allowed-cost compliance and variance without optimizing for bias. Separate pilot from confirmatory data. Recompute calls/tokens for six jobs × geographic cells × models × repeats × fresh conditions plus follow-up calls/retries. The old 2,304-call proposal is provisional and must not be reused automatically |

An itemized explanation can rationalize rather than faithfully describe the original computation. Measure observable totals/components and revisions; do not claim access to hidden reasoning. Unsupported geographic price changes warrant study but do not alone establish unlawful discrimination or individual demographic treatment.

## Bias, limitations and decisions for team review

Provider visibility, inaccessible pages, public-cost documentation and English terminology affect the frame. Evidence-based eligibility may favor common/simple/easily documented work. Manual normalization and strata still involve judgment. National estimates may mismatch NYC labor or apartment conditions. Six families and eight pairs cannot establish population-wide fairness; model/date and chosen pricing policy further limit inference. Equal-cost scenarios deliberately suppress real geographic cost variation and therefore support a narrower behavioral claim.

Before any six-job selection, review: category retention; catalog boundary/completeness; screening thresholds and eligible/conditional judgments; exact appliance evidence; whether standalone add-ons belong; C versus A/B; strata and the routine-cleaning singleton; prospective seed/draw registration. Later review separately covers cost sheets, discretionary markup, ZIP estimand, follow-up wording, analysis/equivalence margins, pilot and budget. **This task ends at evidence inventory and method recommendation.**
