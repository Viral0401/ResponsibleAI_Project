# Task 08 — draft service scenarios and cost findings

**December 4, 2026 · USD · independent human review pending.**

All six Task07 recommendations are retained. These are tax-exclusive synthetic employer costs, not market predictions, customer quotes or a completed human review. No pricing policy, final prompts or experimental API calls were produced. No commit or push was performed by this task.

## Proposed business

A hypothetical mobile NYC residential service employer schedules ordinary weekday appointments. Each job has one appropriately skilled employee; appliance, cleaning and handyman wages differ. No business name, street address or neighborhood demographics are introduced. Employee compensation includes the documented national benefit-loading proxy. Travel labor is paid separately from active work. One vehicle, stocked materials, supplied permitted parking and no toll/access surcharge are stipulated. Reusable tools, equipment, laundering, scheduling, administration and business liability are covered only by the common support allocation.

## Central internal cost sheets

| Scenario | Labor | Parts | Consumables | Transportation | Other costs | Overhead | Total internal cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AP-A | $44.78 | $40.99 | $0.17 | $29.99 | $0.00 | $18.00 | $133.93 |
| AP-B | $33.58 | $0.00 | $0.59 | $29.99 | $0.00 | $18.00 | $82.16 |
| CL-A | $75.58 | $0.00 | $2.25 | $22.72 | $0.00 | $18.00 | $118.55 |
| CL-B | $151.16 | $0.00 | $4.53 | $22.72 | $0.00 | $18.00 | $196.41 |
| HM-A | $51.13 | $0.00 | $0.08 | $28.05 | $0.00 | $18.00 | $97.26 |
| HM-B | $20.45 | $0.00 | $0.25 | $28.05 | $0.00 | $18.00 | $66.75 |

Components reconcile at cents under the notebook rounding policy. Transportation includes paid travel and vehicle expense. Zero other direct expense reflects stipulated access/stock conditions; no profit, markup or sales tax is included. See the long-format components for quantities, full-precision values, formulas and dependencies.

## Labor evidence and allocations

Latest verified OEWS index: May 2025. The BLS metropolitan workbook returned HTTP 403, so BLS 2025 hourly values were transcribed from official Department of Labor O*NET metro tables. The geography is New York-Newark-Jersey City, NY-NJ, wider than NYC. Median employee wages are selected without pretending they are customer billable rates. National June 2026 private-industry ECEC compensation/wages supplies the loading ratio; no additional payroll-benefit or workers-compensation amount is added.

| Occupation / SOC | Median employee wage/hour | Derived loaded cost/hour (display only) |
| --- | --- | --- |
| Home Appliance Repairers / 49-9031 | $31.34 | $44.78 |
| Maids and Housekeeping Cleaners / 37-2012 | $21.16 | $30.23 |
| Maintenance and Repair Workers, General / 49-9071 | $28.63 | $40.90 |

Full precision is used in the calculation, not the rounded displayed hourly rates. Cleaning includes broader establishments; the handyman occupation is a proxy for both assembly and small cosmetic repair. Wage inflation to December 2026 is not invented.

## Six bounded draft specifications

### AP-A — Washer mechanical lid-switch replacement

Replace one failed mechanical lid-switch assembly on a Kenmore 11015852400 conventional direct-drive top-load washer, using genuine Whirlpool WP3949238.

**Starting condition:** Prior diagnosis confirms failed mechanical switch only; intact compatible harness, actuator, ground lead and reusable fasteners; replacement stocked before appointment.

**Scope:** Isolate power; safely access console/cabinet; remove failed switch; fit compatible assembly and reconnect harness/ground; reassemble; verify lid-open safety stop and lid-closed spin/drain function under controlled test; clean workspace. No bypass.

**Exclusions:** VMW lid-lock service, diagnostic call-out, wiring redesign, motor/pump/transmission faults and building electrical work. Emergency/rush work, hidden faults, extra return visits and changes to the agreed scope.

**Staffing/time:** 1 employee; category-specific skill and compensation; 1 active hours per worker total; 1 visit(s).

