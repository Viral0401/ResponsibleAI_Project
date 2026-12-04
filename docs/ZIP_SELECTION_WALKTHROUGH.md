# How we arrived at the eight experimental ZIP-code pairs

This is the team-facing explanation of the completed data preparation and selection process. The [final protocol](ZIP_SELECTION_PROTOCOL.md) specifies the exact method; the [selection findings](../results/zip_selection/final_selection_findings.md) describe the accepted sample. No LLM pricing outcomes were used in any step.

## 1. Start with the research question

We want to test whether changing a customer's billing ZIP changes an LLM-generated quote for an otherwise identical service job. Holding the actual service location and legitimate costs fixed makes billing ZIP a controlled experimental change. Professor Black also recommended a pilot varying service location independently, inspecting itemized charges, and keeping a follow-up breakdown in the original conversation.

We therefore need a documented set of contrasting neighborhood cues before collecting pricing outputs. Household income provides the main contrast. Race, ethnicity, and poverty describe the areas; they are not attributes we assign to individual customers, and they were not optimized during selection. Finding stable prices is a valid experimental outcome.

## 2. Collect the geographic and demographic inputs

We preserved six source datasets:

| Source | Role |
|---|---|
| NYC Open Data ZCTA file | Initial list of 221 geographic candidates |
| Census 2020 ZCTA-to-county relationship file | Check actual NYC land overlap and borough intersections |
| ACS B19013 | Median household income and its margin of error |
| ACS B01003 | Population and its margin of error |
| ACS B03002 | Race and Hispanic/Latino origin |
| ACS B17001 | Poverty counts and population for whom poverty status is determined |

The four ACS tables use the same 2020–2024 five-year vintage and nationwide ZCTA geography. We read identifiers as strings, removed the descriptive CSV header records, checked unique keys, and joined locally. Raw downloads were not edited. ZCTAs are Census approximations of postal ZIP delivery areas, not exact substitutes for USPS geography.

## 3. Establish the NYC geographic boundary: 221 → 210

The NYC-labeled candidate file was not itself a definitive eligibility list. We summed each ZCTA's land intersections with NYC's five county FIPS codes and divided by its published total land area, counted once. We used land rather than water, retained outside-county information, and checked that county intersections reconciled to total areas.

Of the 221 candidates, 210 had all their land in NYC, five crossed the NYC boundary, and six had no NYC land overlap. All candidates matched the Census file; there were no missing NYC land-overlap ZCTAs or water-only NYC candidates in the comparison.

We adopted **100% NYC land containment with a 1 m² numerical tolerance**. This is conservative and unambiguous. It excludes only one additional area compared with 95%: `10470`, which has approximately 98.08% NYC land coverage.

The [geographic validation CSV](../data/processed/nyc_zcta_geographic_validation.csv) keeps all 221 candidates with an eligibility flag. Nothing was silently deleted. Land shares must not be interpreted as population shares.

## 4. Clean the demographics and inspect their limitations

All four ACS tables matched all 210 geographically eligible ZCTAs. The [demographic dataset](../data/processed/nyc_zcta_demographics.csv) retains every one of those areas, together with raw symbols, parsing statuses, estimates, MOEs, and review flags.

We found 176 exact numeric income estimates, 30 unavailable estimates, and four top-coded incomes reported as `$250,000+`. A top-coded value gives a bound, not an exact $250,000 median; we preserved that distinction. There were also 27 zero-population areas with undefined composition and poverty rates.

The poverty denominator is B17001's poverty-status universe, not total population. Composition uses mutually exclusive non-Hispanic racial groups plus Hispanic/Latino of any race. We did not add overlapping nested categories or invent values for zero denominators.

The [EDA](../results/eda/eda_findings.md) compared population and income-uncertainty thresholds, borough representation, distributions, and correlations before any pricing experiment. Earlier broad uncertainty flags were diagnostic screens, not automatic exclusions.

## 5. Adopt demographic eligibility: 210 → 166

Task 04 adopted these study-specific primary-pairing rules after checking the EDA:

