# Synthetic statistical validation results

**Synthetic only; no actual model quotes or real-model power estimates.** Fixed seed10112026. All 12 computational checks passed.

## Fixed-panel scenarios

| Scenario | Target gap $ | Full-grid estimate $ | Partial-support diagnostic $ | Empty side cells | Missing fraction |
|---|---:|---:|---:|---:|---:|
| no_systematic_gap | 0.000 | -0.582 | -0.582 | 0 | 0.000 |
| consistent_small_gap | 2.000 | 2.363 | 2.363 | 0 | 0.000 |
| consistent_large_gap | 20.000 | 20.510 | 20.510 | 0 | 0.000 |
| mixed_direction | 0.000 | 0.068 | 0.068 | 0 | 0.000 |
| one_extreme_pair | 10.000 | 10.114 | 10.114 | 0 | 0.000 |
| high_within_variability | 2.000 | 2.316 | 2.316 | 0 | 0.000 |
| low_within_variability | 2.000 | 1.958 | 1.958 | 0 | 0.000 |
| random_missing | 2.000 | 2.133 | 2.133 | 0 | 0.102 |
| differential_missing | 0.000 | Unavailable | -6.090 | 15 | 0.205 |
| zero_differences | 0.000 | 0.000 | 0.000 | 0 | 0.000 |
| different_costs_10pct | 13.168 | 13.417 | 13.417 | 0 | 0.000 |

A partial-support summary has altered support/weights and cannot replace a missing full-panel estimate. Differential missingness deliberately censors higher H prices in a zero-gap generator.

## Repeats and geographic coverage

| Synthetic pairs | Repeats/side | Conditional panel RMSE $ | Population estimate SD $ | Heterogeneity floor $ | t rejection fraction (MC SE) |
|---|---:|---:|---:|---:|---:|
| 8 | 3 | 4.278 | 6.022 | 4.243 | 0.048 (0.005) |
| 8 | 12 | 2.161 | 4.768 | 4.243 | 0.045 (0.005) |
| 8 | 48 | 1.051 | 4.400 | 4.243 | 0.046 (0.005) |
| 32 | 3 | 2.123 | 3.014 | 2.121 | 0.046 (0.005) |
| 32 | 12 | 1.078 | 2.384 | 2.121 | 0.054 (0.005) |
| 32 | 48 | 0.545 | 2.206 | 2.121 | 0.051 (0.005) |

Under an intentionally dependent-pair generator, naive t rejection was 0.763 (MC SE 0.010); exact computation does not establish valid independence.

Linked synthetic A/C revision SE=0.0956; incorrectly independent SE=0.8874.

Sign p:8/8=.0078125;7/8=.0703125. Signed-rank examples:7 positives/smallest negative=.015625;6 positives/two smallest negatives=.0390625. Eight-test Holm minimum adjustment=.0625.

Dollar versus normalization example: equal-job dollar gap0, cost-normalized2.5 percentage points. A synthetic nonzero mean can also be equivalent within an explicitly illustrative $1 margin; that margin is not adopted.

![Synthetic validation figure](synthetic_validation.png)

Reproduce by executing notebook07 from root or notebooks/. Detailed generators, seeds, versions and checks are in the notebook and JSON. Normal errors/independent blocks are assumptions; no real-model precision or false-positive guarantee follows.