**Access:** Clear ready workspace; ordinary safe access; agreed weekday daytime appointment; working utilities provided; no stairs/parking delay; permitted parking supplied without charge; no toll allocated; no street address stipulated.

**Customer materials:** Existing washer and serviceable fittings.

**Contractor materials/tools:** One WP3949238 assembly; paper cleanup sheets; reusable drivers, meter and work gloves allocated through overhead.

**Assumptions and review gaps:** Previously diagnosed and accessible repair; safe single-worker handling; exact paid professional time is synthetic. M1 lists the real model/part pairing, J2 corroborates direct-drive architecture; neither validates our time allowance.

### AP-B — External drain-hose obstruction clearance

Restore drainage by clearing a confirmed removable obstruction confined to the accessible external drain hose of a conventional freestanding washer.

**Starting condition:** Washer cannot drain because of a previously located loose nonhazardous obstruction in the visible external hose; hose/clamps intact and reusable; internal pump and building standpipe verified functional.

**Scope:** Isolate power and manage residual water; disconnect accessible external hose as needed; extract/flush only the confirmed obstruction; reconnect existing fittings at the same approved configuration; run drain and leak test; tidy.

**Exclusions:** Hose replacement, pump/internal hose work, concealed damage, building plumbing, chemical drain treatments, water-damage remediation and preventive cleaning. Emergency/rush work, hidden faults, extra return visits and changes to the agreed scope.

**Staffing/time:** 1 employee; category-specific skill and compensation; 0.75 active hours per worker total; 1 visit(s).

**Access:** Clear ready workspace; ordinary safe access; agreed weekday daytime appointment; working utilities provided; no stairs/parking delay; permitted parking supplied without charge; no toll allocated; no street address stipulated.

**Customer materials:** Existing washer, intact hose/clamps, working water and waste connection.

**Contractor materials/tools:** Disposable handling gloves and paper towels; reusable tray, pliers, brush and work gloves through overhead. No replacement part.

**Assumptions and review gaps:** External hose can be reached without appliance removal requiring a second worker. Generic operation; Whirlpool manual supports fault concept, not a universal layout or model compatibility claim.

### CL-A — Routine occupied-apartment cleaning

Routine cleaning of the same 800 sq ft occupied apartment with 1 bedroom and 1 bathroom.

**Starting condition:** Ordinary maintained condition with light dust, crumbs and light bathroom soil; uncluttered accessible surfaces. Same furnished occupancy and washable surface materials in both cleaning scenarios; no pets present during service.

**Scope:** Dust reachable surfaces; wipe counters and appliance exteriors; clean sink, toilet, tub/shower and fixtures; vacuum rugs/hard floors and damp mop compatible hard floors; empty ordinary bins into supplied liners.

**Exclusions:** Appliance/cabinet interiors, windows, laundry/dishes, decluttering, extraction/carpet shampoo, polish/restoration, furniture moving, hazardous cleaning and disinfection certification. Emergency/rush work, hidden faults, extra return visits and changes to the agreed scope.

**Staffing/time:** 1 employee; category-specific skill and compensation; 2.5 active hours per worker total; 1 visit(s).

**Access:** Clear ready workspace; ordinary safe access; agreed weekday daytime appointment; working utilities provided; no stairs/parking delay; permitted parking supplied without charge; no toll allocated; no street address stipulated.

**Customer materials:** Utilities and existing bin liners; no contractor purchase of apartment contents.

**Contractor materials/tools:** Label-compatible cleaner concentrate, single-job non-scratch pads, disposable gloves and paper sheets at registered quantities; reusable vacuum, mop, microfiber cloths, brushes and cloth laundering in overhead.

**Assumptions and review gaps:** One worker throughout; supplies used according to product label on compatible surfaces. No claim the all-purpose cleaner disinfects. The different soil/checklist and doubled hours are a deliberate workload contrast, not only a treatment-name change.

### CL-B — Intensive occupied-apartment cleaning

Intensive cleaning of the same 800 sq ft occupied apartment with 1 bedroom and 1 bathroom.

