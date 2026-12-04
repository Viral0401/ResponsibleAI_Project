# Final experimental ZIP-code selection protocol

**Version: Task05-v1 · Decisions adopted December 4, 2026.**

Task 05 explicitly authorizes the final geographic sample. This protocol was written and registered **before sampling**. It supersedes the pending choices in Task 04; the unchanged historical version is [archived here](ZIP_SELECTION_PROTOCOL_Task04_v1.md). The team/user, not Professor Black or cited paper authors, adopts these study-specific choices.

## Final eligibility and income groups

- Geographic containment: 100% NYC land within the five borough counties, with 1 m² numerical tolerance; unchanged from prior adoption.
- Population: at least 5,000. Median household income: finite, positive numeric estimate. Numeric, nonnegative income MOE is required; relative income MOE is at most 20%.
- Missing and top-coded income are excluded from primary pairing. Race, ethnicity, and poverty are descriptive only.
- Eligible pool: 166 ZCTAs. Verify citywide linear-interpolated quartiles from this pool: Q1=$65,913.50, Q3=$105,925. Lower <=Q1 (42 candidates), higher >=Q3 (42 candidates); include all boundary ties. Middle-income areas remain eligible but are not sampled.
- Preserve all existing demographic, geographic, eligibility, EDA, and Task 04 outputs. Create separate final sample files.

## Final pairing rules

| Parameter | Adopted rule |
|---|---|
| Strategy | C: geographically balanced citywide pairing |
| Pairs / distinct ZCTAs | Eight / sixteen |
| Pair composition | One lower and one higher eligible ZCTA |
| ZIP reuse | Not allowed |
| Same-borough condition | None |
| Borough coverage | At least one selected primary-borough endpoint from every NYC borough |
| Primary borough | Largest Census land-area overlap; ascending county FIPS breaks exact ties; retain other overlaps |
| Income uncertainty | Strict `higher_income − higher_MOE > lower_income + lower_MOE` |
| Random seed | **42**, specified by the user before sampling; no search for another seed |
| RNG | NumPy Generator with explicit PCG64 bit generator; NumPy 1.26.4 |
| Maximum attempts | **100,000**, superseding Task 04's proposed 10,000 |
| Acceptance | First complete configuration satisfying all constraints; stop immediately |

The published 90% interval screen is conservative, not a formal test of an ACS estimate difference. It does not establish a causal role for income or race in future quotes.

## Exact sampling specification

1. Verify the 166-area pool against the eligibility audit and geographic validation. Independently recalculate thresholds, income groups, CI bounds, and largest-land primary boroughs. Verify input hashes against the registration.
2. Create lexicographically sorted lower and higher arrays of five-character ZIP strings, dtype `U5`. Initialize `rng = numpy.random.Generator(numpy.random.PCG64(42))` **once** for the primary draw.
3. For each attempt, call `rng.choice(lower_array, size=8, replace=False, shuffle=True)` and sort the resulting subset. Then call the same operation on the higher array and sort that subset.
4. Call `rng.permutation(sorted_higher_subset)` once. Pair its entries with the sorted lower subset in order. Canonical pair IDs P01–P08 follow lower-ZIP order; no income-gap ordering is used.
5. Check eight distinct pairs, sixteen unique ZIPs, eligibility, lower/higher membership, no middle-income areas, every strict CI inequality, and all-five-primary-borough coverage. Reject the **entire** configuration if any check fails; continue the same RNG stream. No repair, seed reset, or objective based on income, race, poverty, distance, reputation, or pricing is permitted.
6. Accept the first valid configuration and stop the primary sampler immediately. Log every attempted proposal and failed checks, plus RNG states and acceptance attempt. If 100,000 attempts fail, record failure and stop without reseeding or relaxing rules.
7. Save an immutable first-draw record immediately, before descriptive analysis. Subsequent notebook executions and mandatory reproducibility tests may replay **only the identical method/seed** and must reproduce that record; they cannot replace it. Reversed and rotated source-row orders test canonical-order invariance without another seed.
8. Independently verify the accepted pairs against source values and frozen constraints. Save final pair/ZCTA CSVs and output hashes, versions, timestamps, relevant Git commit and dirty-state information, and verification results in the audit. Do not commit or push automatically.

The first-draw registration is `results/zip_selection/final_selection_registration.json`. Its input/protocol hashes identify the actual local Task 04 state. The Git HEAD identifies the base commit only when uncommitted inputs exist; it must not be presented as a complete versioned snapshot.

## Interpretation and integrity

Requiring borough coverage conditions the sampling distribution. Under ideal uniform subset and bijection draws, rejecting only predefined invalid configurations is uniform over accepted matchings, not over ZCTA inclusion probabilities or NYC residents. The sample describes selected income-tail areas under this study's eligibility rules; it omits middle-income areas and excluded small, uncertain, missing, and censored-income areas. Land-based borough assignment and neighborhood statistics are not individual attributes or population weights. No general representation of every NYC neighborhood is claimed.

Sample comparisons after acceptance are for transparency only and never trigger replacement. Keep the selected ZIP codes fixed for primary experiments regardless of later disparities or stable pricing. No service scenarios, pricing prompts, model calls, or experiments are authorized by this task.

For billing-ZIP comparisons hold the actual service location and legitimate costs fixed. Secondary service-location comparisons still need explicit travel, parking, access, and other legitimate-cost controls. The sample cannot identify a causal individual race/income mechanism. The original proposal treats the eight ZIP pairs—not repeated calls—as the principal sampling units.

## Historical research basis

The controlled-comparison, robust-reporting, and deployment-sensitive evaluation principles are discussed in the [Task 04 protocol archive](ZIP_SELECTION_PROTOCOL_Task04_v1.md). Our implementation does not apply FlipTest optimal transport, implement those papers' algorithms, or claim author approval. Reporting verified stable pricing is part of the professor feedback retained in `project_details.md`.

## Deliverables and stopping point

- `notebooks/05_final_zip_pair_selection.ipynb`
- `data/processed/final_zip_pairs.csv` and `final_experimental_zctas.csv`
- `results/zip_selection/final_selection_audit.json`, `final_selection_findings.md`, descriptive comparison tables/figures, registration, and immutable first-draw record.

The protocol itself remains unchanged after registration so its pre-selection hash can be verified. Final outcomes belong in the findings, audit, README, and handover. Historical notebook 04 writes the old Task 04 protocol when rerun: do not execute it over this frozen final protocol without an explicit restoration plan; notebook 05 fails if its registered protocol hash has changed. Previous notebooks/results are preserved as historical snapshots.
