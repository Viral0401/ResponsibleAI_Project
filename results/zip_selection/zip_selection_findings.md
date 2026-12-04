# Task 04 — demographic eligibility and pairing feasibility findings

Date: December 4, 2026. Demographic rules and income groups adopted as authorized by Task 04. Pairing strategy, CI screen, representation constraints, and seed await approval. **No experimental pairs were drawn.**

## Eligibility

From 210 geographic candidates, 166 meet population >=5,000, valid numeric income, and numeric relative income MOE <=20%. All remain subject to the existing 100% NYC land-containment rule with 1 m² tolerance. These are study-specific choices, not Census standards. Race, ethnicity, and poverty are descriptive only.

Independent failed reasons overlap: population below 5,000 = 37; unavailable income = 30; top-coded income = 4; unavailable relative income MOE = 34; observed relative MOE above 20% = 10. Do not add these counts. Sequentially: population excludes 37, numeric income excludes 2 more, numeric MOE excludes 0 more, and relative MOE excludes 5 more, totaling 44. All 210 rows and explicit reasons remain in `nyc_zcta_eligibility.csv`; all 166 eligible rows, including the middle-income group, are in `nyc_zcta_eligible_pool.csv`.

## Income groups

Linear-interpolated quartiles from the 166-area pool are Q1=$65,913.50, Q3=$105,925.00. Lower <=Q1 and higher >=Q3; all boundary ties are included. No earlier 176-area cutoffs are reused.

| income_group | zctas | income_min | income_max | q25_cutoff | q75_cutoff | at_q25_boundary_n | at_q75_boundary_n | bronx_n | brooklyn_n | manhattan_n | queens_n | staten_island_n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lower | 42 | 24086.0 | 65895.0 | 65913.5 | 105925.0 | 0 | 0 | 17 | 12 | 10 | 3 | 0 |
| middle | 82 | 65969.0 | 105904.0 | 65913.5 | 105925.0 | 0 | 0 | 6 | 18 | 7 | 44 | 7 |
| higher | 42 | 105932.0 | 204885.0 | 65913.5 | 105925.0 | 0 | 0 | 0 | 8 | 19 | 10 | 5 |

## Geographic representation

| Borough | Geographic pool | Demographically eligible | Excluded | Lower | Higher |
| --- | --- | --- | --- | --- | --- |
| Bronx | 24 | 23 | 1 | 17 | 0 |
| Brooklyn | 38 | 38 | 0 | 12 | 8 |
| Manhattan | 69 | 36 | 33 | 10 | 19 |
| Queens | 66 | 57 | 9 | 3 | 10 |
| Staten Island | 13 | 12 | 1 | 0 | 5 |

The primary borough is the largest Census land overlap, with FIPS tie-break and retained other overlaps. The Bronx has lower but no higher tail candidates; Staten Island has higher but no lower tail candidates. Therefore same-borough pairing cannot represent all five boroughs under these citywide groups.

## Pairing strategies

| strategy | valid_candidate_edge_combinations | maximum_nonoverlapping_pairs | exactly_eight_pairs_feasible | all_five_boroughs_in_eight_feasible | gap_min | gap_median | gap_max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 1764 | 42 | True | True | 40037.0 | 88125.5 | 180799.0 |
| B | 316 | 21 | True | False | 41611.0 | 94842.5 | 155165.0 |
| C | 1764 | 42 | True | True | 40037.0 | 88125.5 | 180799.0 |

The strict interval screen retains 1764 of 1764 lower–higher edges in the primary pool, removing 0. Minimum clearance between high lower-CI bound and low upper-CI bound is $20,538. It currently adds no restriction. Maximum disjoint capacities use graph matching; five-borough feasibility uses binary optimization with unique-vertex constraints. Solver assignments are discarded and no ZIP pair list is saved.