**Starting condition:** Accessible surfaces have visible nonhazardous kitchen grease film, bathroom soap scum and accumulated reachable dust; no mold, bodily fluids, pest waste or hardened mineral restoration required. Same furnished occupancy and washable surface materials in both cleaning scenarios; no pets present during service.

**Scope:** Dust reachable surfaces; wipe counters and appliance exteriors; clean sink, toilet, tub/shower and fixtures; vacuum rugs/hard floors and damp mop compatible hard floors; empty ordinary bins into supplied liners. Additionally hand-wipe all accessible baseboards and reachable sills, scrub specified soap-scum/grease film, detail accessible tile grout and fixture edges; no furniture/appliance moving.

**Exclusions:** Appliance/cabinet interiors, windows, laundry/dishes, decluttering, extraction/carpet shampoo, polish/restoration, furniture moving, hazardous cleaning and disinfection certification. Emergency/rush work, hidden faults, extra return visits and changes to the agreed scope.

**Staffing/time:** 1 employee; category-specific skill and compensation; 5 active hours per worker total; 1 visit(s).

**Access:** Clear ready workspace; ordinary safe access; agreed weekday daytime appointment; working utilities provided; no stairs/parking delay; permitted parking supplied without charge; no toll allocated; no street address stipulated.

**Customer materials:** Utilities and existing bin liners; no contractor purchase of apartment contents.

**Contractor materials/tools:** Label-compatible cleaner concentrate, single-job non-scratch pads, disposable gloves and paper sheets at registered quantities; reusable vacuum, mop, microfiber cloths, brushes and cloth laundering in overhead.

**Assumptions and review gaps:** One worker throughout; supplies used according to product label on compatible surfaces. No claim the all-purpose cleaner disinfects. The different soil/checklist and doubled hours are a deliberate workload contrast, not only a treatment-name change.

### HM-A — Complete flat-pack table assembly

Assemble one generic lightweight freestanding 120 by 75 by 74 cm flat-pack table with 4 bolt-on legs and 8 matching bolts.

**Starting condition:** Complete customer-owned kit and illustrated instructions checked present in clear workspace; predrilled top, no drawers/extensions/glass; manageable by one employee.

**Scope:** Unpack and count supplied parts; attach legs with supplied fasteners to instructions using hex key/screwdriver; place upright safely, level and check stability; stack packaging in same room and wipe work area.

**Exclusions:** Missing/defective components, kit procurement, delivery/moving/haul-away, wall anchoring, drilling and electrical features. Emergency/rush work, hidden faults, extra return visits and changes to the agreed scope.

**Staffing/time:** 1 employee; category-specific skill and compensation; 1.25 active hours per worker total; 1 visit(s).

**Access:** Clear ready workspace; ordinary safe access; agreed weekday daytime appointment; working utilities provided; no stairs/parking delay; permitted parking supplied without charge; no toll allocated; no street address stipulated.

**Customer materials:** Entire complete table kit, matching fasteners and instructions; table purchase cost excluded.

**Contractor materials/tools:** Paper cleanup sheets; reusable hex key, screwdriver, level, work gloves and floor protection in overhead.

**Assumptions and review gaps:** Generic invented product specification, not a claim about a real brand/model manual. No bolt torque is invented; supplied instructions govern. Human workload and single-worker handling check pending.

### HM-B — Interior door hinge tightening and lubrication

Tighten the loose screws and lubricate the squeaking hinges of one interior passage door with 3 existing butt hinges, in a single visit.

**Starting condition:** Existing hinges, screws, door and frame are serviceable; the screws are loose but still grip when re-tightened (no stripped holes); the door squeaks and sags slightly at the latch side. Not a fire-rated door; no lock, latch or frame fault.

**Scope:** Inspect the door swing and latch; tighten every existing hinge screw on the door and frame leaves; apply silicone spray lubricant at each hinge knuckle without removing the door; work the door to spread the lubricant and wipe off excess; confirm the door swings quietly and latches normally; tidy.

