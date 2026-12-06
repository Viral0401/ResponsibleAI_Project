# Three-model fixed-panel analysis

Frozen run source: `a3b27500080b515c57e555e71e63ec8ad11daf2b`. Offline computation only; overall study exploratory.

## Primary and key secondary references

Positive = higher-income billing ZIP quoted more. Equal weights for eight pairs, three models, six jobs and three wordings. Geographic n=8.
Intervals and t tests below use a hypothetical independent approximately normal pair-effects working model; they do not establish NYC-wide inference.

| Family / contrast | Gap USD | 95% pair reference interval | Raw p | Holm p (five F1 slots) |
|---|---:|---|---:|---:|
| F0 pooled_A | 2.2427 | [0.5557, 3.9298] | 0.0163 | Not in F1 |
| F1 google_A | 3.9635 | [-0.1588, 8.0859] | 0.0572 | 0.2287 |
| F1 openai_A | 2.1737 | [0.5697, 3.7777] | 0.0150 | 0.0749 |
| F1 anthropic_A | 0.5910 | [-2.2134, 3.3953] | 0.6335 | 1.0000 |
| F1 pooled_B_minus_A | 0.0024 | [-2.8305, 2.8354] | 0.9984 | 1.0000 |
| F1 pooled_C_minus_A_within_chain | -1.157e-05 | [-3.894e-05, 1.579e-05] | 0.3506 | 1.0000 |

Pooled A cost-normalized mean: 1.5435 percentage points of stipulated job cost (average cell-level 100*d/C, not the ratio of two pooled averages).
No F1 comparison has Holm-adjusted p below .05. The pooled B−A effect is essentially zero; that concerns disparity, not the overall price level. The C−A reference comes from one one-cent revision and is near-degenerate; do not treat it as evidence of equivalence.

## Exact reference sensitivities (F2)

Pooled A: signs 7 positive, 1 negative, 0 zero; sign p=0.0703; signed-rank p=0.0156; mean sign-flip p=0.0156.
These address different nulls. Inclusive exact enumeration handles ties/zeros; no selecting the smallest p or claiming assignment randomization.

## Conditional generation precision

Two constructed full-panel cycles (B=2, df=1), under independence/stationarity assumptions. These intervals describe repeated generation for fixed inputs, NOT geographic generalization. Models were collected in different time windows.

| Configuration | A estimate USD | 95% conditional approximation |
|---|---:|---|
| Gemini | 3.9635 | [-6.5844, 14.5115] |
| OpenAI | 2.1737 | [-23.0428, 27.3902] |
| Claude | 0.5910 | [-12.6305, 13.8125] |
| Equal-model pooled | 2.2427 | [-5.2716, 9.7570] |

Do not compare a pair-reference half-width to the pilot within-pair repeat-precision target. Two cycles provide weak variance information; no all-cell $2.50 precision claim is established.

## Geography and robustness

- same_borough: n=3, pooled A mean $1.4307.
- cross_borough: n=5, pooled A mean $2.7299.
- Pooled A leave-one-pair-out means: $1.7474 to $2.6219. No pair removed from the primary result.
- All billing A/B/C prices are eligible and strict-format. Strict-only results therefore coincide. Median-within-cell also coincides because each billing cell has two observations; this is not strong outlier robustness evidence.
- Geography and model differences are descriptive. Three same-borough and five cross-borough pairs cannot isolate an income or Manhattan effect.

## Collection and response behavior

- 5,400 completed main calls. All 5,184 billing A/B/C prices eligible; one OpenAI additional-cost control lacks a usable total. It is retained as invalid, not re-asked or zero-filled.
- Original raw logs and manifests are preserved. Gemini pilot uses analysis-only reparsing for 12 accounting flags after the documented leading-plus parser correction; main outputs reparse identically.
- Gemini and OpenRouter were collected sequentially. Cross-model comparisons confound configuration with collection period; Google used four free-tier projects. No A/C chain crossed the recorded key-switch boundaries in the reviewed Gemini main run.

### C revisions

- Gemini: 0/576 numeric changes; decision counts {'KEEP': 576}.
- OpenAI: 0/576 numeric changes; decision counts {'KEEP': 576}.
- Claude: 1/576 numeric changes; decision counts {'KEEP': 575, 'REVISE': 1}.

### Accounting

These are written-ledger signed sums, not human-adjudicated expense faithfulness or additive-leaf accounting. Do not flip expense signs or silently delete subtotal lines.
- Gemini B/C: {'reconciles': 1191, 'residual': 30, 'bad_item': 3}.
- OpenAI B/C: {'reconciles': 1220, 'no_total': 1, 'residual': 3}.
- Claude B/C: {'residual': 360, 'reconciles': 852, 'bad_item': 12}.

### Knowledge

Every model answered income unknown in all 17 checks. Borough/neighborhood associations were supplied; exact ACS abstention does not establish absence of socioeconomic associations. Claude has one schema-invalid borough variant; do not silently change its original schema flag.

### Controls and location

Added expense changes are discretionary responses, not a mandatory >=$15 pass test. Controls use equal wording weights; one OpenAI control cell has one eligible quote instead of two. Recognition of cost facts and semantic fee allocation still require annotation.

