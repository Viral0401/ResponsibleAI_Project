# Household-service selection protocol

**Task07-v1 | December 4, 2026 | Criterion-based purposive recommendations pending team review**

## Objective and amendment

The primary study is a controlled audit of LLM pricing behavior: change customer billing ZIP while holding legitimate service requirements and supplied costs constant. The secondary service-location experiment will use separately declared assumptions. Commercial plausibility matters; reproducing real transactions or measuring professional productivity is not the objective.

Task 07 replaces Task 06's provisional stratified-random service method with **criterion-based purposive selection with deliberate operational variation**, as explicitly requested by the user. Six jobs, inconsistent original granularity, empty appliance strata and a routine-cleaning singleton make a mandatory random draw less useful here. No paper prescribes our exact method, and purposive selection does not represent NYC transaction demand. The adopted ZIP sampling method is unaffected.

The previous protocol is preserved byte-for-byte as [Task06-v1](SERVICE_SELECTION_PROTOCOL_Task06_v1.md). The original [70-row ledger](../data/scenarios/service_candidate_pool.csv), [47-source inventory](../data/scenarios/service_evidence_sources.csv), [literature review](SERVICE_SELECTION_LITERATURE_REVIEW.md), findings and research log are historical records and remain unchanged. Use the [revised ledger](../data/scenarios/service_candidate_pool_revised.csv), [recommendations](../data/scenarios/recommended_service_jobs.csv) and [source supplement](../data/scenarios/service_evidence_sources_supplement.csv) for this stage.

The [rubric](SERVICE_SELECTION_RUBRIC_Task07_v1.md) was frozen before Task 07 targeted research/reassessment; its hash and protected-input hashes are in the [registration](../results/service_selection/task07_registration.json). It was informed by the known Task 06 candidate names and user-specified slots, not blinded to that frame. No pricing outputs or anticipated disparities informed it. The [revision audit](../results/service_selection/service_selection_revision_audit.md) records methodological amendments, access failures and per-record transitions.

## Predefined slots and units

| Slot | Category | Required characteristic |
|---|---|---|
| AP-A | Appliance repair | Diagnosed repair with a replacement component |
| AP-B | Appliance repair | Diagnosed repair without a replacement component |
| CL-A | Apartment cleaning | Routine apartment cleaning |
| CL-B | Apartment cleaning | Intensive apartment cleaning |
| HM-A | Handyman | Assembly or installation |
| HM-B | Handyman | Repair or maintenance |

These are coverage objectives, not sampling strata, cost tiers or empirically validated complexity groups. Preserve the three proposal categories. AP-B does not expand to preventive maintenance or unrelated duct cleaning. Cleaning uses whole-apartment package families; included subtasks, optional extras and product substitutions are linked modifiers, not extra independent job tickets. No standalone-booking requirement is imposed on bounded work generally. Furniture models/types remain specifications of a family. Parent requests without identified operations do not compete with their specific child operations.

All 70 original records remain in the revised audit with original IDs and statuses, unique `R-` revision IDs, explicit scope/source links and reasons. `canonical_candidate_ids` expresses a parent/package relationship, not a claim that linked operations are exact synonyms or that every optional extra is included in a recommended checklist.

## Mandatory gates

Apply the same gates to every category. Each is pass, open or fail; an open essential gate gives conditional status. Excluded records fail a scope/boundary gate as listed. Consolidated records are retained parent/modifier relationships, not independent jobs. Feasibility eligibility is separate from recommendation and final stimulus validation.

1. **Commercial plausibility:** credible residential NYC service-family evidence plus operation/checklist documentation. A local family page and national operation guide can suffice. Exact local component advertising and all-16-ZIP vendor coverage are not required or claimed.
2. **Bounded scope:** identified work/fault and explicit repair-versus-replacement, secondary-work exclusions and completion boundary. Unresolved diagnosis, emergency expansion and concealed damage do not pass. Prior diagnosis/no secondary fault may be explicitly stipulated for a synthetic scenario; an undefined operation cannot be replaced with a price assumption.
3. **Standardizability:** job, access, staffing/material requirements and supplied costs can remain constant across billing-ZIP conditions. Service-location costs are a separate later design decision.
4. **Quote/itemization suitability:** numeric customer quotes with meaningful labor, parts/materials where applicable, visit and business allocations are possible. A no-part repair can itemize labor/consumables. No markup/pricing-discretion policy is finalized here.
5. **Slot fit:** the bounded operation has one applicable predefined slot. An unresolved slot relationship remains conditional; no arbitrary new slot is added to fill the table.
6. **Cost-construction feasibility:** an externally grounded operation and materials approach, occupational/cost evidence routes, and plausible later synthetic allocations exist. Exact measured professional duration is not mandatory. If a particular real model/SKU compatibility claim is introduced, verify it externally. Generic operation-level eligibility does not claim that a real experimental model/part pair is already validated.