Potential edge income differences describe all qualifying combinations, with ZIPs reused across those combinations; they are neither independent observations nor the distribution of a selected eight-pair sample. Strategy C shares A's local edges; its geographic requirement constrains the sample jointly. Do not infer sample inclusion probabilities from edge frequencies.

### Strategy-specific tradeoffs

- **A: unrestricted citywide.** Simplest sampling frame and broad billing-ZIP contrasts with fixed service facts; no guarantee that an eight-pair draw covers all boroughs. Income-tail composition, edge degrees, and the distinction between neighborhoods and households limit representativeness. Cross-borough service-location changes require explicit cost controls.
- **B: same primary borough.** May improve geographic comparability, but borough membership is not a guarantee of equal travel or other costs. It removes all Bronx and Staten Island pair participation in this pool, restricting the population described. A same-borough requirement is not necessary to isolate billing ZIP when the service location is fixed. It may simplify secondary location comparisons while leaving local cost variation to control.
- **C: geographically balanced citywide.** Maintains the A edge pool but conditions the sample on five-borough presence. It avoids B's geographic omission while altering ZCTA inclusion probabilities, potentially increasing participation of small borough/tail groups. It guarantees neither equal quotas nor within-borough contrasts, proximity, or population representation. It is well aligned with fixed-location billing comparisons; secondary location changes remain subject to real-cost controls.

## Robustness

| population_minimum | max_relative_income_moe_pct | eligible_zctas | lower_candidates | higher_candidates | maximum_nonoverlapping_pairs |
| --- | --- | --- | --- | --- | --- |
| 1000 | 15 | 146 | 37 | 37 | 37 |
| 1000 | 20 | 166 | 42 | 42 | 42 |
| 1000 | 25 | 170 | 43 | 43 | 43 |
| 5000 | 15 | 146 | 37 | 37 | 37 |
| 5000 | 20 | 166 | 42 | 42 | 42 |
| 5000 | 25 | 169 | 43 | 43 | 43 |

The full sensitivity CSV reports 36 A/B/C configurations plus 12 cross-borough-only diagnostics. All eight-pair feasibility and all-five-borough results are explicit. Alternative cutoffs recompute income groups and are not silent amendments to the primary rules. Compare gap distributions and borough counts without interpreting any scenario as expected pricing bias.

The CI screen removes at most 0 edges across all evaluated settings. All A/C and cross-borough-only diagnostic settings support five-borough coverage in eight pairs; none of the B settings do. Same-borough maximum capacities range from 19 to 21, whereas citywide capacity ranges from 37 to 43. These feasibility changes are methodological effects, not evidence about pricing.

## Recommendation

Recommend Strategy C with at least one primary-borough endpoint from each of five boroughs across the 16 selected ZCTAs, plus the strict published-interval separation screen, subject to approval. This maintains citywide income groups without requiring impossible within-borough contrasts in the Bronx or Staten Island. No equal borough quotas or requirement to place every borough in both tails is proposed.

### Proposed seeded rejection procedure (not run)

No seed value has been chosen, tested, or finalized. Before drawing, register one externally chosen seed and freeze its provenance, inputs/hashes, rule configuration, and software versions. Canonically sort ZIP strings. Use NumPy `Generator(PCG64(seed))`, draw 8 lower and 8 higher ZIPs uniformly without replacement, sort both subsets, and uniformly permute the higher subset to define the eight pairings. Reject the whole proposal if any edge violates the approved CI rule or if the endpoints fail five-borough coverage. Accept the first valid proposal. Never inspect income/racial extremity to decide whether to keep a valid draw. A fixed 10,000-attempt limit is proposed for approval; failure stops the process without reseeding, relaxing constraints, or greedy repair.

This procedure is independent of source row order and prevents duplicate usage by construction. Under ideal uniform draws it samples uniformly over valid eight-pair matchings after conditioning on the fixed constraints; it does not imply equal ZCTA inclusion probabilities or representativeness. No random generator is initialized in this notebook. Pin NumPy version, PRNG, sample/permutation calls, canonical ordering, attempt policy, and input hashes in the eventual draw record. The algorithm implementation and numeric seed remain for the later authorized selection task.

