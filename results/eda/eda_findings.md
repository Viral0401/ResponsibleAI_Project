# NYC ZCTA demographic EDA findings

Date: December 2, 2026. Recommendations only; no demographic eligibility rule or ZIP pair has been selected.

## What was analyzed

The protected processed dataset contains 210 geographically eligible ZCTAs and 298 columns. Its identifiers match the adopted geographic validation pool exactly. All 210 areas remain in the input dataset. Borough labels use largest land overlap, with ties resolved by county FIPS and all overlaps retained. Borough statistics below summarize ZCTAs without population weighting; they are not official borough estimates.

## Data quality

| Measure | Count |
| --- | --- |
| zctas | 210 |
| exact_numeric_income | 176 |
| missing_income | 30 |
| topcoded_income | 4 |
| population_zero | 27 |
| undefined_poverty | 27 |
| undefined_race_composition | 27 |

All four ACS source tables matched all 210 areas. No duplicate identifiers or rows were found; defined demographic percentages are within 0–100%. Top-coded income is a lower bound, never an exact $250,000. Some zero-population and very small-universe areas have undefined or extreme rates. Counts in the summary tables use available observations, not invented values. The any-high-uncertainty flag often reflects a small demographic category; it does not mean the whole ZCTA is unusable.

## Income

| n | missing_n | min | q25 | median | q75 | max | mean | std_sample | iqr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 176 | 34 | 24086.0 | 66773.5 | 88016.0 | 111793.0 | 233636.0 | 93870.18 | 39697.31 | 45019.5 |

The numeric-income table omits four censored and 30 unavailable estimates. It describes available ZCTA medians rather than household-level income in NYC. Income plots, including the borough distributions and uncertainty scatterplot, are saved beside this report.

## Population thresholds

| population_rule | remaining_zctas | excluded_zctas | numeric_income_n |
| --- | --- | --- | --- |
| >0 | 183 | 27 | 176 |
| >=500 | 181 | 29 | 176 |
| >=1000 | 180 | 30 | 176 |
| >=2000 | 179 | 31 | 175 |
| >=5000 | 173 | 37 | 171 |
| >=10000 | 165 | 45 | 165 |

The full population-threshold CSV includes borough counts and income ranges/quartiles. Removals by borough:

| borough | original_n | removed_at_0 | removed_at_500 | removed_at_1000 | removed_at_2000 | removed_at_5000 | removed_at_10000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bronx | 24 | 0 | 0 | 0 | 0 | 1 | 1 |
| Brooklyn | 38 | 0 | 0 | 0 | 0 | 0 | 0 |
| Manhattan | 69 | 22 | 24 | 24 | 25 | 27 | 33 |
| Queens | 66 | 4 | 4 | 5 | 5 | 8 | 10 |
| Staten Island | 13 | 1 | 1 | 1 | 1 | 1 | 1 |

These cutoffs disproportionately remove Manhattan candidate units in the current list; zero/small populations may reflect special-purpose or small geographic units, but this EDA has no land-use dataset to establish that. Higher cutoffs can also remove genuinely residential small areas.

## Income reliability

| maximum_relative_moe_pct | baseline_numeric_positive_population_n | remaining_zctas | excluded_from_baseline_n |
| --- | --- | --- | --- |
| 10 | 176 | 106 | 70 |
| 15 | 176 | 146 | 30 |
| 20 | 176 | 166 | 10 |
| 25 | 176 | 170 | 6 |
| 30 | 176 | 172 | 4 |
| 40 | 176 | 173 | 3 |

Relative income MOE is MOE divided by income, multiplied by 100. All 176 numeric incomes here have positive population and numeric MOEs. Highly uncertain areas (>30% relative MOE):

| zip_code | primary_borough | median_household_income | income_moe | income_relative_moe_pct |
| --- | --- | --- | --- | --- |
| 10162 | Manhattan | 114139.0 | 101432.0 | 88.87 |
| 11005 | Queens | 89931.0 | 39675.0 | 44.12 |
| 10464 | Bronx | 103125.0 | 43009.0 | 41.71 |
| 10280 | Manhattan | 206299.0 | 72721.0 | 35.25 |