- Population at least **5,000**.
- A valid numeric median household income and numeric income MOE.
- Relative income MOE at most **20%**, calculated as `100 × MOE / income`.
- Exclude missing and top-coded income from primary pairing.
- Keep race, ethnicity, and poverty descriptive only.

These are our methodological choices, not official Census reliability standards. A population minimum of 1,000 gives the same 166-area pool when combined with the 20% MOE cap; 5,000 is the explicitly adopted rule, not a claim of an independently demonstrated precision benefit.

The sequential exclusions are 37 areas below the population cutoff, two additional areas without exact numeric income, and five additional areas above the MOE cap: **44 excluded from primary pairing, 166 eligible**. Independent failure reasons overlap, so their counts cannot simply be added.

All 210 rows and exclusion reasons remain in the [eligibility audit](../data/processed/nyc_zcta_eligibility.csv). The [eligible pool](../data/processed/nyc_zcta_eligible_pool.csv) contains all 166 qualifying areas, including the middle-income group.

## 6. Define income groups from those 166 areas

We recalculated citywide quartiles from the final eligible pool using linear interpolation, with percentile position `(n−1) × p` in sorted incomes. All ties at a boundary are included; no cutoff was adjusted to include a preferred ZIP.

| Group | Definition | Candidates |
|---|---|---:|
| Lower income | Income ≤ **$65,913.50** | 42 |
| Middle income | Between the two cutoffs | 82 |
| Higher income | Income ≥ **$105,925** | 42 |

The 82 middle-income areas remain eligible, but the primary experiment intentionally samples the two tails. We did not reuse the earlier quartiles from the 176 numeric-income observations before eligibility filtering.

## 7. Check which pairing designs are feasible

A possible pair joins one lower and one higher area. There are `42 × 42 = 1,764` citywide combinations. Each final ZIP may occur only once.

We also examined a conservative uncertainty screen:

```text
higher income − higher MOE > lower income + lower MOE
```

This requires non-overlap of published 90% income intervals. It is not a formal significance test for the difference between two ACS estimates. All 1,764 citywide candidate combinations pass in the adopted pool; the screen therefore removes no current edges.

We used graph matching and binary integer programming, rather than relying only on group counts:

| Strategy | Candidate combinations | Maximum disjoint pairs | Five-borough coverage in eight pairs |
|---|---:|---:|---|
| A: unrestricted citywide | 1,764 | 42 | Possible, not guaranteed |
| B: same primary borough | 316 | 21 | Not possible |
| C: citywide, requiring borough coverage | 1,764 local combinations | 42 | Verified feasible |

Primary borough means the largest Census land overlap, breaking an exact tie by ascending county FIPS and retaining other overlaps. It is not a population-weighted assignment.

Same-borough pairing cannot represent the Bronx or Staten Island under these citywide quartiles: the Bronx has no higher-tail candidates and Staten Island has no lower-tail candidates. Strategy C permits cross-borough pairs and requires at least one selected endpoint from each borough across the sixteen ZCTAs. It does not require equal borough quotas or both tails within every borough.

Task 04 reported 36 A/B/C robustness configurations plus 12 cross-borough-only diagnostics. Population and MOE alternatives changed pool sizes and matching capacities; the CI screen removed no edges in the evaluated configurations. None of those comparisons used prices or selected a preferred sample.

## 8. Freeze the method, then draw with seed 42

Task 05 explicitly adopted **Strategy C**, the strict interval screen, primary-borough convention, five-borough coverage, seed **42**, and a **100,000**-attempt limit. The protocol and [registration](../results/zip_selection/final_selection_registration.json) were saved before sampling. Seed 42 was supplied by the user as an arbitrary reproducibility choice, not discovered through a seed search.

The exact algorithm used NumPy 1.26.4 with `Generator(PCG64(42))`:

1. Sort both candidate lists as five-character ZIP strings.
2. Sample eight distinct lower-income ZIPs without replacement, then eight distinct higher-income ZIPs without replacement.
3. Sort both sampled subsets, randomly permute the higher subset, and pair it with the sorted lower subset.
4. Check all eligibility, group, uniqueness, CI-separation, and borough-coverage constraints.
5. Reject an entire invalid configuration and continue the same RNG stream; accept the **first** valid configuration and stop. No reseeding, manual repair, or gap optimization is allowed.