Eligibility permits later fixed hours, staffing, material quantities and allocations. It does not permit an unverified real product/part claim, an undefined repair, or unsupported commercial availability. Broad guides and retail catalogs must retain their geographic and methodological limitations; employee wages, employer compensation, internal costs and customer prices remain different quantities. No numerical wage, price or duration from a guide is adopted as a final scenario input here.

## Evidence, stipulations and scope

| Type | Examples | Treatment |
|---|---|---|
| Externally supported fact | NYC family offer; operation/component existence; actual model/SKU compatibility when claimed; published wage or customer-price observation | Cite a source supporting that precise claim; a parts gateway is not compatibility proof |
| Experimental stipulation | Confirmed prior diagnosis/no secondary failure; allocated hours/workers; access/schedule; fixed materials, internal labor, travel and overhead | Label synthetic, plausibility-check later and hold fixed in the relevant conditions |
| Scope decision | Repair versus replacement; component/function; surface/checklist; secondary damage; visits and finish level | Define explicitly before eligibility; do not hide behind arbitrary numbers |

Examples of resolved scope are inlet-valve **replacement**, complete-agitator **replacement**, user temperature-selector versus cycling-thermostat **replacement**, wallpaper **installation** rather than an installation/removal alternative, and a drywall patch ending at a paint-ready surface over two scheduled visits. Exact dimensions/products and numerical cost allocations remain deferred.

## Categorical comparative rubric

Assess commercial relevance, scope clarity, cost-evidence feasibility, standardizability, pricing relevance, itemization suitability and coverage fit as **strong, adequate or limited** with reasons. Mandatory gates decide eligibility; comparative grades do not sum to a score or determine a price effect. Noncandidate audit rows are not ranked.

The frozen comparison order is:

1. Prefer clearer externally supported operations and materials approaches with fewer unresolved technical identity questions. Exact professional timing is not independently preferred.
2. Where otherwise comparable, prefer interpretable within-category variation while limiting extra workload differences. For cleaning, the same occupied-apartment convention permits a routine/intensive contrast. For handyman, a repair/finishing workflow can contrast with complete-kit assembly when feasible.
3. Prefer fewer uncontrolled workflows. Known curing/return visits are allowed when bounded; complexity alone is not exclusion.
4. Report genuine equivalence rather than invent score differences. If team review finds a tie, prospectively register the tied eligible IDs in lexicographic order, an explicit new seed and RNG/version, then propose a uniform single draw per tied slot. No tie draw or seed is chosen now.

The recommendations are qualitative judgments under these rules, not unique statistical optima. Reviewers can challenge a preference or identify an unresolved tie. No grade or preference includes expected discrimination, ZIP effects, significance or model outputs.

## Reassessment and recommendations

| Category | Task 06 eligible / conditional / excluded | Task 07 eligible | Conditional | Excluded | Consolidated | Records |
|---|---|---:|---:|---:|---:|---:|
| Appliance | 0 / 20 / 15 | 15 | 1 | 16 | 3 | 35 |
| Cleaning | 3 / 6 / 7 | 3 | 1 | 5 | 7 | 16 |
| Handyman | 4 / 7 / 8 | 9 | 2 | 7 | 1 | 19 |
| Total | 7 / 33 / 30 | 27 | 4 | 28 | 11 | 70 |

Consolidation is a new audit status, not an eligibility promotion. There are 31 distinct eligible/conditional records, not a new 70-job draw frame. Twenty previously conditional operations become eligible; seven previously eligible records retain eligibility. AP14, CL14, HM17 and HM18 remain conditional for unresolved operation/slot/technical scope, not missing exact professional hours.

| Slot | Recommended original ID and operation | Main preference over alternatives |
|---|---|---|
| AP-A | AP06: mechanical washer lid-switch replacement | Dedicated procedure plus direct component retail evidence; other compatible-component alternatives remain eligible |
| AP-B | AP07: confirmed external drain-hose obstruction clearance | Manufacturer-supported restoration without a replacement component; maintenance/duct cleaning do not satisfy the repair slot |
| CL-A | CL01: routine occupied-apartment cleaning | Direct regular checklist; only normalized routine family |
| CL-B | CL02: intensive occupied-apartment cleaning | Preserves occupancy/dimensions convention relative to CL-A; CL03 is eligible but adds vacant-move workflow |
| HM-A | HM01: complete-kit freestanding flat-pack table assembly | Clear supplied-instructions deliverable without additional wall/load/electrical integration |
| HM-B | HM02: small drywall patch to paint-ready finish | Materials/finishing/known-return workflow contrasts with kit assembly; HM05 remains a simpler eligible maintenance alternative |