The income-reliability CSV gives 90% estimate ± MOE intervals. Missing/censored estimates do not get intervals. Overlapping individual intervals do not by themselves rule out a statistically meaningful difference; evaluate the uncertainty of a future difference, with any independence/covariance assumptions explicit.

## Borough differences

| borough | zctas | numeric_income_n | income_median_of_zcta_medians | median_zcta_population | median_zcta_poverty_rate | high_income_uncertainty_above_30_pct_n |
| --- | --- | --- | --- | --- | --- | --- |
| Bronx | 24 | 24 | 44458.0 | 61703.5 | 28.63 | 1 |
| Brooklyn | 38 | 38 | 82564.5 | 71523.0 | 18.37 | 0 |
| Manhattan | 69 | 42 | 133278.5 | 15297.0 | 12.31 | 2 |
| Queens | 66 | 60 | 90043.5 | 32532.5 | 11.12 | 1 |
| Staten Island | 13 | 12 | 100739.5 | 34885.0 | 11.07 | 0 |

Manhattan has the highest median of available ZCTA income medians and the Bronx the lowest; compare these alongside their different missing and censored counts. The borough CSV includes all eight composition medians and their observation counts. Multi-borough ZCTAs:

| zip_code | primary_borough | primary_borough_land_pct | all_overlapping_boroughs | land_overlapping_boroughs | multiple_land_boroughs | primary_borough_tie |
| --- | --- | --- | --- | --- | --- | --- |
| 10463 | Bronx | 95.75 | Bronx; Manhattan | Bronx; Manhattan | True | False |
| 11370 | Queens | 58.04 | Bronx; Queens | Bronx; Queens | True | False |
| 11416 | Queens | 99.62 | Brooklyn; Queens | Brooklyn; Queens | True | False |
| 11417 | Queens | 99.8 | Brooklyn; Queens | Brooklyn; Queens | True | False |

## Poverty, composition, and relationships

Poverty is defined for 183 areas (median 13.85%) and undefined for 27. Its denominator is B17001 poverty universe, not total population. Approximate MOEs are in percentage points. Composition uses seven non-Hispanic racial groups plus Hispanic/Latino of any race, without double-counting nested categories.

- Household income versus poverty rate: Pearson -0.704 (n=176); Spearman -0.800 (n=176).

- Household income versus non-Hispanic White share: Pearson 0.659 (n=176); Spearman 0.678 (n=176).

- Household income versus non-Hispanic Black share: Pearson -0.372 (n=176); Spearman -0.462 (n=176).

- Household income versus non-Hispanic Asian share: Pearson 0.147 (n=176); Spearman 0.300 (n=176).

- Household income versus Hispanic/Latino share: Pearson -0.603 (n=176); Spearman -0.664 (n=176).

- Population versus relative income uncertainty: Pearson -0.501 (n=176); Spearman -0.600 (n=176).

These correlations describe areas, not people or causes. Percentages are mathematically related because they sum to a total. Pairwise n values differ and are exported with both Pearson and Spearman results. Correlations are conditional on numeric income availability and do not account for spatial dependence or ACS measurement error. A future ZIP effect cannot be attributed specifically to race or income from this EDA.

## Eligibility sensitivity and feasibility

The full sensitivity table has 84 hypothetical scenarios. Numeric-only income and numeric-or-top-coded-review policies are compared across population and MOE settings. Under an MOE cap, top-coded incomes cannot pass because no numeric MOE is available. Quartiles are recomputed within each numeric pool; no missing or censored income is imputed.

Advisory scenario only: numeric income, population >=5,000, relative income MOE <=20%.

| Measure | Value |
| --- | --- |
| Candidates | 166.0 |
| Numeric income Q1 (USD) | 65913.5 |
| Numeric income Q3 (USD) | 105925.0 |
| Lower-income candidates | 42.0 |
| Higher-income candidates | 42.0 |
| Count-only pair capacity | 42.0 |
| Same-borough count-only capacity | 21.0 |