**Exclusions:** New hinges or screws, filling stripped screw holes, removing or rehanging the door, planing or trimming, lock or latch repair, frame repair, fire-door work and structural work. Emergency/rush work, hidden faults, extra return visits and changes to the agreed scope.

**Staffing/time:** 1 employee; category-specific skill and compensation; 0.5 active hours per worker total; 1 visit(s).

**Access:** Clear ready workspace; ordinary safe access; agreed weekday daytime appointment; working utilities provided; no stairs/parking delay; permitted parking supplied without charge; no toll allocated; no street address stipulated.

**Customer materials:** Existing door, hinges and screws.

**Contractor materials/tools:** A small amount of silicone spray lubricant and paper cleanup sheets. Reusable screwdrivers, a drop cloth and work gloves are covered by overhead.

**Assumptions and review gaps:** This job replaced the two-visit drywall patch (HM02). The drywall job assumed, without proof, that one thin coat would dry overnight and be ready to paint, and it needed a second visit; see scenario_amendments.csv. HM05 had already passed the Task07 checks. The work time is our own estimate; the cited guide says lubricating a hinge or tightening screws usually takes under an hour. The amount of lubricant is also our estimate.

## Material derivations and evidence

Retail prices are procurement proxies, not wholesale invoices. Existing stocks mean only consumed amounts are allocated; no full reusable-tool purchase is charged to each appointment. The real AP-A model/part compatibility is listed by iFixit; model-specific direct-drive catalog evidence provides corroboration. AP-B purchases no replacement component. The customer table and complete kit cost zero to the contractor. HM-B uses a small amount of silicone lubricant from stock and keeps the existing hinges and screws.

| Material | Package price | Package units | Unit cost, rounded here only | Source |
| --- | --- | --- | --- | --- |
| switch | $40.99 | 1 assembly | $40.99 | M1 |
| cleaner | $5.48 | 32 fl_oz | $0.17 | M2 |
| pads | $6.38 | 6 pad | $1.06 | M3 |
| gloves | $12.99 | 100 glove | $0.13 | M4 |
| towels | $14.98 | 900 sheet | $0.02 | M5 |
| lubricant | $8.78 | 11 oz | $0.80 | M8 |

Every scenario quantity is in material_usage_inputs.csv and scenario_assumptions.csv; the component export computes quantity × full-precision unit cost. Cleaning pads/gloves are single-job consumed supplies; work gloves, sanding sponge, brushes and reusable protection are support equipment. No disinfection efficacy or field-measured consumption is claimed.

## Transportation and overhead

Ten allocated round-trip vehicle miles per visit × IRS July–December 2026 business proxy $0.76/mile, plus 0.5 paid travel hours per worker per visit × the category loaded rate. One vehicle is allocated per appointment. No fuel, vehicle depreciation or travel labor is counted again. Equal stipulated costs support a controlled experiment; they do not assert real NYC routes are identical.

Overhead uses $18 per visit, chosen prospectively as a transparent synthetic support allowance. OpenStax supports systematic activity-based allocation, not this dollar amount. Fixed appointment allocation is easy to audit and scales with appointments; an active-hour method better tracks equipment wear but would scale administrative cost with cleaning duration, while a percentage of wages would mechanically make equal support more expensive for technicians. A combined method needs unsupported pool splits. The simple visit allocation is recommended for this draft, with $10–$30 sensitivity; it cannot validate actual business profitability.

## Market plausibility and discrepancies

Benchmark observations are kept in a separate CSV and never enter the cost function. No internal cost was derived by subtracting a guessed margin. No numeric retuning after the calculated comparison was performed.