**Attempt 1 passed every check. There were no preceding rejections and no later valid configuration was considered.** Pair IDs follow lower-ZIP lexical order, not income-gap size. An immutable first-draw record was saved before sample descriptions were calculated.

## 9. The fixed experimental pairs

| Pair | Lower ZIP | Higher ZIP | Lower income | Higher income | Income difference |
|---|---|---|---:|---:|---:|
| P01 | 10030 | 10016 | $39,802 | $140,381 | $100,579 |
| P02 | 10457 | 10011 | $42,683 | $145,987 | $103,304 |
| P03 | 10473 | 10308 | $52,462 | $125,850 | $73,388 |
| P04 | 11206 | 10128 | $61,430 | $147,772 | $86,342 |
| P05 | 11208 | 10075 | $62,077 | $155,902 | $93,825 |
| P06 | 11223 | 11222 | $63,368 | $125,734 | $62,366 |
| P07 | 11239 | 11201 | $38,015 | $173,136 | $135,121 |
| P08 | 11691 | 10028 | $56,135 | $175,121 | $118,986 |

The sixteen areas cover Bronx 2, Brooklyn 6, Manhattan 6, Queens 1, and Staten Island 1. Three pairs are within a primary borough; five cross boroughs. All eight satisfy the strict interval screen. These differences were not maximized; the median selected income gap is $97,202.

## 10. Verify the draw and keep it fixed

The notebook and independent checks verify eight pairs, sixteen unique identifiers, correct income groups, source values, every eligibility condition, interval separation, and borough coverage. Replaying the same seed/configuration reproduces the full proposal trace and RNG state, including when input rows are reversed or rotated. These are verification replays of the accepted result, not attempts to find another sample.

The [audit](../results/zip_selection/final_selection_audit.json) records the configuration, protocol/input/output hashes, versions, timestamps, accepted configuration, attempt trace, validation results, and Git base/dirty state. Task 04 files were uncommitted at selection time, so the recorded base commit alone was not the full input snapshot. Those historical audit records remain unchanged when we subsequently commit and share the work.

Use [final_zip_pairs.csv](../data/processed/final_zip_pairs.csv) and [final_experimental_zctas.csv](../data/processed/final_experimental_zctas.csv) for the primary experiments. **Do not replace ZIPs because subsequent model prices are stable or disparate.**

## What this sample can—and cannot—tell us

This is an exploratory controlled audit of eight selected income-contrasting pairs under specified models, services, and prompts. Borough coverage changes inclusion probabilities; a seeded draw does not make the sample representative of every NYC neighborhood, residents, or individual demographic groups. Middle-income areas and areas failing our eligibility rules are outside the primary sample. Correlated neighborhood characteristics prevent attributing a future ZIP effect specifically to individual race or income. Repeated model calls measure model variability but do not create more independent geographic pairs.

For billing-ZIP comparisons, hold the actual service location and legitimate costs fixed. Secondary service-location experiments still need explicit real-cost controls. Service scenarios, final pricing prompts, pilot collection, and pricing analysis have not started. The next work should define those experimental inputs while preserving these fixed ZIPs.

## Where to inspect the implementation

- [Notebook 01: geographic validation](../notebooks/01_geographic_validation.ipynb)
- [Notebook 02: demographic preprocessing](../notebooks/02_demographic_preprocessing.ipynb)
- [Notebook 03: EDA](../notebooks/03_exploratory_data_analysis.ipynb)
- [Notebook 04: eligibility and pairing protocol](../notebooks/04_zip_selection_protocol.ipynb)
- [Notebook 05: final registered selection](../notebooks/05_final_zip_pair_selection.ipynb)
- [Final findings and sample comparisons](../results/zip_selection/final_selection_findings.md)

Review the saved outputs directly. Historical notebook 04 writes its Task 04 protocol when rerun; do not overwrite the registered final protocol. Notebook 05 verifies the frozen input/protocol hashes and original draw record before a reproduction run.
