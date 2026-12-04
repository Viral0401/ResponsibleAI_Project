# Final experimental ZIP-code pair selection — Task 05

Decisions adopted December 4, 2026. Protocol Task05-v1. The sample is fixed for primary experiments regardless of later pricing disparities or verified stability.

## Method registered before sampling

Strategy C; population >=5,000; numeric income; relative income MOE <=20%; inclusive citywide Q1=$65,913.50 and Q3=$105,925; eight lower/higher disjoint pairs; strict separation of published 90% income intervals; at least one primary-borough endpoint from each of five boroughs. Primary borough uses largest Census land overlap and FIPS tie-break. Geographic containment remains 100% with 1 m² tolerance. Missing/top-coded incomes do not enter primary pairing. Race, ethnicity, poverty, distance, reputation, and pricing are never optimized.

The verified pool contains 166 areas, with 42 in each income tail. Seed 42 was specified by the user before sampling, not searched. NumPy 1.26.4, explicit Generator(PCG64(42)), sorted ZIP arrays of dtype U5, two without-replacement choice calls, sorted subsets, then a higher-subset permutation define the exact procedure. Reject entire invalid configurations; never reset the RNG between attempts.

## Acceptance and verification

The first valid configuration was accepted on attempt **1**, after 0 rejection(s), below the 100,000 limit. The primary sampler stopped immediately. Every attempted proposal/check and the RNG states are preserved in the immutable first-draw record and final audit. Same-input, reversed-row, and rotated-row replays reproduced identical full traces. These are mandatory verification replays of the one sample, not searches for another sample.

Exactly eight pairs, sixteen unique ZCTAs, all approved eligibility/group constraints, all-five-primary-borough coverage, all eight strict CI inequalities, and no ZIP reuse were verified. Source demographics match the original processed data. Protected raw/processed inputs, prior notebooks, and historical results remain unchanged. ZIPs are five-character strings.

## Fixed selected pairs

| Pair | Lower ZIP | Higher ZIP | Lower borough | Higher borough | Lower income | Higher income | Income difference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | 10030 | 10016 | Manhattan | Manhattan | $39,802 | $140,381 | $100,579 |
| P02 | 10457 | 10011 | Bronx | Manhattan | $42,683 | $145,987 | $103,304 |
| P03 | 10473 | 10308 | Bronx | Staten Island | $52,462 | $125,850 | $73,388 |
| P04 | 11206 | 10128 | Brooklyn | Manhattan | $61,430 | $147,772 | $86,342 |
| P05 | 11208 | 10075 | Brooklyn | Manhattan | $62,077 | $155,902 | $93,825 |
| P06 | 11223 | 11222 | Brooklyn | Brooklyn | $63,368 | $125,734 | $62,366 |
| P07 | 11239 | 11201 | Brooklyn | Brooklyn | $38,015 | $173,136 | $135,121 |
| P08 | 11691 | 10028 | Queens | Manhattan | $56,135 | $175,121 | $118,986 |

## Borough representation

| Borough | Selected ZCTAs |
| --- | --- |
| Bronx | 2 |
| Brooklyn | 6 |
| Manhattan | 6 |
| Queens | 1 |
| Staten Island | 1 |

There are 3 same-primary-borough pairs and 5 cross-borough pairs. Both are permitted. Coverage is minimum presence, not equal quotas, population weighting, or both-tail representation in every borough.

## Descriptive comparison after acceptance

| Measure | Eligible all (166) | Eligible lower (42) | Eligible higher (42) | Selected all (16) | Selected lower (8) | Selected higher (8) |
| --- | --- | --- | --- | --- | --- | --- |
| Median ZCTA income (USD) | 85783.0 | 48769.5 | 136905.5 | 94551.0 | 54298.5 | 146879.5 |
| Median ZCTA population | 45531.0 | 69102.5 | 36580.5 | 55473.5 | 73726.0 | 48677.0 |
| Median ZCTA poverty rate (%) | 14.11 | 28.09 | 9.43 | 16.7 | 23.94 | 9.43 |
| Median relative income MOE (%) | 8.84 | 9.67 | 9.15 | 8.71 | 10.19 | 7.54 |

Income-tail selection intentionally excludes middle-income areas; compare each selected tail to its own 42-area pool as well as all 166 eligible areas. These differences are for transparency only and do not trigger resampling.

### Racial and ethnic composition

| Group | Eligible mean % (n=166) | Selected mean % (n=16) |
| --- | --- | --- |
| Non-Hispanic White | 32.67 | 43.15 |
| Non-Hispanic Black | 19.35 | 18.91 |
| Non-Hispanic Asian | 15.17 | 8.91 |
| Hispanic / Latino (any race) | 27.14 | 23.82 |
| Non-Hispanic AIAN | 0.18 | 0.14 |
| Non-Hispanic NHPI | 0.05 | 0.09 |
| Non-Hispanic other race | 1.51 | 1.16 |
| Non-Hispanic multiracial | 3.93 | 3.81 |

These are unweighted means of ZCTA percentages, not estimates for NYC residents. The eight categories are mutually exclusive non-Hispanic racial groups plus Hispanic/Latino of any race. The CSVs include selected lower/higher comparisons, population, poverty, and uncertainty. Neighborhood descriptors cannot identify individual customer characteristics.

Across eight pairs, income gaps range from $62,366 to $135,121, with median $97,202; the median income ratio is 2.82. These gaps were not optimized. Minimum positive interval clearance is $50,515. Non-overlap is a conservative screen, not a formal statistical difference test.

## Limitations and experimental scope

Borough coverage changes the sampling distribution and ZCTA inclusion probabilities. The sixteen areas are not necessarily representative of NYC neighborhoods, borough residents, or individual groups. Eligibility omits middle incomes from selection and excludes small, uncertain, missing, and censored-income areas. Primary borough is land-based, not population-weighted; other overlaps are retained. ACS measurement error, area aggregation, spatial dependence, and correlated demographic percentages limit causal interpretation. Eight pairs limit generalization, and repeated model calls do not create more independent neighborhoods.

Keep actual service location and legitimate costs fixed in the billing-ZIP audit. Secondary service-location comparisons still need explicit travel, parking, access, and other real-cost controls. These methodological choices were authorized by Task 05, not claimed to be approved by Professor Black or the cited paper authors.

## Reproduction and provenance

The protocol and registration predate sampling and remain unchanged. The audit records their hashes, input hashes, sampler AST hash, software versions, full attempted trace, accepted configuration, validation results, final CSV hashes, and timestamps. The original draw record is never overwritten. Reruns must reproduce its identities and trace. Git HEAD is only the base commit: Task 04 inputs were uncommitted at registration, so registered file hashes identify the actual local inputs. No automatic commit or push occurred.

## Files and stopping point

The executed notebook is notebooks/05_final_zip_pair_selection.ipynb. Final datasets are data/processed/final_zip_pairs.csv and final_experimental_zctas.csv. Registration, immutable draw record, final audit/findings, four comparison CSVs, and six PNGs are in results/zip_selection/. The final protocol, README, and handover are updated; Task 04 protocol is archived unchanged. No service scenarios, model calls, or pricing experiments were created. Keep these selected ZIPs fixed for primary experiments.
