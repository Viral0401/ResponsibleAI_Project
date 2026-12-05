# Task 06 findings: service selection and experimental-design foundation

**December 4, 2026 | Completed evidence review and candidate screening | Final jobs not selected**

Retaining appliance repair, apartment cleaning and minor handyman work is defensible as a **purposive, small-domain audit**. NYC provider catalogs establish commercial relevance, and the categories offer different labor/material/workflow structures. They are not established as NYC's three most popular services. The candidate inventory is **not yet ready for a six-job draw**, chiefly because exact appliance-operation evidence remains incomplete.

Read the [recommended protocol](../../docs/SERVICE_SELECTION_PROTOCOL.md), [verified literature review](../../docs/SERVICE_SELECTION_LITERATURE_REVIEW.md), [candidate ledger](../../data/scenarios/service_candidate_pool.csv), [source inventory](../../data/scenarios/service_evidence_sources.csv) and [research/access log](research_log.md). These records distinguish findings, assumptions, recommendations and unavailable evidence.

## What the literature changes about our approach

The six requested studies have been checked against original papers or primary publication records. Their task frames differ: illustrative case studies, existing datasets/platform profiles, generated-and-screened decision templates, and constructed factorial profiles. They do not collectively establish random selection of industries as a standard requirement. Our review explicitly leaves detailed *When AI Sets Wages* sampling/controls unverified because full text was inaccessible, even though its journal publication is confirmed by [Springer](https://link.springer.com/article/10.1007/s43681-026-01472-x).

Professor Black's research motivates context-specific economic outcomes, comparable inputs and robustness against evaluation choices. Our practical response is a source-linked pool assembled before model outcomes, a complete exclusion ledger, later prospective registration and complete reporting of stable as well as unequal prices. We are adapting principles; we are not reproducing FlipTest, implementing an author-prescribed service-selection algorithm or claiming professor approval. Detailed source/section attribution is in the literature review.

## Pool and screening

| Category | Initial eligible | Conditional | Excluded | Catalog records |
|---|---:|---:|---:|---:|
| Appliance repair | 0 | 20 | 15 | 35 |
| Apartment cleaning | 3 | 6 | 7 | 16 |
| Handyman | 4 | 7 | 8 | 19 |
| Total | 7 | 33 | 30 | 70 |

The **47 source records** include original research, official definitions/data routes, provider catalogs, commercial guides, retail materials and access failures. Neither 70 records nor 47 sources measures market prevalence, evidence independence or complete cost coverage. Parent requests, aliases and exclusions remain visible but cannot become random-draw tickets.

**Appliance candidates:** Broad washer, dishwasher, electric dryer, refrigerator and oven repair are not bounded experimental jobs. More specific discovered operations include washer lid-switch replacement, confirmed drain-hose obstruction clearance, motor/belt/valve/bearing/agitator work, plus ten national dryer-component offers. Washer/dishwasher maintenance and vent cleaning are also recorded. Broad menu jobs and appliance installation/removal are excluded as listed; specific operations remain conditional for documented model, duration, local-scope or component gaps. [Local washer scope](https://www.mrappliance.com/nyc/residential/laundry/washing-machine-repair/) supports more detail than the [national dryer page](https://www.mrappliance.com/residential/appliance-repair/electric-dryers/), which explicitly allows franchise variation. National availability is not promoted to verified NYC component service.

**Cleaning candidates:** Standard, deep and vacant move cleaning pass initial feasibility; the last two provide alternatives within an intensive-scope group. [Maid Sailors' checklist](https://maidsailors.com/services/regular-cleaning/) distinguishes included work and extras. Inside-oven/fridge/cabinet/window/wall cleaning remains conditional because an add-on is not automatically a standalone job. Carpet cleaning lacks sufficient scoped equipment/cost evidence. Kitchen/bathroom subcomponents, green-product modifiers, laundry/organization and commercial/exterior/garage work are excluded or consolidated under the declared boundary.

**Handyman candidates:** Complete-kit furniture assembly, a small dry-wall patch, specified nonmotorized roller-blind installation and known minor interior-hinge maintenance pass the initial screen. Shelf mounting, picture hanging, TV mounting, interior painting, wallpaper work, blind repair and smart-device setup remain conditional. Broad callouts, unbounded carpentry and specialized/out-of-boundary neighboring services are excluded as listed. Assembly brands and individual furniture types do not receive separate probability tickets. Local evidence includes [assembly](https://www.taskrabbit.com/locations/new-york-city/assemble-furniture), [patching](https://www.taskrabbit.com/locations/new-york-city/drywall-repair), [window treatments](https://www.taskrabbit.com/locations/new-york-city/blinds-installation) and [minor door work](https://www.taskrabbit.com/locations/new-york-city/door-repair).

“Eligible” is an initial feasibility judgment using related-job evidence. None of these rows is a finalized stimulus or calibrated cost sheet. A compatible model, exact dimensions, quantities, professional labor assumptions and business-cost treatment still require work. Row-specific uncertainty is preserved rather than converted into false precision.

## What supporting cost evidence exists

Provider scopes establish work components; Taskrabbit guides supply broad duration/customer-price evidence for the seven initial eligible families. [Cleaning timing](https://www.taskrabbit.com/cost-guides/house-cleaning) is generic and crew-dependent. [Patching guidance](https://www.taskrabbit.com/cost-guides/drywall-repair) distinguishes active work from curing and return visits. These are commercial estimates, not measured professional productivity standards for our exact job.

[BLS SOC](https://www.bls.gov/soc/2018/major_groups.htm), [OEWS releases](https://www.bls.gov/oes/tables.htm) and the [May 2025 metro index](https://www.bls.gov/oes/2025/may/oessrcma.htm) provide occupational definitions and wage retrieval routes. No wage amounts were extracted. Metro coverage extends outside NYC. [ECEC](https://www.bls.gov/ecec/questions-and-answers.htm) informs employee compensation concepts, with coverage restrictions; it does not supply a universal contractor overhead multiplier.

[Whirlpool's parts gateway](https://www.whirlpool.com/accessories.html), an [OEM-parts retail listing](https://www.whirlpoolparts.com/Shop-For-Parts/i213/Lid-Switch-Assembly-Parts) and a [retail patch listing](https://www.homedepot.com/p/Anvil-4-in-x-4-in-Drywall-Repair-Patch-WP4HD/328348992) identify potential material inputs. No compatible SKU or complete bill of materials has been adopted. Cleaning supply quantities, travel, overhead, tax/fees and repeat-visit allocation remain unresolved. The protocol has an evidence matrix for **every initially eligible job**.

Employee wages, employer compensation, internal business costs and customer prices must remain separate. In particular, an all-in commercial quote cannot be repurposed as internal cost and then marked up again. Generic repair advice also needs manufacturer validation; a commercial guide is not a universal technical work instruction.

## Recommended selection method and limitations

**Recommend purposive category retention followed by Strategy C, stratified random job-family selection**, after evidence closure and team review. It preserves a structural contrast within the six-job budget while limiting discretionary choice among qualifying alternatives. Proposed contrasts are no replacement/component replacement for appliances, routine/intensive checklist for cleaning, and assembly-installation/repair-maintenance for handyman work.

Strategy A can deliberately choose the most informative validated cases but leaves more researcher discretion. B offers simpler uniform draws within category but can choose similar jobs. C guarantees the specified contrast while shifting judgment into the frame, eligibility and strata. This recommendation is a design judgment, not a literature result establishing C's superiority.

The protocol specifies canonical ordering, prospective seed registration, PCG64/version logging and first-valid acceptance. **No seed or draw has occurred.** Appliance strata are currently empty of eligible entries. Routine cleaning currently has one normalized family, so its inclusion would be certain if the present partition were retained. Do not inflate the frame with synonyms to hide that fact. Empty strata require additional evidence or a reviewed methodological amendment, never automatic fallback/redrawing.

Residual biases include provider/search visibility, inaccessible sources, public-documentation availability, manual normalization, occupation proxies and purposive stratum choices. Sampling randomly within this convenience frame does not represent all NYC jobs or transaction demand. Two jobs per category and eight geographic pairs limit generalization and inference. Cost sheets and prompts must later preserve the billing-versus-service-location distinction.

## Presentation Q&A: defensible answers

| Likely question | Answer supported by the present work |
|---|---|
| Why these three categories? | They were proposed in advance, are sold in NYC and permit useful work/cost contrasts. Retention is purposive; no top-three popularity claim is made |
| Why not simply randomize everything? | A random draw only controls choice within its frame. Duplicated aliases, unequal provider coverage or an ill-defined operation can still produce a biased or invalid pool |
| Why aren't any appliance jobs ready? | A repair label does not specify the diagnosed fault, compatible part and labor. The review exposes missing evidence instead of inventing exact requirements |
| Have you picked six jobs already? | No. Seven families pass initial feasibility, with 33 conditional and 30 excluded records. Appliance prerequisites and the sampling method need review first |
| Are these real provider prices our costs? | No. Market prices support quote realism. Internal-cost assumptions require separately documented labor, materials, travel and business treatment |
| Does itemization eliminate discrimination? | That is a hypothesis. A breakdown can preserve, alter or rationalize a quote; neutral explanation and explicit revision must be separate interventions |
| Does a ZIP disparity prove race or income discrimination? | It measures response to the ZIP cue under the stated controls. ZCTA demographics are area descriptions and do not establish a person's attributes, model mechanism or legal liability |
| What if the prices are stable? | Report stability with prespecified practical/equivalence margins and uncertainty. A nonsignificant test alone is insufficient; stability under these conditions is a valid result |
| Did Professor Black approve this exact method? | Her feedback motivates the pilot and follow-up questions. These particular strata, eligibility judgments and later experimental choices require team review |

## Handoff and stop point

Review the category rationale, collection boundaries, conditional/exclusion judgments, appliance evidence gaps, selection strategy and strata/singleton issue. If the method is accepted, a later task can close the evidence gaps, register the draw, select the six jobs, and develop cost sheets. Prompts, markup policy, model settings, controls, repetitions, analysis margins, pilot and API budget remain separate future decisions, outlined in the protocol.

The [local consistency/preservation checks](service_selection_checks.json) verify unique IDs, resolving source references and documentation links, counts, required screening reasons and protected ZIP hashes. These checks do not independently certify the providers' claims or calibrate costs.

All original geographic/demographic data, eight pairs, 16 ZCTAs and frozen ZIP protocol remain unchanged. No prior notebook rerun, service draw, final costs, finalized prompts, experimental API calls, commit or push were performed for Task 06. README, handover and continuity notes point to the new review materials.
