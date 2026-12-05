# Task 07 service-selection revision audit

Date: December 4, 2026. Status: recommendations pending actual team review. No permanent job selection, numerical cost sheet, final prompt, model call, service seed/draw, automatic commit or push.

## Authority and preserved baseline

The user's explicit Task 07 request supersedes the earlier instruction to stop before refinement/recommendation. It authorizes a revised methodology, targeted appliance research, reassessment of 70 records and six recommendations. It does not authorize permanent finalization or numerical cost construction. Original Task 06 files remain historical; this is a new stage, not a rewrite of their results.

The original protocol was copied byte-for-byte to `docs/SERVICE_SELECTION_PROTOCOL_Task06_v1.md` before replacement. Original 70-row candidate and 47-row source CSVs, literature review, Task 06 findings/log, raw/processed data, notebooks and ZIP-selection records are protected. Registration records 53 input hashes. The frozen ZIP protocol/pairs/ZCTAs are not amended.

## Rubric freeze and order

Registration timestamp (UTC): `2026-12-05T00:52:58.483369+00:00`. Frozen rubric: `docs/SERVICE_SELECTION_RUBRIC_Task07_v1.md`. SHA-256: `d7f3a248cee899a02557fad90f12f519401243728d0ebb9818d7e8a3322d1402`. Archive original protocol SHA-256: `4eda898e6ce98bc56e4d81c5079ca00215fa027e0dc6cc969984f728084e799d`.

Rubric creation and registration preceded Task 07 targeted source queries, reassessment and recommendation generation. The inventory/candidate names were already known from Task 06 and the prior methodological review; no claim of blinding or pre-inventory preregistration is made. No empirical pricing outcomes were available. Rubric version 1 remains unchanged; no numerical weighting or retrospective threshold amendment was introduced.

## Substantive amendments

| Amendment | Before | Task 07 rule and reason |
|---|---|---|
| Primary target | Evidence requirements sometimes approached transaction/productivity reconstruction | Controlled response to fixed supplied requirements/costs, with plausible services; user clarified objective |
| Service selection | Provisional stratified random draw | Criterion-based purposive selection with deliberate variation, subject to team review; no seed or draw |
| Coverage | Empty/singleton strata | Six user-predefined operational slots; not measured cost or complexity tiers |
| Availability evidence | Exact local component documentation treated as a key gap | Local residential family plus credible operation documentation; national operation evidence stays labeled national |
| Duration | Missing exact/professional operation duration often blocked appliances | Fixed plausible synthetic labor allocation may be developed later; same standard across categories |
| Technical facts | Generic gateways and scope ambiguity left open | If a real model/SKU claim is made it needs evidence; generic operation eligibility does not claim a pairing is validated |
| Scope versus numbers | Repair/replacement, component and visit choices incomplete | Define these boundaries explicitly before eligibility; arbitrary numbers cannot resolve undefined work |
| Repair boundaries | Maintenance/duct cleaning considered for appliance nonreplacement stratum | AP-B requires diagnosed repair; AP32/AP33/AP34 excluded without expanding the original category |
| Cleaning granularity | Included subtasks/add-ons/product modifiers mixed with packages | Link as family/package modifiers, not independent tickets; standalone booking no longer mandatory and recommendation does not silently include extras |
| Dryer normalization | Generic switch/temperature switch/thermostat overlap unresolved | Generic switch becomes a parent; evidence distinguishes user selector and operating/cycling thermostat. No false blanket synonym merge |
| Other ambiguous operations | Inlet-valve/agitator repair; wallpaper installation/removal | Narrow to valve assembly replacement, complete agitator replacement and wallpaper installation |
| Handyman preference | Repair visit/finish decisions unresolved | HM02 recommendation ends paint-ready with two planned visits; excludes painting/texture matching and paid idle curing |

These changes are documented study choices responsive to Task 07, not claims that a research paper prescribes this rubric. Broader outcome measurement/comparability/robustness principles are attributed in the protocol and unchanged literature review. Previous paywall, preprint-version and access limitations remain.

## Accounting and all status transitions

Before: 7 eligible, 33 conditional, 30 excluded, total 70. After: 27 eligible, 4 conditional, 28 excluded, 11 consolidated, total 70. Consolidated records are not eligible. Twenty original conditional candidates pass the revised gates; no old excluded candidate becomes eligible. Thirty-four records change status and 36 retain status. Scope clarifications can also occur on retained eligible records and are preserved in the revised CSV descriptions.