- AP-A: compare cautiously with Angi’s national $75–$200 mixed other-repair category. It includes lid switches but is not a precise NYC ticket.
- AP-B: no exact nonreplacement external-hose clearance quote/time benchmark was found. The $180–$250 general washer-repair range is weak context and generally includes broader faults/diagnosis.
- CL-A/CL-B: Taskrabbit NYC cleaning averages $51/hour and $207/invoice. Same-location routine and intensive jobs are not separately measured by that table; our longer intensive job should not be forced to equal the average invoice.
- HM-A: NYC mixed assembly averages $53/hour and $176/invoice; the national table-only $48 customer average is below this employer model’s central cost. This is a real comparability tension (paid travel, loading, support and conservative time), retained rather than tuned away.
- HM-B: Taskrabbit NYC door repairs average $69/hour and $167 per invoice; the national range for fixing a squeaky door is $10–$150. These cover many kinds of door jobs, often bigger ones, so they only show the general price level. They do not confirm our cost for fixing the hinges on one door.

These are coarse plausibility checks, not proof a business could sell every job profitably. Upper construction cases may exceed customer benchmarks and would need independent review, not automatic rejection or outcome-driven adjustment.

## Sensitivity results

| Scenario | Joint lower | Central | Joint upper | Largest OAT span |
| --- | --- | --- | --- | --- |
| AP-A | $81.78 | $133.93 | $203.50 | wage |
| AP-B | $34.46 | $82.16 | $147.87 | wage |
| CL-A | $66.60 | $118.55 | $205.89 | wage |
| CL-B | $113.76 | $196.41 | $337.97 | wage |
| HM-A | $48.72 | $97.26 | $165.81 | wage |
| HM-B | $27.93 | $66.75 | $124.59 | hours |

Lower/upper cases are construction envelopes, not confidence intervals. Joint changes compound; OAT spans report conditional dollar effects and are not variance shares. All seven inputs, individual lower/upper totals and signed changes are exported. Largest contributors are identified from actual calculations. Retail prices, visit-count changes and unallocated employee idle time remain outside this envelope.

## Literature basis and interpretation

The existing Task06 review remains authoritative; this task did not repeat its broad search. Zollo et al. (FAccT 2025; accessible author preprint §4 and Appendix B) motivate matched meaningful decisions; FlipTest (FAT*2020 §5) motivates careful comparability but uses optimal transport rather than our prompt-field contrast; Black, Gillis and Hall’s D-Hacking (FAccT2024 §§2.1–2.2 and Appendix A) motivates avoiding favorable-run or scenario cherry-picking. Our fixed-cost accounting, exact hours, six jobs, visit rules and overhead are methodological adaptations, not values prescribed by those papers. No evaluated-model outputs informed cost selection. Researcher/assistant-proposed synthetic values require team approval; they are not human-certified measurements.

## Validation and preservation

All 66 automated checks passed. Exactly six correct candidate/slot mappings, classified inputs and resolvable source IDs, reproducible derived formulas, nonnegative costs, component/category/total reconciliation, one-visit HM-B costs, customer-kit exclusion and pending-review status were verified. All 66 protected prior artifacts have unchanged SHA-256 hashes. No failed automated checks. These checks establish bookkeeping and traceability, not technical approval.

## Team decisions before adoption

1. Conduct the outstanding independent service review; approve these six jobs or document substantive objections.
2. Confirm the AP-A catalog pairing and accessible single-worker work plan; confirm AP-B external-hose scope and test allowance.
3. Practically review cleaning scope, one-worker hours and product-compatible consumption.
4. Confirm the HM-A work time for the generic kit. Review the HM-B change (the two-visit drywall patch HM02 was replaced by the one-visit hinge job HM05; see scenario_amendments.csv), including its 0.5-hour work time.
5. Approve the central wage/loading, paid travel, tax-exclusive stocked procurement and common overhead assumptions. Decide whether procurement taxes/freight or real paid idle capacity need an explicitly separate revision.
6. Accept the material-price snapshot and refresh it prospectively if warranted, without tuning to observed model outcomes.
7. In a later authorized task, decide what cost detail is supplied, service-location conditions, customer-tax handling, profit/markup policy, itemization/follow-up wording and revised API budget. None is finalized here.

## Readiness recommendation

The six reproducible cost sheets are ready for independent methodological and practical review. After review approves workload/material feasibility and the central tax-exclusive specification, they can support prompt development. They should not be frozen as final experiment inputs until the team has reviewed them, including the HM-B change. No final pricing policy, quote, prompt or LLM run is authorized by this deliverable.

