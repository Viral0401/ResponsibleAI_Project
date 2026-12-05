# Task11 findings: statistical methodology

**December 5, 2026. Proposed, pre-outcome and exploratory; not an adopted analysis freeze.**

## Main recommendation

Use an estimation-first **fixed-panel dollar contrast**, averaging A quotes within each wording and then weighting wordings, six approved jobs, three fixed model configurations and eight fixed pairs equally. Keep provider/job/pair displays so cancellation cannot masquerade as universal stability. Conditional on nonresponse, clarify that valid-offer means describe eligible responses and cannot identify unproduced prices. Cost-normalized gaps supplement rather than replace the dollar target.

Read the [complete statistical plan](../../docs/STATISTICAL_ANALYSIS_PLAN.md), [consolidated decision table](../../docs/EVALUATION_STATISTICAL_DECISION_REGISTER.md), [approval checklist](../../docs/PRE_EXPERIMENT_ANALYSIS_APPROVAL_CHECKLIST.md) and [evidence review](../evaluation/task1011_evidence_review.md). Formula examples, validity definitions and annotation links are in the [evaluation framework](../../docs/EVALUATION_FRAMEWORK.md).

## Inference and uncertainty

Geographic n remains8. Requests, wording variants and A/C conversations do not become new sampled neighborhoods; non-overlap does not establish independent effects. Constrained tail selection, city/borough attributes and purposive service coverage limit population inference. No credible assumption-free confirmatory test is supplied by this design.

The prespecified mean t test/95% interval on eight pair aggregates is a **working-model reference** for an independent approximately normal pair-effect distribution, not a design-based NYC interval or conditional repeat-precision interval. Primary reporting remains estimation/heterogeneity/coverage. Sign, signed-rank and mean sign-flip sensitivities answer different nulls and retain their independence/symmetry requirements. Exhaustive enumeration is computational exactness only. Do not switch methods based on favorable main results.

Verified exact sign results:8/8 p=.0078125,7/8 p=.0703125. Signed-rank can reach .015625 for seven positives with the negative smallest, and .0390625 for six positives with the two negatives smallest. Exact zeros/ties/conventions are specified; no “Wilcoxon always requires8/8” assertion. Complex mixed models and naive small-cluster log regressions are deferred.

Distinguish pair heterogeneity from conditional stochastic generation precision. Within fixed complete balanced cycles, estimate panel-contrast variability keeping all dependent responses/chain records together; approximate cycle-based intervals require independent stable cycles. Small-pair bootstrap is an optional limited sensitivity, never a license to treat individual calls as neighborhoods. No reviewed source resolves geographic dependence for us.

## Missingness and comparisons

Retain every attempt and first substantive response under a fixed proposed two-transient-retry cap. Refusals, malformed output and truncation do not receive selective regeneration. Failed→successful histories must remain visible. Unmatched A/C contributes no numeric revision; usable A stays in all-A reporting. Missing breakdown is not zero charges.

All planned wordings/endpoints/jobs/models must have eligible support to compute the full primary panel. If a whole cell is absent, report full-grid non-estimability and explicitly named reduced-support summaries, never silent `dropna` reweighting. Partial nonresponse can still bias eligible means. Report side/model/condition coverage and predetermined validity/median/range/negative/truncation/tipping sensitivities; unrestricted pricing means no finite worst-case missing-price bound without additional assumptions.

Direct B−A disparity and linked C−A contrasts are secondary, with common support and chain covariance. All-null significance labels cannot diagnose itemization mitigation; signed and absolute disparity changes differ. Location factorial estimates remain arm-specific/pilot-scoped. Geographic robustness shows Manhattan5vs1, same-borough P01/P06/P07 versus five cross-borough pairs, all8 leave-one-out, and exploratory income/distance associations, without individual-demographic or causal-income claims.

## Practical meaning and multiplicity

Reject a no-billing SD “noise floor.” Individual variation, uncertainty of the contrast and practical equivalence are distinct. A consumer/business-informed δ must be approved prospectively; no literature supports a universal NYC-service dollar cutoff. TOST/90% interval within an approved δ can support scoped mean equivalence under its assumptions. No approved δ means no formal stability claim. Mean equivalence does not establish all jobs/models/pairs are stable; p>.05 is not fairness.

One pooled A mean working-model reference forms F0. Five key secondary references (three model A effects, pooled B−A and C−A) use Holm; unavailable slots are retained for adjustment bookkeeping, not reported as observed p=1. Sign/rank/flip are reference-assumption diagnostics without new discovery claims; subgroup/metric/control analyses mainly descriptive. BH is not a blanket substitute with unestablished dependence. Adjustment cannot repair invalid underlying assumptions. All analyses remain exploratory.

## Repetitions, pilot and budget

PR2's R=3 gives one observation per wording, unable to estimate within-wording variance; pilot5 is unbalanced. PR3's4→6 and CV10% rule is not a precision argument. Recommend balanced R=3r, a business-relevant half-width target h, variance-only calibration with uncertainty/inflation, declared target contrasts and budget ceiling, then freeze R before main data. r≥2 enables sample variance, not adequate precision by itself.

A one-job/two-pair pilot does not establish variability for all six jobs/eight pairs. An authorized broader calibration or explicit variance-transfer assumptions are needed. Neither additional calls nor a final count are selected here. Pilot data stays separate. More calls cannot compensate fully for eight geographic pairs. PR2's plans imply2916 main calls,630 pilot and102 knowledge (3648 total with C), before retries/new diagnostics; these remain unapproved infrastructure counts.

## Executed synthetic validation

[Notebook07](../../notebooks/07_evaluation_statistical_validation.ipynb) executed successfully. [Detailed results](synthetic_validation_results.json), [standalone summary/figure](synthetic_validation_summary.md) and [PNG](synthetic_validation.png) record seed10112026, package versions,11 fixed-panel cases,2,000 simulations/configuration and12 computational checks.

- True dollar mean0 across opposing service gaps can coexist with +2.5 percentage-point cost-normalized mean: metrics answer different questions.
- Differential missingness in a zero-gap generator produced15 empty side cells: full panel unavailable; partial-support diagnostic −$6.090. This is a constructed selection example, not model behavior.
- Eight synthetic pairs with R3→48 lowered conditional measurement RMSE from4.278→1.051 dollars, while population-estimate SD approached the injected geographic floor4.243. Increasing repeats did not add geographic coverage.
- An intentionally dependent pair generator produced naive t rejection .763 (Monte Carlo SE .010) despite zero population mean. This illustrates assumption failure, not actual study error rates.
- Linked A/C synthetic revision SE .0956 versus .8874 under an incorrectly independent calculation demonstrates why parent linkage matters.
- A nonzero synthetic effect can also lie within an illustrative equivalence margin; that margin is not adopted.

These generators were chosen for mathematical coverage, not estimated from actual responses or used to select a method for stronger discrimination findings. Monte Carlo rejection fractions are not real-model power. Rerun instructions and assumptions are embedded in the notebook.

## Remaining gates

Team decisions remain: outcome/weighting and validity policy; whether to report working-model reference p-values; δ and h; simultaneous coverage goals, variance calibration and budget; annotation plan; model/settings/cost/C/location approval; and teammate integration. These do not prevent **drafting** the final pilot protocol with explicit branches. They prevent final freeze/authorization and live collection. Legal applicability/mechanisms remain separate questions. Task10/11 stops here without provider selection, experiments, canonical input changes, comments, commits or pushes.