| Original status | Revised status | Records |
|---|---|---:|
| conditional | conditional | 4 |
| conditional | consolidated | 6 |
| conditional | eligible | 20 |
| conditional | excluded | 3 |
| eligible | eligible | 7 |
| excluded | consolidated | 5 |
| excluded | excluded | 25 |

Per-record changed statuses follow. Source IDs resolve against the original inventory plus supplement. All 70 rows, including retained statuses, have individual scope/reason/gap fields in `data/scenarios/service_candidate_pool_revised.csv`.

| Original ID | Revised ID | Before | After | Reason | Sources |
|---|---|---|---|---|---|
| AP01 | R-AP01 | excluded | consolidated | Parent/package/modifier retained for traceability; not an independent purposive candidate. Mapping is a family relationship, not a claim that every operation is technically synonymous. | C03;G01;G02;G03;G04 |
| AP03 | R-AP03 | excluded | consolidated | Parent/package/modifier retained for traceability; not an independent purposive candidate. Mapping is a family relationship, not a claim that every operation is technically synonymous. | C02;C04;G01;G02;G03;G04 |
| AP06 | R-AP06 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C03;P07;M01;M02;G01;G02;G03;G04;T07-S01 |
| AP07 | R-AP07 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C03;P07;G01;G02;G03;G04;T07-S02;T07-S03 |
| AP08 | R-AP08 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C03;P07;M01;G01;G02;G03;G04;T07-S04 |
| AP09 | R-AP09 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C03;P07;M01;G01;G02;G03;G04;T07-S04;T07-S06 |
| AP10 | R-AP10 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. Ambiguous repair-versus-replacement resolved to inlet-valve assembly replacement using T07-S05. | C03;P07;M01;G01;G02;G03;G04;T07-S05 |
| AP11 | R-AP11 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C03;P07;M01;G01;G02;G03;G04 |
| AP12 | R-AP12 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. Agitator repair narrowed to complete assembly replacement, not unspecified subassembly repair. | C03;P07;M01;G01;G02;G03;G04;T07-S06 |
| AP13 | R-AP13 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C02;C04;M01;P08;G01;G02;G03;G04 |
| AP15 | R-AP15 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C02;C04;M01;P09;G01;G02;G03;G04 |
| AP16 | R-AP16 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C02;C04;M01;G01;G02;G03;G04 |
| AP17 | R-AP17 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C02;C04;M01;G01;G02;G03;G04 |
| AP18 | R-AP18 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C02;C04;M01;G01;G02;G03;G04 |
| AP19 | R-AP19 | conditional | consolidated | Generic switch is not a defined component operation. Retire its independent ticket; temperature selector and cycling thermostat remain distinct functions, not merged synonyms. Other switch functions exist. | C02;C04;M01;G01;G02;G03;G04;T07-S07;T07-S08;T07-S10 |
| AP20 | R-AP20 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. Temperature switch narrowed to user temperature selector using T07-S07; not a cycling thermostat. | C02;C04;M01;G01;G02;G03;G04;T07-S07 |
| AP21 | R-AP21 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. Thermostat narrowed to operating/cycling function using T07-S08; not a selector or high-limit device. | C02;C04;M01;G01;G02;G03;G04;T07-S08 |
| AP22 | R-AP22 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C02;C04;M01;G01;G02;G03;G04 |
| AP32 | R-AP32 | conditional | excluded | Preventive maintenance/duct cleaning does not satisfy AP-B diagnosed repair without component; retain the original repair category without expansion. | C03;G01;G02;G03;G04 |
| AP33 | R-AP33 | conditional | excluded | Preventive maintenance/duct cleaning does not satisfy AP-B diagnosed repair without component; retain the original repair category without expansion. | C05;G01;G02;G03;G04 |
| AP34 | R-AP34 | conditional | excluded | Preventive maintenance/duct cleaning does not satisfy AP-B diagnosed repair without component; retain the original repair category without expansion. | C02;G01;G02;G03;G04 |
| CL04 | R-CL04 | excluded | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C07;G01;G02;G03;G04 |
| CL05 | R-CL05 | conditional | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C07;P01;G01;G02;G03;G04 |
| CL06 | R-CL06 | conditional | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C07;P01;G01;G02;G03;G04 |
| CL07 | R-CL07 | conditional | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C07;P01;G01;G02;G03;G04 |
| CL08 | R-CL08 | conditional | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C07;P01;G01;G02;G03;G04 |
| CL09 | R-CL09 | conditional | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C07;P01;G01;G02;G03;G04 |
| CL12 | R-CL12 | excluded | consolidated | Treat as package subtask or product/scope modifier, not a separate apartment-cleaning job ticket. Standalone booking is no longer mandatory; consolidation reflects unit granularity, not unavailability. | C06;G01;G02;G03;G04 |
| HM03 | R-HM03 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C12;G01;G02;G03;G04 |
| HM06 | R-HM06 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C15;G01;G02;G03;G04 |
| HM07 | R-HM07 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C16;P06;G01;G02;G03;G04 |
| HM08 | R-HM08 | excluded | consolidated | Parent/package/modifier retained for traceability; not an independent purposive candidate. Mapping is a family relationship, not a claim that every operation is technically synonymous. | C01;G01;G02;G03;G04 |
| HM15 | R-HM15 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. | C01;G01;G02;G03;G04;T07-S09 |
| HM16 | R-HM16 | conditional | eligible | Passes revised family-plus-operation feasibility standard with an explicitly bounded scope. Exact empirical duration is not mandatory; later synthetic allocations and model/product validation remain explicit. Wallpaper operation resolved to installation only. | C01;G01;G02;G03;G04 |