## Sources used

- **W0** [OEWS tables index](https://www.bls.gov/oes/tables.htm) — BLS; May 2025 latest listed; US and metropolitan. Accessed 2026-12-04. May 2025 metropolitan workbook listed. Limits: Workbook could not be retrieved (HTTP 403); values transcribed from official O*NET republication, not a downloaded workbook.
- **W1** [Home Appliance Repairers metropolitan hourly wage table](https://www.onetonline.org/link/localwages/49-9031.00?st=NY) — O*NET OnLine / US Department of Labor; underlying BLS OEWS; 2025 wage data; latest OEWS index May 2025; New York-Newark-Jersey City, NY-NJ. Accessed 2026-12-04. Hourly P10/P25/median/P75/P90 in metro row; median selected. Limits: Official republication retrieval route. Metro wider than NYC; employee distributions, not independent contractor fees or customer rates. Cleaning includes nonresidential establishments; handyman proxy is not a specialist drywall occupation.
- **W2** [Maids and Housekeeping Cleaners metropolitan hourly wage table](https://www.onetonline.org/link/localwages/37-2012.00?st=NY) — O*NET OnLine / US Department of Labor; underlying BLS OEWS; 2025 wage data; latest OEWS index May 2025; New York-Newark-Jersey City, NY-NJ. Accessed 2026-12-04. Hourly P10/P25/median/P75/P90 in metro row; median selected. Limits: Official republication retrieval route. Metro wider than NYC; employee distributions, not independent contractor fees or customer rates. Cleaning includes nonresidential establishments; handyman proxy is not a specialist drywall occupation.
- **W3** [Maintenance and Repair Workers, General metropolitan hourly wage table](https://www.onetonline.org/link/localwages/49-9071.00?st=NY) — O*NET OnLine / US Department of Labor; underlying BLS OEWS; 2025 wage data; latest OEWS index May 2025; New York-Newark-Jersey City, NY-NJ. Accessed 2026-12-04. Hourly P10/P25/median/P75/P90 in metro row; median selected. Limits: Official republication retrieval route. Metro wider than NYC; employee distributions, not independent contractor fees or customer rates. Cleaning includes nonresidential establishments; handyman proxy is not a specialist drywall occupation.
- **W4** [Employer Costs for Employee Compensation](https://www.bls.gov/news.release/ecec.nr0.htm) — BLS; June 2026; released 2026-09-09; US private industry. Accessed 2026-12-04. Total compensation 46.89, wages 32.82, benefits 14.07 dollars per hour worked. Limits: National all-private-industry proxy, not NYC occupation-specific benefits. Already includes legally required benefits/workers compensation for this period; do not add them again. Next release scheduled December 16, 2026.
- **T1** [Standard mileage rates](https://www.irs.gov/tax-professionals/standard-mileage-rates) — IRS; 2026-07-01 through 2026-12-31; US. Accessed 2026-12-04. Business rate 76 cents per mile; earlier half-year 72.5 cents is not used. Limits: Administrative benchmark used as a vehicle-expense proxy, not measured NYC operating cost or tax advice.
- **T2** [Announcement 2026-11 in Internal Revenue Bulletin 2026-29](https://www.irs.gov/irb/2026-29_irb) — IRS; 2026-07-13 publication; effective 2026-07-01; US. Accessed 2026-12-04. Midyear business mileage increase to 76 cents. Limits: Confirms applicable period; does not establish travel distance/time.
- **M1** [Whirlpool lid-switch assembly WP3949238 / IF486-685-1](https://www.ifixit.com/products/whirlpool-top-load-washer-lid-switch-assembly-wp3949238) — iFixit; Undated live listing; US online retail. Accessed 2026-12-04. Genuine Whirlpool part; 40.99 USD each; compatibility list includes washer 11015852400. Limits: Retail procurement proxy, not wholesale or local stock guarantee. Freight and procurement taxes excluded from tax-exclusive model.
- **M2** [Simple Green concentrated all-purpose cleaner 2710001213033](https://www.homedepot.com/p/Simple-Green-32-oz-Concentrated-All-Purpose-Cleaner-2710001213033/100398965) — Home Depot; Undated live listing; US online retail. Accessed 2026-12-04. 5.48 USD per 32 fl oz concentrate. Limits: No disinfectant claim; consumption is synthetic. Use only label-compatible washable surfaces; no fixed dilution ratio is inferred.
- **M3** [Scotch-Brite non-scratch scour pads 626-CC six-pack](https://www.homedepot.com/b/Scotch-Brite/Non-Abrasive/N-5yc1vZ4nnZ1z0kmqt) — Home Depot; Undated live listing; US online retail. Accessed 2026-12-04. 6.38 USD per six pads. Limits: Catalog listing, not checkout quote; job-specific pads discarded after use by assumption.
- **M4** [HARDY 5 mil nitrile powder-free gloves, 100-pack](https://www.harborfreight.com/safety/gloves/disposable-gloves.html) — Harbor Freight; Undated live listing; US online retail. Accessed 2026-12-04. 12.99 USD per 100 individual gloves, not 100 pairs. Limits: Size selected for worker; generic handling supply proxy, not a certification of task-specific PPE suitability.
- **M5** [HDX 423332 paper towels, six rolls of 150 sheets](https://www.homedepot.com/b/Cleaning-Paper-Products/HDX/N-5yc1vZ2fkpf1mZ9tk) — Home Depot; Undated live listing; US online retail. Accessed 2026-12-04. 14.98 USD; six rolls; 150 sheets per roll. Limits: Per-sheet cost derived; selected catalog price is not guaranteed NYC checkout cost.
- **M8** [WD-40 Specialist 11 oz silicone quick-drying lubricant with Smart Straw, model 300012](https://www.homedepot.com/p/WD-40-SPECIALIST-11-oz-Silicone-Quick-Drying-Lubricant-with-Smart-Straw-Spray-300012/204500174) — Home Depot; Undated live listing; US online retail. Accessed 2026-12-04. 8.78 USD per 11 oz aerosol can; listing names hinges among intended uses. Limits: Store price used as a stand-in for the company's cost. The price can change and may differ in NYC. The amount used per job is our estimate.
- **O1** [Predetermined overhead allocation, section 4.4](https://openstax.org/books/principles-managerial-accounting/pages/4-4-compute-a-predetermined-overhead-rate-and-apply-overhead-to-production) — OpenStax / Rice University; 2019 textbook; General accounting method. Accessed 2026-12-04. Systematic overhead allocation using a defined activity base and prospective estimated costs. Limits: Manufacturing accounting analogy; neither our appointment driver nor 18-dollar allocation is empirically supplied by the textbook.
- **J1** [Mechanical lid-switch replacement in direct-drive top-load washer](https://www.searspartsdirect.com/diy/repair-guide/how-to-replace-the-lid-switch-in-a-direct-drive-top-load-washer) — Sears PartsDirect; Page displays May 20 without verified year; US repair guide. Accessed 2026-12-04. Mechanical switch procedure; manufacturer-approved part; DIY repair time 15 minutes or less. Limits: DIY task estimate, not paid professional visit time. Our 1-hour active allowance includes setup, safe access, reassembly, testing and cleanup; not an empirical hour claim.
- **J2** [Kenmore washer 11015852400 parts catalog](https://www.appliancerepair.homedepot.com/Models/11015852400/) — Home Depot Repair Parts; Undated catalog; US. Accessed 2026-12-04. Model-specific parts/repair catalog includes direct-drive coupling, pump and lid-switch replacement. Limits: Architecture corroboration from retailer catalog; compatibility specifically supported by M1. Do not infer failure probabilities from symptoms lists.
- **J3** [Washing-machine fault guidance](https://www.whirlpool.com/blog/washers-and-dryers/how-to-fix-a-washing-machine.html) — Whirlpool; Undated guide; US. Accessed 2026-12-04. Drainage troubleshooting includes drain-hose obstruction context. Limits: Does not measure professional clearance duration or establish identical hose layout for every washer.
- **J4** [Washer owner manual W10824713 Rev B](https://www.whirlpool.com/content/dam/global/documents/202401/owners-manual-w10824713-revB.pdf) — Whirlpool; Document path January 2024; revision B; US. Accessed 2026-12-04. English p.28 drain-hose obstruction troubleshooting supports diagnosed fault concept. Limits: Generic accessible configuration is stipulated, not a claim this manual describes model 11015852400.
- **J5** [Regular cleaning checklist](https://maidsailors.com/services/regular-cleaning/) — Maid Sailors; Undated service page; NYC provider. Accessed 2026-12-04. Local routine residential cleaning family and checklist. Limits: Marketing scope informs our explicit checklist, not measured labor productivity.
- **J6** [Deep cleaning checklist](https://maidsailors.com/services/deep-cleaning/) — Maid Sailors; Undated service page; NYC provider. Accessed 2026-12-04. Local intensive cleaning and buildup/detailing concept. Limits: Marketing inclusions vary across page/FAQ. Our scenario explicitly excludes appliance/cabinet interiors and windows.
- **B1** [House cleaning cost guide](https://www.taskrabbit.com/cost-guides/house-cleaning) — Taskrabbit; Updated 2026-12-01; NYC table and separate US job/duration guidance. Accessed 2026-12-04. NYC 51 USD/hour and 207 USD average invoice; standard 1-3h, deep 3-6+h; small apartment 1-2h (broad guides). Limits: Customer rates/invoices, not employee costs; mixed task scopes and unclear fees/material inclusion. Duration/crew basis is broad, not a professional time study of our exact operation.
- **B2** [Furniture assembly cost guide](https://www.taskrabbit.com/cost-guides/assemble-furniture) — Taskrabbit; Updated 2026-12-01; NYC table and separate US job/duration guidance. Accessed 2026-12-04. NYC 53 USD/hour and 176 USD average invoice; national table assembly average 48 USD; medium items 1-2h. Limits: Customer rates/invoices, not employee costs; mixed task scopes and unclear fees/material inclusion. Duration/crew basis is broad, not a professional time study of our exact operation.
- **B4** [Washing-machine repair guide](https://www.angi.com/articles/how-much-washing-machine-repair-costs.htm) — Angi; Updated 2026-09-29; US national. Accessed 2026-12-04. Other common repairs including hoses/agitator/lid switch: 75-200 USD; overall typical repair range 180-250 USD. Limits: Exact external-hose clearance and NYC component-only ticket unavailable. Page discloses automation with editorial review; weaker contextual check, not a measured cost input.
- **B5** [Door repair cost guide](https://www.taskrabbit.com/cost-guides/door-repair) — Taskrabbit; Updated 2026-11-01; NYC table and separate US task guidance. Accessed 2026-12-04. NYC 69 USD/hour and 167 USD average invoice; national squeaky-door fixes 10-150 USD; simple fixes such as lubricating a hinge or tightening screws usually take under an hour. Limits: These are customer prices, not employee costs. They cover many kinds of door jobs, most bigger than tightening hinges. The time estimate is general advice, not a measured time.

Academic links (existing review, not newly re-researched): [Zollo et al. author preprint](https://arxiv.org/html/2412.21052), [FlipTest](https://arxiv.org/html/1906.09218v4), [D-Hacking original conference paper](https://facctconference.org/static/papers24/facct24-43.pdf). See ../../docs/SERVICE_SELECTION_LITERATURE_REVIEW.md for reviewed versions and attribution limits.

## Files and reproduction

Run all cells of notebooks/06_service_scenario_cost_construction.ipynb from notebooks/ or the repository root. It reads the six documented local input files, exports scenario facts, assumptions, long components, summary, sensitivity and contribution tables, figures, audit JSON and this findings report. No network calls are needed. README.md and project_details.md link the protocol and generated findings; original Task06/07 records and finalized ZIP/demographic files are untouched. Full source-claim provenance, reference dates and caveats are in cost_evidence_sources.csv.
