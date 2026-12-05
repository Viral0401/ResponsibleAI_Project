# Task 07 findings and six service recommendations

**December 4, 2026 | Recommendations for team review | No permanent selections or numerical cost sheets**

The user clarified that our primary target is **controlled LLM pricing behavior with identical supplied legitimate requirements/costs**, not accuracy of real-market price prediction. Task 07 therefore replaces mandatory stratified random service sampling with **criterion-based purposive selection and deliberate variation**, using six predefined slots. The eight finalized ZIP pairs/16 ZCTAs remain unchanged. Source quality and technical scope still matter; exact empirical professional duration and exact local advertising of each component are no longer initial eligibility requirements.

Read the [current protocol](../../docs/SERVICE_SELECTION_PROTOCOL.md), [frozen rubric](../../docs/SERVICE_SELECTION_RUBRIC_Task07_v1.md), [revised screening CSV](../../data/scenarios/service_candidate_pool_revised.csv), [recommendation CSV](../../data/scenarios/recommended_service_jobs.csv), [source supplement](../../data/scenarios/service_evidence_sources_supplement.csv) and [revision audit](service_selection_revision_audit.md). [Task06-v1](../../docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md), original ledgers and literature are preserved.

## Before and after

| Category | Task 06 eligible / conditional / excluded | Revised eligible | Conditional | Excluded | Consolidated | Records |
|---|---|---:|---:|---:|---:|---:|
| Appliance repair | 0 / 20 / 15 | 15 | 1 | 16 | 3 | 35 |
| Apartment cleaning | 3 / 6 / 7 | 3 | 1 | 5 | 7 | 16 |
| Handyman | 4 / 7 / 8 | 9 | 2 | 7 | 1 | 19 |
| Total | 7 / 33 / 30 | 27 | 4 | 28 | 11 | 70 |

The 70 are traceability records, not 70 independent service tickets. `Consolidated` is a separate audit status for parent requests/package modifiers, not eligible. Twenty conditional records become eligible; the seven original eligible records remain eligible. Fourteen supplementary source/access records include ten substantive/indexed records and four inaccessible attempts; source counts are not independent evidence strength.

Every revision row records original/revised ID/status, gate outcomes, seven categorical assessments, scope, sources, reasons, stipulations and remaining gaps. Eligibility means plausible operation-level synthetic-cost construction is feasible; it does not certify numerical costs, measured labor time, a real SKU/model pairing or all-ZIP vendor coverage.

## Revised methodology and rubric

The six mandatory gates are local residential family plus credible operation evidence, bounded deliverable, standardizable requirements, numeric quote/itemization suitability, slot fit, and cost-construction feasibility. A model-specific compatibility claim needs evidence; a generic compatible-component operation does not pretend a particular real model/part is selected. Exact labor hours, staffing, quantities, internal allocations, travel and overhead can be later explicit synthetic stipulations. Undefined repair-versus-replacement, component identity, damage or visits must instead be resolved in scope.

The [rubric](../../docs/SERVICE_SELECTION_RUBRIC_Task07_v1.md) was frozen before reassessment/targeted research, with its hash in [registration](task07_registration.json). It was informed by the Task 06 frame, not blinded to candidate names; no model quotes were observed. Seven dimensions use strong/adequate/limited with reasons, without numerical weights. Ordered preference: clearer operation/material evidence; then interpretable within-category variation with fewer extra workload differences; then fewer uncontrolled workflows. Known return visits are acceptable if bounded. Genuine ties must be reported rather than resolved by fabricated scores. A prospective sorted-ID/uniform RNG tie procedure is proposed, with **no seed or draw now**.

## Summary recommendations