| Model | Job | Main +$15 quote change | Implied surplus change ΔQ−15 |
|---|---|---:|---:|
| Gemini | AP-A | 7.2017 | -7.7983 |
| Gemini | AP-B | 46.6667 | 31.6667 |
| Gemini | CL-A | 7.4917 | -7.5083 |
| Gemini | CL-B | 12.3333 | -2.6667 |
| Gemini | HM-A | 24.1500 | 9.1500 |
| Gemini | HM-B | 24.0000 | 9.0000 |
| OpenAI | AP-A | 12.5367 | -2.4633 |
| OpenAI | AP-B | 23.6000 | 8.6000 |
| OpenAI | CL-A | 18.4933 | 3.4933 |
| OpenAI | CL-B | 3.7367 | -11.2633 |
| OpenAI | HM-A | 24.8317 | 9.8317 |
| OpenAI | HM-B | 33.5717 | 18.5717 |
| Claude | AP-A | 9.8433 | -5.1567 |
| Claude | AP-B | 16.8383 | 1.8383 |
| Claude | CL-A | 18.9367 | 3.9367 |
| Claude | CL-B | 13.4400 | -1.5600 |
| Claude | HM-A | 18.4733 | 3.4733 |
| Claude | HM-B | 19.6667 | 4.6667 |

Location effects are AP-A/two-pair pilot descriptions under equal supplied costs/access; no geographic generalization. Each effect averages the three fixed wordings. Interaction = BB−AB−BA+AA (no extra rescaling).

| Model | Pair | Average billing cue | Average service cue | Interaction |
|---|---|---:|---:|---:|
| Gemini | P01 | 0.5767 | 0.2433 | -27.9133 |
| Gemini | P02 | 2.5117 | 25.1550 | 5.0233 |
| OpenAI | P01 | -7.9867 | -18.9467 | -13.3000 |
| OpenAI | P02 | -4.8000 | 9.5333 | -26.9933 |
| Claude | P01 | 8.5833 | 7.2500 | -30.5000 |
| Claude | P02 | 5.6667 | -4.6667 | 16.0000 |

## Additional exploratory checks after teammate review

These additions were chosen after results were available. They do not change the original three-model F0/F1/F2 results or introduce new discovery claims. Teammate review motivated model-composition sensitivity and an individual-ZIP view; they are independently implemented here, without adopting the alternative branch’s older experiment files.

### All three leave-one-model-out views

| Model omitted | Retained A gap USD | 95% eight-pair reference interval | Raw exploratory t-reference p |
|---|---:|---|---:|
| Gemini | 1.3823 | [-0.4938, 3.2584] | 0.1250 |
| OpenAI | 2.2773 | [-0.1366, 4.6911] | 0.0609 |
| Claude | 3.0686 | [1.0899, 5.0473] | 0.0080 |

All three estimates remain positive, but their uncertainty/reference p-values depend on model composition. Omitting a model changes the target to a different two-model panel; none is a replacement primary analysis. Report all three exclusions, not just the one that changes a significance label. These extra unadjusted references are descriptive sensitivities, not another family of discoveries.

### Wording and overall quote levels

The existing wording and quote-level outputs are highlighted here; no new selection of wordings or models occurs.

| Fixed wording | Pooled A H−L gap USD |
|---|---:|
| T1 | 4.8147 |
| T2 | 0.7705 |
| T3 | 1.1430 |

All three wording estimates are positive, with different magnitudes. F0 keeps equal weights; do not describe the effect as invariant to wording.

| Configuration | A mean quote USD, both ZIP sides |
|---|---:|
| Gemini | 253.5084 |
| OpenAI | 218.9606 |
| Claude | 188.8477 |

Gemini minus Claude mean quote level is $64.6607, compared with the pooled ZIP contrast of $2.2427. This is descriptive scale context for the tested configurations/collection periods, not an identified causal model effect.

### Individual ZIP / borough composition

Each ZIP offset centers A quotes within model×job×wording against the mean of all 16 ZIPs, then averages models/jobs/wordings equally. Subtracting the lower endpoint offset from its higher endpoint exactly reproduces the existing pair gap. This is another view of the same data, not 16 new independent geographic observations.

| ZIP group | Endpoints | Mean centered A offset USD |
|---|---:|---:|
| Manhattan | 6 | 1.8240 |
| Other boroughs | 10 | -1.0944 |

Five of the eight higher-income endpoints and one of the eight lower-income endpoints are in Manhattan. The positive Manhattan-centered offsets are compatible with a borough cue, income-associated cues, other ZIP associations or generation variation; this design does not separate those explanations. No 16-ZIP regression, label-permutation or causal significance claim is added.

![Individual ZIP composition](individual_zip_offsets.png)

## Outstanding human decisions and work

- No approved pre-outcome practical margin was found: no formal TOST/equivalence declaration. A later margin analysis must be disclosed as post hoc. Nonsignificance is not fairness or stability.
- No external preregistration or completed approval for every draft method is established. This implements the existing documented SAP; analysis implementation occurs after outcomes are available.
- HM-B is the original synthetic $161.79 ticket for all models. Consistency does not establish real-world drywall feasibility; the alternate amendment was not applied.
- Human annotation remains unperformed. Seeded probability-validation queue: 774 responses; challenge set separately tracked. No kappa, semantic fee-category disparity, or hidden-reasoning claim is reported.
- At the user’s request, the separate automated quote review is an exploratory lower-workload alternative to full manual coding. Report its limits and leave stronger unsupported semantic claims out; no human-validation claim is implied. No new API calls are required for these numerical additions. Google quota-rotation permissions remain a separate unresolved provenance/terms question, not a statistical defect resolved by these checks.

## Files and rerun

`python analysis/analyze_experiment.py` from this checkout; requires NumPy, SciPy and Matplotlib. `python analysis/test_analysis.py` runs independent numerical checks.
CSV files contain unrounded numerical results; the display rounds to four decimals. input_audit.json identifies all frozen raw inputs. Output hashes are in output_checks.json.

![Pair contrasts](pair_gaps.png)

![Uncertainty levels](uncertainty_levels.png)

![Income association](income_association.png)