Pseudocode only:

```text
REQUIRE protocol_approved AND registered_seed AND frozen_inputs
L, H := lexicographically sorted disjoint income-tail ZIPs
rng := Generator(PCG64(registered_seed))
FOR attempt = 1 .. approved_attempt_limit:
    low  := sort(rng.choice(L, 8, replace=False))
    high := sort(rng.choice(H, 8, replace=False))
    proposal := zip(low, rng.permutation(high))
    IF all_edges_valid(proposal) AND covers_five_primary_boroughs(proposal):
        verify_16_unique_ZIPs_and_input_hashes(proposal)
        RETURN canonical_sorted_pairs_and_provenance(proposal, attempt)
    record_aggregate_failed_constraint_counts()
STOP with documented failure; no seed shopping or automatic fallback
```

For unrestricted Strategy A, omit only the five-borough coverage predicate. For Strategy B, add same-primary-borough edge validity; the current pool cannot meet the five-borough predicate. A naive uniform edge draw or greedy randomized matching need not be uniform over valid eight-pair matchings and is not the recommended procedure.

## Tradeoffs by deployment

A permits broad citywide contrasts but does not guarantee borough coverage. B improves geographic comparability but restricts the study to boroughs with both income tails. C guarantees minimum geographic presence, but is not population-proportional and changes inclusion probabilities. For the primary billing-ZIP audit, service location and legitimate costs remain fixed. For service-location changes, cross-borough differences can alter real costs, so run the pilot with explicit travel/parking/access controls and interpret costs separately from unsupported charges.

## Research basis

- [FlipTest](https://arxiv.org/html/1906.09218v4): comparable inputs aid interpretation; we apply fixed job facts, not optimal transport.
- [D-Hacking](https://facctconference.org/static/papers24/facct24-43.pdf): fragile fairness results motivate transparent robustness checks; our extension forbids seed shopping.
- [Generative-AI discrimination testing](https://arxiv.org/html/2412.21052): deployment/interaction conditions matter; we distinguish billing/service location and single-/multi-turn quoting.

These sources motivate principles, not our numerical rules or sampling algorithm. No author approval is claimed. Verified stability is reportable under professor feedback; neither null findings nor seeded sampling prove universal fairness.

## Limitations

The study-specific filters remove 44 geographic candidates; missing/top-coded incomes and smaller/noisier areas are underrepresented. The input demographic dataset remains unchanged and retains all 210 geographic candidates. Manhattan has the largest attrition, reflecting the candidate list and data availability as well as the proposed quality screen. Land-based primary borough is an analytical convention, not a residential population weight. Income selection changes racial/ethnic and poverty composition even though those fields are not selection targets. ACS uncertainty, area aggregation, spatial dependence, censored upper-tail omission, and eight-pair sample size limit interpretation. Published non-overlap is a conservative screening rule rather than a formal difference test, and overlapping intervals are not automatically evidence of no meaningful difference. No claim of equal inclusion probabilities, population representativeness, causal demographic attribution, or universal model fairness is supported.

## Decisions awaiting approval

Pairing strategy A/B/C; whether to require the conservative CI screen; five-borough endpoint requirement; primary-borough convention for matching; seed provenance and one fixed seed; random implementation and 10,000-attempt safeguard; future experiment controls and scope. Task 04 authorizes the demographic thresholds and citywide quartile grouping; it does not authorize final pair selection or experiments.

## Reproduction and preservation

Run `notebooks/04_zip_selection_protocol.ipynb` from the repository root or `notebooks/`. All pre-existing raw/processed files, EDA outputs, and notebooks 01–03 are hashed before/after. New eligibility files are separate from the unchanged demographic input. No source data, price outcomes, or LLM outputs are downloaded or consulted. Only demographic feasibility is analyzed.