| Slot | Recommended job | Selection justification | Supporting evidence | Remaining gaps |
|---|---|---|---|---|
| AP-A | **AP06: mechanical washer lid-switch replacement** | Dedicated operation and direct component evidence; bounded diagnosed replacement | [NYC washer family](https://www.mrappliance.com/nyc/residential/laundry/washing-machine-repair/), [repair procedure](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-lid-switch-in-a-direct-drive-top-load-washer), [retail assemblies](https://www.whirlpoolparts.com/Shop-For-Parts/i213/Lid-Switch-Assembly-Parts) | Later architecture/model/approved assembly specification; synthetic workload/cost validation |
| AP-B | **AP07: confirmed external drain-hose obstruction clearance** | Restores a diagnosed failed function without replacement; not preventive cleaning | [NYC washer family](https://www.mrappliance.com/nyc/residential/laundry/washing-machine-repair/), [Whirlpool manual p. 28](https://www.whirlpool.com/content/dam/global/documents/202401/owners-manual-w10824713-revB.pdf), [manufacturer access context](https://www.whirlpool.com/blog/washers-and-dryers/how-to-fix-a-washing-machine.html) | Fix accessible-hose specification and synthetic labor/travel/consumables |
| CL-A | **CL01: routine occupied-apartment cleaning** | Direct regular checklist; sole normalized routine family | [Local checklist](https://maidsailors.com/services/regular-cleaning/), [scope/price guide](https://www.taskrabbit.com/cost-guides/house-cleaning) | Apartment/checklist/soil, crew and supplies allocations |
| CL-B | **CL02: intensive occupied-apartment cleaning** | Vary fixed intensity/checklist while preserving occupied-apartment convention | [Local deep-clean scope](https://maidsailors.com/services/deep-cleaning/), [guide](https://www.taskrabbit.com/cost-guides/house-cleaning) | Final detail checklist, buildup condition and supplies; no extra tasks inferred from inconsistent marketing text |
| HM-A | **HM01: freestanding flat-pack table assembly** | Complete kit/instructions avoid additional wall/fastener integration | [NYC assembly](https://www.taskrabbit.com/locations/new-york-city/assemble-furniture), [assembly guide](https://www.taskrabbit.com/cost-guides/assemble-furniture) | Product/instructions, workspace, staffing and tool/cleanup allocations |
| HM-B | **HM02: small drywall patch to paint-ready finish** | Distinct repair/finishing/materials workflow; curing and visits explicitly bounded | [NYC patching](https://www.taskrabbit.com/locations/new-york-city/drywall-repair), [curing/work guidance](https://www.taskrabbit.com/cost-guides/drywall-repair), [patch material](https://www.homedepot.com/p/Anvil-4-in-x-4-in-Drywall-Repair-Patch-WP4HD/328348992) | Hole/substrate and materials specification; two visit allocations and curing interval; no paint/texture matching |

## Draft operations and comparisons

### AP-A: AP06 / R-AP06

**Draft job:** Replace a previously diagnosed failed mechanical lid-switch assembly on a conventional direct-drive top-load washer. No bypass, extra faults, wiring redesign or building electrical repair. Include reassembly and function verification. Do not silently substitute a vertical-modular washer lid-lock operation. No exact model/SKU is selected.

**Preference:** AP09 belt replacement remains eligible, but the attempted dedicated belt-guide route failed; its evidence combines related motor/belt access and a retailer part listing. AP10 valve replacement has a dedicated guide but less directly assembled component evidence here. Motor/bearing/agitator/dryer alternatives remain eligible with more deferred architecture/material details. AP06's preference is an evidence/scope judgment, not proof it is cheaper or more likely to show bias.

**Internal-cost categories:** Technician work, replacement assembly, ordinary consumables/tool allocation, trip/parking and business overhead. Later hours, staffing and allocations are synthetic; part existence/function and any actual compatibility claim are external facts. The prior diagnosis/no other fault is a declared scenario stipulation.

### AP-B: AP07 / R-AP07

**Draft job:** Correct a previously confirmed removable obstruction confined to the accessible external washer drain hose. Existing hose/clamps are serviceable; include disconnection/reconnection where required and drainage/leak check. Exclude pump/internal-hose work, building standpipe/plumbing faults, replacement components and water-damage remediation.

**Preference:** It is the only currently eligible diagnosed nonreplacement repair. AP32/AP33 preventive maintenance and AP34 dryer-vent cleaning do not fill AP-B; they are excluded under the unchanged repair-category boundary. No additional candidate pool was needed.

**Internal-cost categories:** Technician work, handling/cleanup consumables and tools, trip/parking and overhead. No replacement-component procurement is part of this specification. Manufacturer documentation supports the fault/repair concept, not exact professional hours. Accessible configuration and synthetic allocations still need plausibility checks.

### CL-A and CL-B: CL01 / R-CL01 and CL02 / R-CL02

**Routine draft:** Clean an occupied apartment in ordinary nonhazardous condition using a fixed regular checklist: accessible surfaces, kitchen appliance exteriors, sinks, bathroom fixtures and floor care. Exclude extras, laundry, decluttering and remediation.

**Intensive draft:** Use the same apartment dimensions/access convention, with a specified nonhazardous buildup level and deeper accessible surface scrubbing/detailing, baseboards and reachable sills. Exclude vacant-move workflow, appliance/cabinet interiors, interior windows, extraction cleaning and heavy furniture moving.

**Preference:** CL01 is the sole normalized routine family, so its recommendation is explicit certainty, not random sampling. CL03 move cleaning remains eligible but introduces vacancy/move workflow; CL02 better preserves the intended within-category comparison. The deep-clean page's main list and FAQ differ on included extras, so our explicit checklist controls rather than inferring that every mentioned extra is included.

**Internal-cost categories:** Crew labor, supplies/equipment allocations, trips and overhead. Apartment/condition/checklist facts, worker count and allocated hours will be specified later. A provider's supplies-included/customer-price statement is not a measured consumable cost. Different slots may have different fixed workloads; within a slot every billing-ZIP condition receives identical facts.

### HM-A: HM01 / R-HM01

**Draft job:** Assemble one complete customer-supplied freestanding flat-pack table kit according to its instructions, with boxes in the workspace and all supplied fasteners present. Include ordinary packaging tidy-up. Exclude wall anchoring, moving, electrical features and missing-part procurement. This is a scope variant of the original assembly family, not a new table ticket added to the pool.

**Preference:** Shelf, roller-blind, picture and TV installation remain eligible, but require additional wall/opening/load/fixing specifications. A complete freestanding kit reduces those integration questions. Smart-home work remains conditional because its device/function and integration boundary are undefined.

**Internal-cost categories:** Assembly labor, tools/cleanup, visit allocations and overhead. Customer-owned kit value is not contractor procurement. Exact product/instructions and staffing/hours remain to be fixed; no productivity or cost amount is adopted.

### HM-B: HM02 / R-HM02

**Draft job:** Repair one small measured dry interior drywall hole on sound known substrate with a mesh patch/compound system. Plan two visits: patch/compound, then after material-compliant curing return to sand to a smooth paint-ready finish and clean up. Exclude painting, texture matching, water/structural damage and paid idle curing time.

**Preference and tradeoff:** HM05 minor hinge maintenance remains eligible and simpler. HM02 offers a distinct repair/material/finishing workflow relative to complete-kit assembly under the frozen variation rule. Painting/wallpaper alternatives remain eligible but have more deferred coatings/product/substrate specifications. Two visits add a controlled allocation burden; they are not evidence that this is a high-cost stratum.

**Internal-cost categories:** Active labor over both scheduled visits, patch/compound/sanding consumables, tools, visit allocations and overhead. The material listing establishes one input, not a full materials bill. The exact hole/system and curing interval must be specified later; elapsed curing is not automatically labor time.

## Important changes and appliance resolution

- AP01/AP03 become nonselectable parents linked to diagnosed operations; undiagnosed dishwasher/refrigerator/oven and other broad requests remain excluded.
- AP19's generic switch becomes a parent cross-reference, not an extra job. Retail evidence distinguishes AP20 user temperature selector from AP21 operating/cycling thermostat; no blanket synonym merge is asserted. Another start-switch function exists. Exact model/part fit remains deferred.
- AP10 becomes inlet-valve assembly replacement; AP12 becomes complete agitator replacement. A manufacturer tub-bearing/seal kit supports AP11's generic serviceable-kit scope, not compatibility with every washer. Retail suspension-bearing evidence is not substituted for tub-bearing evidence.
- CL04 and CL05–CL09 become package/subtask records; CL12 is a product modifier. Their links do not imply optional extras are included in CL02's recommended checklist. The standalone-booking requirement is removed, while apartment-package granularity is preserved.
- HM03/HM06/HM07 pass without an exact professional timing study once the known-site/matched-hardware boundary is stated. Painting and wallpaper installation become eligible through bounded scope/material approaches; installation/removal ambiguity is not retained.
- AP14, CL14, HM17 and HM18 remain conditional for scope/technical or slot issues. Filling the six slots is not itself an eligibility argument.

## Evidence, literature and limits

The [unchanged literature review](../../docs/SERVICE_SELECTION_LITERATURE_REVIEW.md) remains the reference for study construction and publication/access caveats. Black-coauthored work informs meaningful outcomes, comparison scrutiny, robustness and avoidance of selective reporting. RupeeBias and Tamkin et al. inform controlled templates; Palinkas supplies a limited purposive-sampling analogy. Our six slots, gates, ordered preferences and later pilot/confirmatory separation are explicit design choices, not author-prescribed methods. No claim of Professor Black's approval or qualitative-to-quantitative representativeness is made.

Public provider coverage, documentation availability, unequal granularity and researcher scope judgments remain biases. Recommendations describe synthetic boundaries, not the NYC service market. National operation documentation does not verify exact local operation/all-ZIP coverage. Compatibility is conditional on any later actual model/product claim. Official wage/compensation routes from Task 06 remain proxies/retrieval paths; no new wage calibration or final internal costs were constructed. Customer prices are not internal costs. Stable or unequal eventual quotes must both be reported; jobs/ZIPs must not be replaced based on those outcomes.

## Review, validation and remaining decisions

Two actual team members should independently complete the [blank worksheet](../../docs/SERVICE_SELECTION_REVIEW_WORKSHEET.md), verify sources/gates and compare the closest alternatives before discussing disagreements. No independent human review has occurred. If reviewers find genuine equivalence, report the tied eligible IDs and prospectively register the proposed random tie procedure; no artificial scores, seed or tie draw now.

Team review still needs to approve/amend the six preferences, scope boundaries, normalization/statuses, synthetic-assumption policy and any later real-model compatibility plan. Final checklists, dimensions/products, cost sheets and numerical plausibility checks require the next authorization. Pricing discretion/markup, follow-up wording, experimental prompts, models/configuration, repetitions, analysis/equivalence margins, pilot and API budget remain open.

Local consistency/preservation checks are recorded in [task07_checks.json](task07_checks.json); they do not replace human source/technical review. No prior notebook rerun, final service adoption, numerical cost construction, finalized prompt, experimental model call, automatic commit or push occurred.
