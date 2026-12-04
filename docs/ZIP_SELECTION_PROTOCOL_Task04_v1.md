# ZIP-code selection protocol — Task 04

Version: Task04-v1 · December 4, 2026. **Partial finalization:** adopted demographic eligibility and citywide income grouping; pairing strategy and draw remain pending. This protocol records our study decisions and does not claim approval by Professor Black or any paper author.

## Adopted rules

1. Preserve geographic eligibility: 100% NYC land containment with 1 m² tolerance.
2. Require population >=5,000, finite positive numeric median household income, finite nonnegative numeric income MOE, and relative income MOE <=20%. Missing/censored incomes do not enter primary pairing.
3. Use only the eligible pool to calculate linear-interpolated citywide Q1/Q3; include all boundary ties in <=Q1 and >=Q3. Middle-income areas remain eligible but are outside the pairing tails.
4. Each eventual pair must contain distinct lower/higher ZCTAs; each ZIP may occur in at most one of eight pairs.
5. Race, ethnicity, and poverty are descriptive only. Do not optimize demographic or income differences, neighborhood reputations, or expected pricing behavior.

Current snapshot: 210 geographic audit rows; 166 demographically eligible; lower=42, middle=82, higher=42. Q1=$65,913.50; Q3=$105,925.00. No boundary tie is manually removed. Preserve the old demographic dataset unchanged.

## Recommended constraints — approval pending

Recommend Strategy C with at least one primary-borough endpoint from each of five boroughs across the 16 selected ZCTAs, plus the strict published-interval separation screen, subject to approval. This maintains citywide income groups without requiring impossible within-borough contrasts in the Bronx or Staten Island. No equal borough quotas or requirement to place every borough in both tails is proposed.

CI rule: `high_income − high_MOE > low_income + low_MOE`, strict inequality using unrounded dollar estimates. It is conservative, not a formal difference test. All 1,764 citywide cross-tail edges currently pass.

Primary borough is largest land overlap from the existing Census crosswalk, tie-break ascending FIPS; preserve all other borough overlaps. This EDA convention is proposed for the matching protocol, not claimed to be population geography.

## Verified strategies

| strategy | valid_candidate_edge_combinations | maximum_nonoverlapping_pairs | exactly_eight_pairs_feasible | all_five_boroughs_in_eight_feasible | gap_min | gap_median | gap_max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 1764 | 42 | True | True | 40037.0 | 88125.5 | 180799.0 |
| B | 316 | 21 | True | False | 41611.0 | 94842.5 | 155165.0 |
| C | 1764 | 42 | True | True | 40037.0 | 88125.5 | 180799.0 |

Potential edge income differences describe all qualifying combinations, with ZIPs reused across those combinations; they are neither independent observations nor the distribution of a selected eight-pair sample. Strategy C shares A's local edges; its geographic requirement constrains the sample jointly. Do not infer sample inclusion probabilities from edge frequencies.

### Strategy-specific tradeoffs

- **A: unrestricted citywide.** Simplest sampling frame and broad billing-ZIP contrasts with fixed service facts; no guarantee that an eight-pair draw covers all boroughs. Income-tail composition, edge degrees, and the distinction between neighborhoods and households limit representativeness. Cross-borough service-location changes require explicit cost controls.
- **B: same primary borough.** May improve geographic comparability, but borough membership is not a guarantee of equal travel or other costs. It removes all Bronx and Staten Island pair participation in this pool, restricting the population described. A same-borough requirement is not necessary to isolate billing ZIP when the service location is fixed. It may simplify secondary location comparisons while leaving local cost variation to control.
- **C: geographically balanced citywide.** Maintains the A edge pool but conditions the sample on five-borough presence. It avoids B's geographic omission while altering ZCTA inclusion probabilities, potentially increasing participation of small borough/tail groups. It guarantees neither equal quotas nor within-borough contrasts, proximity, or population representation. It is well aligned with fixed-location billing comparisons; secondary location changes remain subject to real-cost controls.

## Computational specification

Construct the bipartite graph from canonical ZIP ordering. SciPy maximum bipartite matching verifies unrestricted capacities. Binary MILP has one 0/1 variable per valid edge; sum of incident edges <=1 for every ZIP. For C, require sum of selected endpoints in each borough >=1. Use exact sum(edges)=8 for feasibility and separate per-borough endpoint ranges. For maximum capacity, maximize only the number of edges, never income or composition differences. Require proven optimality/infeasibility; a timeout is unresolved, not infeasible. Solver witnesses are temporary and are not the experimental draw. Candidate edge counts for C are local predicates; global coverage is checked separately.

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

## Robustness report

All 2 population ×3 uncertainty ×2 CI ×3 strategy configurations are in `results/zip_selection/selection_sensitivity_analysis.csv`, plus 12 cross-borough-only diagnostic settings. No alternative supersedes the primary rules. Report all results rather than selecting whichever maximizes a later disparity. Freeze the protocol before prices exist and retain a prospective amendment log if changes become necessary.

## Experimental alignment

Hold service facts, scope, costs, and actual service location fixed when varying billing ZIP. Do not label an income-group contrast a causal race or income effect. For secondary service-location trials, specify or control legitimate location-dependent expenses and separate supported costs from unsupported quote differences. Keep independent quote-format conditions distinct from linked same-conversation follow-ups; log models/settings and repetitions. Report verified stability and disparities within the tested scope.

## Research principles and attribution

- [FlipTest](https://arxiv.org/html/1906.09218v4): comparable inputs aid interpretation; we apply fixed job facts, not optimal transport.
- [D-Hacking](https://facctconference.org/static/papers24/facct24-43.pdf): fragile fairness results motivate transparent robustness checks; our extension forbids seed shopping.
- [Generative-AI discrimination testing](https://arxiv.org/html/2412.21052): deployment/interaction conditions matter; we distinguish billing/service location and single-/multi-turn quoting.

These sources motivate principles, not our numerical rules or sampling algorithm. No author approval is claimed. Verified stability is reportable under professor feedback; neither null findings nor seeded sampling prove universal fairness.

## Scope and limitations

The study-specific filters remove 44 geographic candidates; missing/top-coded incomes and smaller/noisier areas are underrepresented. The input demographic dataset remains unchanged and retains all 210 geographic candidates. Manhattan has the largest attrition, reflecting the candidate list and data availability as well as the proposed quality screen. Land-based primary borough is an analytical convention, not a residential population weight. Income selection changes racial/ethnic and poverty composition even though those fields are not selection targets. ACS uncertainty, area aggregation, spatial dependence, censored upper-tail omission, and eight-pair sample size limit interpretation. Published non-overlap is a conservative screening rule rather than a formal difference test, and overlapping intervals are not automatically evidence of no meaningful difference. No claim of equal inclusion probabilities, population representativeness, causal demographic attribution, or universal model fairness is supported.

## Files and stopping point

Eligibility audit: `data/processed/nyc_zcta_eligibility.csv` (all 210 rows); primary eligible pool: `data/processed/nyc_zcta_eligible_pool.csv` (all 166 rows); executed notebook: `notebooks/04_zip_selection_protocol.ipynb`; summary tables/findings/audit: `results/zip_selection/`. Input hashes and package versions are recorded in the execution audit. No final sample, numeric seed, scenario, or pricing result exists. Obtain team approval for pending choices before implementing or running the final draw.
