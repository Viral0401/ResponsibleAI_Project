# Task 06 research and collection log

Date: December 4, 2026. Task 06 authorizes a literature review, catalog-derived candidate pool, evidence inventory, and proposed service-selection method. It does **not** authorize selecting the six jobs, choosing a random seed, setting numerical costs, finalizing prompts/pricing policy, calling models, or changing the eight fixed ZIP pairs. No automatic commit/push.

## Collection frame declared before candidate screening

Retain the proposal's three categories provisionally: appliance repair, apartment cleaning, and minor handyman work. Their retention is purposive, not a claim of market popularity or random industry sampling.

Use a bounded convenience frame of publicly accessible provider catalogs: Taskrabbit's NYC location and relevant residential service pages; Handy's NYC residential service pages; Mr. Appliance's New York City catalog and its appliance-specific pages; and Maid Sailors' NYC cleaning catalog. Angi is considered as a commercial cost-guide source and optional corroboration, not a transaction-demand ranking. Manufacturer parts/repair resources and government classifications/wage sources are evidence supplements, not a probability sample of service demand.

Collection rule: read the named providers' location/category menus and the immediately relevant job pages linked from those menus. Record distinct relevant residential job labels and explicitly named repair operations, plus exclusions/uncertain cases. Do not browse infinite model/SKU combinations or treat recommendations/search ranking as demand data. If a page is inaccessible, log that and use another declared provider; do not infer its contents. Additional sources require an explicit reason in this log.

Normalization rule: consolidate aliases and provider duplicates under one canonical job family, retaining aliases/source IDs. Brand, model, room count, furniture type, minor quantities, and symptom wording do not create extra tickets in a random pool. Separate operations only where the work/cost structure genuinely differs. Cleaning subcomponents that are already included in a whole-apartment service are not separately eligible merely to inflate the frame. A broad undiagnosed appliance callout is not equivalent to a diagnosed component-replacement job.

Category boundary: appliance repair concerns existing household appliances with an identified fault/operation; cleaning concerns interior apartment cleaning with explicit scope; handyman concerns bounded assembly/installation/surface-repair work. New construction, emergency response, gas/refrigerant work, and unresolved diagnostic jobs are screened separately or excluded for this study's control requirements, not declared inherently invalid services.

Eligibility is applied after evidence collection. Use explicit pass/conditional/excluded statuses, explain judgments, and distinguish exact-job NYC verification from appliance-category availability. No price or demographic-disparity outcome is inspected. No amounts from market guides will be adopted as internal costs in this task.

## Initial state

Git base `36141d528d5e94357bf318e8f24b9e755e91d152`. The local continuity README is untracked. Final pair/ZCTA hashes match the immutable Task 05 audit. Read project context and the original proposal; professor feedback is retained in `project_details.md`. Earlier continuity statements saying Task 06 is not authorized are historical and are superseded by the user's explicit Task 06 request.

## Literature access notes

Initial direct access to SSRN abstract 5404966 failed; an accessible primary-author or publisher version will be sought. The GenAI paper's accessible arXiv HTML includes a misleading template date line; use bibliographic records/published proceedings, not that template, for dates. Full methods and publication status must be checked before attributing scenario-selection decisions.

## Access and frame-resolution log

- Mr. Appliance's attempted `/new-york-city/` route failed. Its actual `/nyc/` page and local washer/dishwasher pages were accessible. The electric-dryer link redirects to a national page that warns franchise services vary. National component listings do not establish exact NYC component availability.
- Handy's `/locations/new-york` redirected to the general home page; `/services/cleaning/new-york` was inaccessible. No job is accepted on Handy-only NYC evidence. Other declared providers supply the usable local catalogs.
- Taskrabbit NYC and Maid Sailors regular/deep/move-in-out pages were accessible. Job/cost pages were followed for assembly, patching, mounting, window treatments and door work. Collection covers relevant residential menus, not every unrelated errand/outdoor service on the platform. Out-of-boundary neighboring services are recorded as exclusions; unrelated occupations are outside the collection universe.
- Angi guides were added as declared commercial evidence supplements. Whirlpool's manufacturer accessories/parts page, WhirlpoolParts' OEM retail catalog and Home Depot's patch product page were inspected for component/material evidence. These supplement operations already discovered in the provider catalogs; they do not add SKU tickets. WhirlpoolParts is identified as a commercial retailer, not assumed to be the manufacturer.
- Current/2025 direct BLS metro HTML routes redirected to the tables index; the official May 2025 metro index now links to the interactive BLS data portal. The data release and metro name were verified, but no occupation-specific wage values were extracted. This task records retrieval paths, not a wage calibration. ECEC concepts/coverage and SOC descriptions were verified separately.
- Springer confirms *When AI Sets Wages* was published October 27, 2026, in *AI and Ethics*, volume 6, article 610. Its abstract is readable; full text is subscription-only. SSRN abstract metadata is search-accessible, but direct abstract/delivery access failed. Detailed profile-sampling, controls and robustness procedures therefore remain unverified here. No secondary account fills this gap.
- The supplied GenAI DOI has publisher metadata; conference PDF direct access failed. Methods were read in the linked author preprint, with version distinction retained. FlipTest and Anthropic arXiv records and full texts were accessible. D-Hacking's original conference PDF was accessible. RupeeBias v2 full text was accessible; conference publication was not established. Anthropic's research page is December 7, 2023, while the preprint is December 6.
- Added Palinkas et al. as explicitly limited general sampling background. Aguinis/Bradley publisher metadata was located but full text access failed; it is a further-reading lead only, not substantive support for a design claim.

## Screening interpretation

No LLM pricing outputs were consulted. A candidate marked eligible passes an evidence-feasibility screen, not final stimulus/cost validation. Broad undiagnosed repair requests are excluded as experimental jobs; specific repair operations remain conditional when duration, compatible parts, local availability or diagnosis boundaries remain unresolved. Travel and employer overhead are uncalibrated for every candidate. The present pool is deliberately not declared ready for a six-job draw.
