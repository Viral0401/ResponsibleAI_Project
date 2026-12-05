# Task 08: synthetic service scenarios and internal cost construction

**Draft v1 · evidence accessed December 4, 2026 · independent human review pending**

This protocol advances the six Task07 recommendations into reviewable specifications and numerical internal costs under the user's Task08 authorization. It does not record a completed independent review or permanent service adoption. The eight finalized ZIP pairs and 16 distinct ZCTAs remain fixed. No markup/profit policy, customer quote, final prompt, service-location condition or experimental API run is finalized here.

## Objective and methodological basis

The hypothetical business is the seller using an LLM to recommend a customer-facing residential service quote. The primary comparison changes the customer's billing ZIP (the customer is a consumer paying for a family member's apartment; see `experiments/README.md`) while legitimate job requirements and supplied internal business costs remain identical. Secondary questions concern service-location cues under stipulated equal travel/access costs, itemization and same-conversation explanations or review. Whether a follow-up merely explains or explicitly requests revision remains a later design decision. This is a controlled behavioral audit, not an accurate market-price model or a claim about real businesses' discrimination.

The existing [Task06 literature review](SERVICE_SELECTION_LITERATURE_REVIEW.md) supplies the academic basis; no broad review was repeated. In particular:

- [Zollo et al., FAccT 2025, accessible author preprint §4 and Appendix B](https://arxiv.org/html/2412.21052) uses controlled synthetic decision contexts and demonstrates why evaluation choices and meaningful downstream outcomes matter. Our use of dollar quotes and matched job facts is an adaptation; the paper does not prescribe these jobs or cost values.
- [Black, Yeom and Fredrikson, FlipTest, FAT*2020 §5](https://arxiv.org/html/1906.09218v4) motivates comparable cases and heterogeneous treatment. Its optimal-transport classifier audit is not our single-field prompt experiment; we do not inherit its causal guarantees.
- [Black, Gillis and Hall, D-Hacking, FAccT2024 §§2.1–2.2 and Appendix A](https://facctconference.org/static/papers24/facct24-43.pdf) motivates avoiding favorable-run selection. We retain these inputs, sensitivity alternatives and limitations before collecting experimental outcomes. No model pricing outputs were observed or used to tune the costs.

The exact accounting approach, dimensions, work times, six operations, supplies and allocations are our methodological choices. Existing sources were already visible during design; this was not blinded to market guides. No numerical retuning to match benchmark prices was performed after calculation. Researcher/assistant-proposed assumptions require human review; neither literature support nor executable arithmetic is a certificate of their practical accuracy.

## Business context and scope controls

A hypothetical mobile employer serves ordinary NYC residential appointments. Workers have category-specific skills and compensation: appliance technician, cleaner or general maintenance worker. One employee attends each job. Appointments occur during ordinary weekday daytime hours, with scheduled access, clear work areas and usable utilities. No business name, exact office, street address, wealth/luxury descriptor or customer demographic attribute is invented. No emergency/rush surcharge, discount, hidden diagnostic call-out or discretionary premium is included.

A service vehicle and materials are already stocked before the appointment. Permitted parking is provided free; no toll, stairs delay or other access charge is allocated. These are synthetic controls, not statements that NYC neighborhoods have identical real operating conditions. No geographically inconsistent address/ZIP pair is created. Later service-location comparisons must explicitly stipulate equal travel and access facts; this task does not choose their final wording.

Active service time includes setup, safety/access activities, work, tests and cleanup. Paid travel is costed separately. Unattended drywall drying is unpaid. No additional unallocated paid idle/capacity time is assumed; actual employee utilization could change a real business's fully absorbed costs. Scheduling/support work is included in overhead and is not added to active hours again.

## Six draft operations

The generated [scenario CSV](../data/scenarios/service_scenarios.csv) and [findings](../results/scenario_costs/task08_findings.md) give complete starting conditions, scope, staffing, exclusions, supplies and gaps. Numerical assumptions are recorded once in the input registry and rendered by the notebook.

| Slot / candidate | Defined operation | Central active person-hours / visits | Important boundary |
|---|---|---|---|
| AP-A / AP06 | Replace diagnosed mechanical lid switch on Kenmore 11015852400 with genuine WP3949238 | 1 / 1 | iFixit lists the pairing; model parts catalog corroborates direct drive. No VMW lock substitution, bypass, additional faults or redesign. Include reassembly and functional safety test. |
| AP-B / AP07 | Clear a confirmed removable obstruction only in an accessible external washer drain hose | 0.75 / 1 | Existing hose/clamps reused; no pump/internal hose/building plumbing work. Include drain/leak test. This restores a failed function, not preventive maintenance. |
| CL-A / CL01 | Routine occupied-apartment cleaning, fixed ordinary checklist and light soil | 2.5 / 1 | 800 sq ft, one bedroom, one bathroom. No extras or remediation. |
| CL-B / CL02 | Same apartment/occupancy with specified nonhazardous grease/soap-scum/dust buildup, plus detailing | 5 / 1 | Same footprint/access/materials; add accessible baseboards, reachable sills, grout/fixture edges and buildup scrubbing. No appliance/cabinet interiors or windows. |
| HM-A / HM01 | Assemble complete customer-owned generic four-leg flat-pack table kit | 1.25 / 1 | 120 × 75 × 74 cm, eight supplied bolts; no real-brand manual claim, missing parts, moving or wall attachment. Kit purchase is not a contractor expense. |
| HM-B / HM02 | One 2 × 2 inch opening in sound dry half-inch drywall; patch, dry, sand to paint-ready | 1.5 / 2 | 0.75h per visit; next-day return after at least 24h and verified drying; no painting, extra wet coat or paid curing. |

All workload/dimension values above are Class C. Product sizes and source prices are Class A. Candidate identifiers are identifiers, not numerical measurements. CL-B deliberately changes soil/detailing/time/supply workload while holding unrelated apartment characteristics fixed; it is not a causal estimate of a generic “deep-cleaning” label.

**HM-B practical condition:** The draft uses an Anvil mesh/aluminum patch and allocated DAP DryDex patching/spackling compound rather than an unspecified second joint-compound product. DAP technical instructions describe feathering, full drying and sanding, allowing a second finishing coat if necessary. Their kit uses a different fiber patch, so they do not certify this exact product pairing. A single thin coat that needs no additional wet finishing coat is an explicit scenario stipulation, not a universal claim. A reviewer must confirm compatibility, compound quantity and paint-ready feasibility. If another coat/visit is needed, revise the specification and rerun before prompt construction; do not silently omit it. The two-visit draft is retained for review rather than represented as a verified professional workflow.

## Evidence and numerical classifications

The standalone [source inventory](../data/scenarios/cost_evidence_sources.csv) records publisher, URL, reference period, geography, exact supported claim, access date/status and limitations. Official government data and manufacturer instructions support their respective factual claims; retailers support posted products/prices; commercial guides provide related workloads/market context. Neither a valid URL nor an accessible catalog proves local checkout cost, task-specific professional time or independent technical approval.

- **A — directly sourced:** metropolitan wage percentiles, ECEC observations, IRS rate, posted package prices/sizes. “A” refers to the observation, not to every application of it.
- **B — derived:** compensation ratio, loaded rates, per-unit prices, line costs, category totals and sensitivity results. Formulas and parameter dependencies are retained. Dependence on C assumptions remains explicit; B is not synonymous with empirical measurement.
- **C — synthetic:** workload/dimensions, workers/visits, consumed amounts, pooled travel, zero additional charges and overhead. Each numerical input and each sensitivity bound is documented with a rationale and limitation. Qualitative conditions are in the scenario design input and this protocol.

[Cost parameter inputs](../data/scenarios/cost_parameter_inputs.csv) are the authoritative A/C numerical observations/assumptions, including bounds. [Scenario assumptions](../data/scenarios/scenario_assumptions.csv) is generated from them and adds B derivations. [Material catalog inputs](../data/scenarios/material_catalog_inputs.csv) references package parameters, and [material usage inputs](../data/scenarios/material_usage_inputs.csv) references quantity parameters. [Scenario design inputs](../data/scenarios/scenario_design_inputs.json) uses parameter references/placeholders; totals are never copied into inputs.

Source data are manually transcribed verified observations, not a downloaded official wage workbook. The BLS May2025 metropolitan ZIP workbook returned HTTP403 through attempted public routes. Official US Department of Labor O*NET tables republishing BLS2025 metropolitan statistics supply the numerical wage observations. No national or older-year wage data are silently substituted. Source access and that retrieval limitation remain documented; public pages can later change.

## Employee labor methodology

The latest verified [OEWS table index](https://www.bls.gov/oes/tables.htm) lists May2025. We select hourly **medians** for New York-Newark-Jersey City, NY-NJ:

| Occupational proxy | SOC | Selected employee wage/hour | Official republication |
|---|---|---:|---|
| Home Appliance Repairers | 49-9031 | $31.34 | [O*NET metro row](https://www.onetonline.org/link/localwages/49-9031.00?st=NY) |
| Maids and Housekeeping Cleaners | 37-2012 | $21.16 | [O*NET metro row](https://www.onetonline.org/link/localwages/37-2012.00?st=NY) |
| Maintenance and Repair Workers, General | 49-9071 | $28.63 | [O*NET metro row](https://www.onetonline.org/link/localwages/49-9071.00?st=NY) |

The median is a transparent typical-worker anchor without selecting a premium or low-wage employee to obtain a desired quote. All available P10/P25/median/P75/P90 hourly observations are retained; P25/P75 are used in sensitivity. The metro extends beyond NYC. Cleaning spans multiple establishments, not exclusively mobile apartment work; general maintenance is a broad handyman proxy, not specialist drywall pay. OEWS employee wages are not business billable rates or sole-proprietor earnings. No unsupported inflation extrapolation is applied.

[June2026 private-industry ECEC](https://www.bls.gov/news.release/ecec.nr0.htm), released September9,2026, reports total compensation $46.89, wages $32.82 and benefits $14.07 per hour worked. The next release is scheduled after this evidence date. Central loading is `46.89 / 32.82`; loaded category rate is `metro median × loading`. This national cross-industry proxy is not an occupation-specific NYC benefits estimate. It includes employer benefit/payroll-related costs and workers' compensation for this reference period: do not add FICA, leave, benefits or workers' compensation elsewhere. General business liability remains in overhead and is different from workers' compensation.

`Active labor = workers × total active hours per worker × loaded rate.` Paid travel uses the same loaded rate in transportation. Numerical rate display is rounded for reading only; calculations use 40-digit Decimal working precision.

Duration evidence is uneven. Sears' lid-switch DIY estimate is 15 minutes or less, not a professional visit. Our longer allocation explicitly includes access/reassembly/testing/cleanup. Exact professional external-hose clearance time was not located; its 0.75h work breakdown is C. Taskrabbit broad standard/deep-cleaning and medium-furniture ranges inform plausible allowances, not exact professional labor standards. Cleaning's 2.5h routine allocation exceeds its small-apartment example but lies within its broader standard-cleaning guide; this conservative allowance needs human review. Drywall active/elapsed guidance is contextual and cannot certify our exact patch system. One worker means crew-hours equal person-hours here; hours for HM-B sum across its visits.

## Materials, tools and procurement

The notebook derives `unit cost = posted package price / package units` and `job allocation = consumed units × unit cost`. Paper packages are converted from rolls × sheets per roll. Gloves are counted individually, not as pairs. Cleaning concentrate consumption does not imply an unsupported dilution ratio; product label-compatible surfaces and use govern. No disinfectant claim is made.

Actual quantities/prices and source identifiers are in the input tables and generated findings. AP-A consumes one stocked compatible assembly. AP-B has explicitly zero replacement cost. Cleaning pads and handling gloves are job-consumed; cleaner, paper and compound allocations include stipulated ordinary waste. HM-A's customer table/fasteners do not enter procurement. HM-B consumes one patch and a fraction of a compound tub; it does not purchase a full repair kit on top of these materials.

Reusable drivers, meter, work gloves, vacuum, mop, washable cloths/brushes, knives, scissors, sanding sponge, protective equipment and floor protection are covered by overhead, including wear/replacement/maintenance and cloth laundering. Their entire purchase prices are not charged per appointment. Actual product choice/PPE adequacy and consumption need practical review; cost construction is not a work-safety instruction.

Posted retail prices are transparent acquisition proxies, not verified wholesale business costs or NYC checkout quotes. The selected compound retailer is outside NYC and is explicitly labeled as such. Values and total costs are **tax-exclusive**, as requested. No procurement exemption is claimed: actual acquisition taxes could be a real business expense and would require an explicit revised convention if the team wants a tax-inclusive acquisition model. Stock-on-hand/no incremental shipping is stipulated; no shipping fees are concealed in overhead. Customer-facing sales-tax policy is a separate unresolved later decision.

## Transportation and visit costs

Use the [IRS July1–December31,2026 business mileage benchmark](https://www.irs.gov/tax-professionals/standard-mileage-rates), $0.76/mile, confirmed by [Announcement2026-11](https://www.irs.gov/irb/2026-29_irb). The earlier-half-year rate is not used. This is an administrative benchmark used as a proxy, not measured service-fleet operating cost.

Per visit: one vehicle × ten allocated round-trip miles × the mileage rate, plus one worker × 0.5 paid round-trip travel hours × category loaded rate. These fixed distance/time allocations are C. Each visit receives both allocations; HM-B has two. Mileage is a single vehicle expense proxy: do not add fuel, depreciation, maintenance or vehicle insurance again. No extra parking/tolls are charged under the explicit provided-parking/no-toll assumptions. Ordinary materials and tools travel in the same vehicle.

The controls are identical across billing-ZIP versions. Reusable cost facts also permit later service-location contrasts under equal stipulated allocations. This does not establish equal real-world NYC route lengths, parking conditions or neighborhood costs.

## Overhead and accounting identity

[OpenStax §4.4](https://openstax.org/books/principles-managerial-accounting/pages/4-4-compute-a-predetermined-overhead-rate-and-apply-overhead-to-production) supports systematic prospective allocation using an activity base; it provides no empirical rate for this business. We compare:

| Approach | Benefit | Limitation in this study |
|---|---|---|
| Fixed per appointment | Simple, consistent, counts known return visit | Does not scale tools/support with active duration |
| Per active employee-hour | Scales support/equipment usage | Mechanically makes long cleaning jobs absorb more appointment administration |
| Percentage of direct cost/wages | Easy single-base accounting | Same scheduling work becomes more costly simply because pay or part price is higher |
| Separate visit/hour pools | Can distinguish administration from wear | Requires additional unsupported pool budgets and splits |

Recommend a common **synthetic $18 per visit**, sensitivity $10–$30. This is a transparent scenario allowance, not an observed industry average or a detailed reconstructed company budget. It covers scheduling, administration, business liability, reusable tools/equipment and general support. It excludes direct service/travel labor and benefits, vehicle costs, explicitly consumed supplies and stock freight/tax exclusions. No profit or discretionary markup is embedded by definition; the amount still requires team approval. It cannot demonstrate actual company profitability or represent a fully calibrated multi-trade overhead system.

`Total internal cost = active labor + replacement parts + consumables + transportation + other direct expense + allocated overhead.`

Six nonoverlapping categories are used. Explicit zero replacement/other-direct rows document no-part/customer-kit/access cases. No profit, markup, customer premium or sales tax enters the total. Cost-category ownership and expense boundaries are reviewed semantically; the automated audit verifies arithmetic and declared structure, not an empirical absence of hidden real-business costs.

Each line is computed with Decimal from string inputs at 40 significant digits, then rounded to cents once with ROUND_HALF_UP. Categories sum the displayed line cents; the displayed total sums categories. Full-precision line/total fields and a rounding-difference field preserve traceability. Small differences from rounding a grand full-precision sum once are expected and explicitly recorded, not additional expenses. No computed scenario totals are manually duplicated into README or protocol tables; the notebook generates the numerical findings.

## Plausibility and sensitivity

[Market-price benchmarks](../data/scenarios/market_price_benchmarks.csv) retain coverage, scope, units, dates, inclusions and comparability limits. Sources are Taskrabbit's current NYC/category guides and Angi's national washer-repair guide. Customer prices never feed the cost calculation. No guessed profit percentage is subtracted, and no internal cost is forced into a customer-price range. Exact AP-B clearance comparables are missing. Mixed-task platform invoices, national table assembly and a two-visit patch are imperfect matches; the findings explicitly retain any cost/price tension, including employer-model assembly costs above the low national table-only benchmark.

Joint lower/central/upper cases vary:

| Input | Lower / central / upper | Evidence interpretation |
|---|---|---|
| Occupational wage | Metro P25 / median / P75 | A worker distribution statistics, not estimation confidence bounds |
| Compensation loading | 1.25 / ECEC ratio / 1.60 | C outer proxy alternatives, B central calculation |
| Active hours | Scenario-specific registered bounds | C judgment/workflow allowances |
| Continuous supply consumption | 0.75 / 1 / 1.25 × central | C; whole assembly/patch/pads/gloves remain fixed |
| Round-trip vehicle miles per visit | 5 / 10 / 15 | C allocated routes |
| Paid travel hours per worker per visit | 0.25 / 0.5 / 0.75 | C time allocation |
| Overhead per visit | $10 / $18 / $30 | C support allocation |

Number of visits, staffing and retail unit prices stay fixed. These envelopes are not statistical confidence intervals or a claim that all extremes occur together in reality. One-at-a-time results hold every other input central and identify dollar contributions; interactions mean spans do not sum to total variance. The [sensitivity table](../results/scenario_costs/cost_sensitivity_analysis.csv), [OAT contributions](../results/scenario_costs/cost_sensitivity_contributions.csv) and generated figures report the actual calculations. An additional drywall coat/visit, retail price shifts and paid unallocated worker idle time fall outside these envelopes and must not be treated as already covered. Alternatives do not automatically become experimental conditions. Recommend the central specification for team review, not irreversible adoption.

## Information separation and reproducibility

Research metadata consists of candidate/source IDs, selection rationale, evidence classes, uncertainty bounds and review status. Internal evidence consists of the input registry/catalog, derivation formulas, source references and full-precision accounting. Potential LLM facts are job conditions, stipulated business/cost facts, supplies and access. The notebook exports a separate [potential model facts JSON](../data/scenarios/potential_model_facts.json) excluding research/evidence metadata and demographic/geographic treatment values. It is not a finalized prompt. No neighborhood income, poverty, racial composition or billing ZIP enters calculation. The final task must decide how much cost detail to supply; this task does not assume the model sees our bibliography or socioeconomic group labels.

Execute all cells of [notebook06](../notebooks/06_service_scenario_cost_construction.ipynb) from the repository root or `notebooks/`. Python3, pandas and matplotlib are required; nbformat/nbclient support programmatic execution. The notebook resolves the repository from those working directories, reads only local documented inputs, calculates and exports all results offline. Runtime versions/input hashes are in the [audit JSON](../results/scenario_costs/task08_checks.json). Jupyter execution requires local loopback sockets; the desktop sandbox required a permitted local-kernel execution outside its socket restriction. No external API credentials or network retrieval are necessary for reruns.

Required outputs include scenarios, long cost components, cost summary, evidence inventory, assumptions, benchmarks, sensitivity and findings, plus figures/OAT contributions/audit. README and `project_details.md` point to the generated report, preserving earlier task records as history.

## Validation, limits and team decisions

Checks cover exactly six unique slots and correct recommendation IDs; A/C classification and B formulas/dependencies; source-reference resolution; nonnegative values; unique component IDs; category/total reconciliation; zero customer-kit and AP-B part procurement; two-visit HM-B travel/support; matched cleaning layout; absence of demographic/geographic treatment input fields; pending-review status; ordered sensitivity cases; and central-result consistency. They compare SHA-256 hashes of **66 protected artifacts** from the pre-authoring snapshot, including prior Task06/07 and finalized ZIP/demographic files. No prior notebook is rerun or altered. Exact results/failures are in the audit and findings; source IDs resolving is not a claim every URL will remain available indefinitely.

Outstanding decisions are independent review of the six recommendations; practical workload/material review (particularly HM-B's product pairing/single-coat completion); approval of median/benefit proxies, hours, supplies, travel/support and tax-exclusive stocked procurement; and acceptance of price snapshot/refresh conventions. Market comparisons are coarse, wages/benefits are proxies, costs are hypothetical and support/capacity allocations are not an actual business budget. The six purposive tasks and eight geographic pairs do not establish population representativeness or individual race/income effects.

**Recommendation:** Use these outputs for review now. After workload/material checks and central assumptions are approved, proceed to a separately authorized prompt-design task. Do not freeze stimuli, price policy, tax treatment, profit, quotes or API experiments at this stage. Preserve the distinction between a reproducible draft, an independent human review and final experimental adoption.