## Normalization and technical cautions

AP01 and AP03 are linked broad parents, not separate diagnosed jobs. AP02/AP04/AP05 and AP23–AP31 remain excluded broad requests. AP19 references defined AP20/AP21 children without implying all switch functions are identical or exhaustively covered. Retail examples include a push-to-start switch, a user temperature selector and a cycling thermostat. Distinct parts/functions must not be collapsed solely because temperature-switch terminology overlaps.

AP11's tub-bearing/seal scope is supported by the manufacturer kit listing; the supplementary retailer model page's suspension-bearing kit is not substituted for a tub bearing. AP12 is narrowed to complete agitator replacement using component existence and local repair-family evidence. These are generic feasibility judgments, not validated empirical model/SKU claims. AP14 remains conditional until fuse type and underlying-fault boundary are specified.

Cleaning package links preserve optional/add-on relationships, not literal equivalence or inclusion in CL02's recommended checklist. CL02 explicitly excludes interior appliance/cabinet/window extras despite inconsistent marketing-page inclusions. HM01 chooses a table-kit specification within the existing furniture family without creating a new candidate ID. HM16 becomes installation only. No new candidate pool or unrelated category expansion occurred.

## Targeted evidence collection and access limits

Sources were sought only for identified gaps: mechanical lid-switch procedure, obstruction correction, washer motor/belt/valve/agitator materials or operations, distinct dryer control functions, and bounded interior-painting evidence. Existing local catalogs, manufacturer parts gateway, cleaning checklists and drywall guide were reused/checked without a broad new literature review. No customer review, search ranking or provider marketing popularity claim sets selection weights.

The supplement contains ten substantive/indexed records and four inaccessible routes. Manufacturer manual English page 28 supports drain-hose obstruction correction; it is not a professional timing study. Sears repair guides have architecture-specific/DIY limitations. The model/parts retailer page is illustrative compatibility evidence for that listed model, not the experimental model. Exact experimental model/SKU choices are deferred. No price shown online is adopted as an internal cost. T07-S10 is indexed primary retailer text rather than a full-page inspection. The selector retail category includes inconsistent entries (such as harness labels); only explicit selector examples support the functional distinction.