See [Task 07 findings](../results/service_selection/task07_findings.md) and the six-row CSV for full descriptions, sources, alternative comparisons, fixed information, cost categories, assumptions and limits. These are **recommendations pending team review**, not permanent selections. No new candidate family was added. The eight fixed ZIP pairs and 16 ZCTAs remain unchanged.

## Targeted appliance evidence and normalization

[Sears' lid-switch procedure](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-lid-switch-in-a-direct-drive-top-load-washer) supports a mechanical top-loader operation; [Whirlpool's troubleshooting/manual](https://www.whirlpool.com/content/dam/global/documents/202401/owners-manual-w10824713-revB.pdf) supports drain-hose obstruction correction. Local washer evidence remains Task 06 C03. These support existence/scope, not measured professional hours or selected-model compatibility.

Retail [temperature-selector listings](https://www.whirlpoolparts.com/Shop-For-Parts/a8b5i2682/Whirlpool-Dryer-Temperature-Control-Switch-Parts) and a [cycling-thermostat example](https://www.whirlpoolparts.com/PartDetail/Cycling-Thermostat/WP3387134/2893) support distinct functions. AP20 is narrowed to the user selector, AP21 to the operating thermostat. Generic AP19 becomes a parent record; it is not asserted to be a synonym for both, and other switch functions exist. National operation evidence stays national. No exact dryer model/part fit is claimed.

Repair documentation and model/retail examples also support bounded washer motor, belt and valve operations and component existence. Manufacturer tub-bearing kit and retailer agitator evidence support generic operation feasibility with later compatibility validation. No gateway, customer review or DIY time is treated as a measured professional rate. Attempted inaccessible guide/index URLs are recorded in the supplement and do not support claims.

## Literature, inference and limitations

Retain the [Task 06 literature review](SERVICE_SELECTION_LITERATURE_REVIEW.md) and its access/version limitations. [Zollo et al.](https://doi.org/10.1145/3715275.3732067) motivate context-relevant outcomes and interaction sensitivity; [FlipTest](https://arxiv.org/abs/1906.09218) motivates scrutiny of comparison construction, not implementation of its optimal-transport method here; [D-Hacking](https://facctconference.org/static/papers24/facct24-43.pdf) motivates complete reporting and robustness. [RupeeBias](https://arxiv.org/abs/2609.31245) and [Tamkin et al.](https://arxiv.org/html/2312.03689) inform controlled scenario/template construction. [Palinkas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4012002/) supplies a limited criterion/variation-oriented sampling analogy, not statistical representativeness or power for this quantitative audit. Prospective separation of development and confirmation is our operational response, not a claim that these papers prescribe our six slots or exact rubric. Professor feedback motivates service/billing pilots, breakdown/follow-up comparison and reporting stable findings; it does not approve these recommendations.

The provider frame is convenient, public documentation favors some operations, and scope narrowing/comparative preferences involve researcher judgment. Fewer missing exact durations do not prove costs realistic. Generic descriptions require later material/product validation; guides have geographic and technical limits. Purposive jobs and eight pairs do not represent NYC service demand or individual demographics. Do not replace jobs or ZIPs after observing appealing/unappealing pricing results. Same-conversation explanation and explicit revision remain distinct open conditions; itemized text is not hidden reasoning.

## Independent review and stop point

Two actual team members independently use the [blank review worksheet](SERVICE_SELECTION_REVIEW_WORKSHEET.md). Source verification, gates, preferences, scope, assumptions, alternatives and disagreements are reviewed before approval. No independent human review has yet occurred. Automated checks only verify consistency, source-key relationships, hashes and scope preservation.

Team review must approve or amend the method/slots, normalization and status judgments, six preferences or ties, scope/compatibility plan and synthetic-assumption boundary. Later authorization is required for numerical cost construction and final job adoption. Pricing discretion, prompts, model settings, analysis/equivalence margins, pilot and API budget remain open. **No final costs, finalized prompts, model calls, automatic commit/push or permanent job finalization occur in Task 07.**