Citywide quartile groups by primary borough:

| borough | lower_n | higher_numeric_n | higher_topcoded_n | higher_n | same_borough_pair_capacity |
| --- | --- | --- | --- | --- | --- |
| Bronx | 17 | 0 | 0 | 0 | 0 |
| Brooklyn | 12 | 8 | 0 | 8 | 8 |
| Manhattan | 10 | 19 | 0 | 19 | 10 |
| Queens | 3 | 10 | 0 | 10 | 3 |
| Staten Island | 0 | 5 | 0 | 5 | 0 |

Count-only capacity exceeds eight distinct pairs overall and within boroughs, but Bronx and Staten Island lack both citywide income tails under this scenario. If representation from all five boroughs is a requirement, global quartiles plus strict same-borough matching needs revision. Within-borough quartiles are an alternative in the separate comparison table; they change the estimand. No actual pairs have been selected, and capacity does not guarantee any future distance or pair-precision requirements.

## Recommendations for team review

1. Population: consider >=5,000 as a simple residential-scale screening starting point, with >=1,000 as a less restrictive alternative. Population alone leaves 173 versus 180 areas. In these data the combined numeric-income / <=20% MOE pool is identical (166 areas) under both cutoffs, so 5,000 adds no independent precision benefit to that combined pool. Population is not proof of residential status, and the cutoff is optional.

2. Income uncertainty: consider <=20% relative MOE as the starting proposal (166 areas with population >=5,000), compared with <=15% (146 areas, more precise) and <=25% (169 areas, more inclusive), each with population >=5,000. This balances usable estimates and representation; it is not a Census quality standard, and no threshold guarantees correct high/low labels. Review pairwise difference uncertainty later rather than using CI non-overlap as a required test.

3. Missing and censored income: exclude missing income from income-based pairing only if the team adopts that rule; retain it in descriptive reporting. Prefer exact numeric estimates for the first pairing protocol, while keeping top-coded areas in a separate upper-tail sensitivity analysis. Top-coding identifies a lower bound but lacks a numeric MOE here; do not substitute $250,000 or impute precision.

4. Income groups: use pool-specific Q1/Q3 as a transparent starting point, not a finalized definition. Under the advisory scenario Q1=$65,914 and Q3=$105,925. Freeze cutpoints after agreeing the pool; document ties and check that pairwise gaps remain economically and statistically interpretable.

5. Same-borough matching: feasible overall (count-only capacity 21), but global quartiles do not supply both tails in every borough. Use it as a comparability option rather than assume it guarantees five-borough coverage. Within-borough quartiles are an alternative if the goal is relative neighborhood standing, but they change the meaning of high and low income and must be approved.

6. Race, ethnicity, and poverty: keep these descriptive for now. Their associations with income and the compositional dependence among percentages prevent independent mechanism claims. Do not impose a blanket any-demographic-uncertainty exclusion; rare categories can be noisy even when income is useful.

7. Eight non-overlapping pairs: sufficient group counts exist (42 lower and 42 higher), including within-borough capacity above eight. This remains a feasibility bound until the team approves matching, geographic representation, and uncertainty criteria. No pairs or shortlist are produced.

## Decisions awaiting approval

Minimum population; maximum relative income MOE; missing/censored income treatment for pairing; citywide versus within-borough quartiles and cutpoint-freezing rule; borough representation and matching requirements; treatment of multi-borough candidates; pair-level uncertainty checks. The adopted geographic rule remains unchanged. No pricing outcomes exist, and demographic rules must not be chosen to manufacture disparities.

## Files and verification

The notebook is `notebooks/03_exploratory_data_analysis.ipynb`. All summary CSVs, supporting diagnostic tables, visualizations, and this report are in `results/eda/`. The execution audit records SHA-256 checks for all existing raw and processed files and the first two notebooks. Every protected input is verified unchanged before completion. No demographic candidate list, ZIP pairs, scenarios, external data, or model outputs were created.