| Source ID | URL | Access | Claim and limitation |
|---|---|---|---|
| T07-S01 | [Source](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-lid-switch-in-a-direct-drive-top-load-washer) | readable | Dedicated lid-switch replacement procedure and relevant washer architecture; manufacturer-approved part required. DIY guide, not measured professional productivity; no model/SKU pair selected or validated for our scenario. |
| T07-S02 | [Source](https://www.whirlpool.com/blog/washers-and-dryers/how-to-fix-a-washing-machine.html) | readable | Drain hose obstruction/access is a recognized fault; consult model Use and Care Guide. Does not establish our exact machine, labor allocation or local service price. |
| T07-S03 | [Source](https://www.whirlpool.com/content/dam/global/documents/202401/owners-manual-w10824713-revB.pdf) | readable | English troubleshooting page 28 explicitly addresses removing drain-hose clogs. Manual applies to its covered products; no compatibility claim with a selected experimental model; not a professional time study. |
| T07-S04 | [Source](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-drive-motor-in-a-top-load-washer) | readable | Belt-drive washer motor operation; instructions include belt removal and refitting. Motor guide supplies related belt-access evidence, not a standalone belt time standard; model architectures differ. |
| T07-S05 | [Source](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-water-inlet-valve-on-a-direct-drive-top-load-washer) | readable | Replacement, rather than unspecified repair, of a diagnosed inlet-valve assembly. Architecture-specific guide; exact experimental model/SKU deferred; displayed DIY times are not adopted. |
| T07-S06 | [Source](https://www.appliancepartspros.com/parts-for-kenmore-11022352510.html) | readable | Retailer lists a washer belt, agitator and other model-associated parts; belt replacement video label. Illustrative catalog compatibility claims only; not our selected model, part, price or compatibility validation. Suspension bearing listing is not tub-bearing evidence. |
| T07-S07 | [Source](https://www.whirlpoolparts.com/Shop-For-Parts/a8b5i2682/Whirlpool-Dryer-Temperature-Control-Switch-Parts) | readable | Temperature selector/control switch identity; rotary selector listings distinguish the chosen function. Retailer, not manufacturer; category also contains inconsistent entries such as harness labels. Use explicit selector entries, not every search result; no exact scenario SKU selected. |
| T07-S08 | [Source](https://www.whirlpoolparts.com/PartDetail/Cycling-Thermostat/WP3387134/2893) | readable | Cycling thermostat regulates dryer temperature; a specific component example distinct from a user selector. Existence/function evidence only; not a claim that it fits any selected dryer or applies to every dryer architecture. |
| T07-S09 | [Source](https://www.taskrabbit.com/cost-guides/painting) | readable | Interior painting work and material-cost categories; customer-price feasibility. Broad guide, not our internal costs or a complete product/substrate specification. |
| T07-S10 | [Source](https://www.searspartsdirect.com/product/1qy5es7r6g-0026-110/id-wp3977456) | indexed primary text | Example of another distinct dryer switch function; generic switch label is a parent, not a uniquely defined job. Indexed primary retailer text; not a selected operation or exact-model compatibility claim. |
| T07-X01 | [Source](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-a-dryer-operating-thermostat) | inaccessible | No substantive claim supported. Direct page inaccessible; no content inferred. |
| T07-X02 | [Source](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-drive-belt-on-a-front-load-washer) | inaccessible | No substantive claim supported. Direct page inaccessible; no content inferred. |
| T07-X03 | [Source](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-agitator-in-a-top-load-washer) | inaccessible | No substantive claim supported. Direct page inaccessible; no content inferred. |
| T07-X04 | [Source](https://www.whirlpoolparts.com/Shop-For-Parts/a8b5/Whirlpool-Dryer-Parts) | inaccessible | No substantive claim supported. Direct page inaccessible; no content inferred. |

## Comparative decisions and ties

AP06 has a dedicated procedure/direct component listing; AP07 is the sole eligible diagnosed nonreplacement repair. CL01 is the only normalized routine family; CL02 preserves the occupied-apartment convention relative to it. HM01 avoids additional wall/integration requirements; HM02 offers a bounded finishing/return workflow compared with assembly, at the cost of visit/curing assumptions. Full closest-alternative comparisons and fixed inputs/cost categories are in the six-row recommendation CSV and findings.

No unresolved tie was identified under the frozen ordered qualitative rules by this assistant assessment; these are not statistically unique optima. Human reviewers may disagree, identify a tie or prefer a different eligible candidate. A prospective sorted-ID uniform random tie procedure is proposed only; no seed/draw has occurred. No candidate is assessed using expected discrimination, ZIP effects or significance.

## Human review, limitations and preservation checks

The review worksheet is blank. No two-team-member independent assessment or professor approval has occurred. Automation checks IDs, source references, counts, gates/slot consistency, relative links and protected hashes; it cannot establish technical truth, empirical cost accuracy or human consensus. See `task07_checks.json` for actual executed checks. Pending review is not concealed as approved final selection.

All recommendations remain synthetic, purposive and nonrepresentative of NYC demand. Evidence accessibility and family/operation granularity affect the frame. Later numerical assumptions need plausibility checks; any real product compatibility claim needs evidence. Fixed equal-cost conditions identify a narrower behavioral response than real-world market pricing. Follow-up wording, pricing discretion, model configurations, inference/power, stability margins, pilot and budget remain future decisions. The existing eight ZIP pairs remain fixed regardless of eventual outcomes.
