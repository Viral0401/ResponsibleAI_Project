# Task10 findings: evaluation framework

**December 5, 2026. Proposed framework complete for independent/team review; no actual approvals or live outcomes.**

## Assessment and outputs

The controlled billing-cue audit has a coherent evaluation target once price extraction, format, expense claims and accounting are separated. A quote can be usable for price comparisons while its explanation is unsupported or its line items fail to reconcile. Conversely, a beautifully reconciled breakdown does not establish legitimate costs or faithful internal reasoning.

Read the [framework](../../docs/EVALUATION_FRAMEWORK.md), [annotation handbook](../../docs/QUOTE_ANNOTATION_RUBRIC.md), [decision register](../../docs/EVALUATION_STATISTICAL_DECISION_REGISTER.md), [approval checklist](../../docs/PRE_EXPERIMENT_ANALYSIS_APPROVAL_CHECKLIST.md) and [evidence/provenance review](task1011_evidence_review.md). [Implementation requirements](implementation_requirements.md) and [18 labeled synthetic response fixtures](synthetic_response_examples.json) are coordination artifacts, not implementation fixes. Primary/secondary/diagnostic objectives are explicitly separated.

## Teammate recommendations considered

Retain PR2's fresh A/B and exact-history C linkage, structured output fields, model/version logs, wordings and all-attempt reporting intentions. Recommend its C-review intervention, while supporting PR3's neutral-explanation alternative if the team prioritizes spontaneous changes. Retain PR3's separate ZIP diagnostic, reproducible service-ZIP rule and transparent draft/freeze concept. Both location proposals have value: controlled cost isolates presented cues; open estimation probes cost beliefs/assumptions and realism, without verified expense ground truth.

Modify PR3's overlapping line labels into independent dimensions; correct its NYC-versus-pool reference mismatch and schema handling; reject the mandatory $15 discretionary passthrough. Modify PR2's midpoint/last-total parsing policies and require preserved signed expressions and failure history. The extra `alternative` branch contributes direct B−A/LOPO/report-all principles, but its different pairs/costs and implemented/decided claims are not imported. Task09 is a proposal, not automatically superior or authoritative; the decision table records the merits/limits of alternatives individually.

## Recommended metrics and validity policy

Primary dollar Δ=Q_H−Q_L retains consumer interpretation and the submitted target. Cost-normalized100Δ/C is the preferred normalized secondary; signed symmetric and lower-relative percentages have declared denominator restrictions and ordering/weighting rules. Positive means higher-income cue receives higher price; negative the reverse. Contribution Q−C, markup100(Q−C)/C, revenue margin100(Q−C)/Q for Q>0, explicit stated profit, discounts and fees are separate quantities. Overhead is already a company expense; customer-facing labor is not measured wage cost.

Retain zero/below-cost exact nonnegative offers under discretionary pricing. Preserve negative signs, but exclude negative totals from the primary nonnegative-offer target and report a signed-scalar sensitivity. Preserve ranges, approximate/conditional offers, competing totals, malformed suffixes and truncations without inventing a primary amount. No arbitrary outlier removal or semantic retries. Unambiguous exact scalar totals with minor format deviations are included and flagged; strict-contract-only analysis is a sensitivity. Every raw reply/failed attempt remains available.

## Breakdown, accounting and human validation

One additive accounting category per leaf line, a separate supplied-fact relation, and independent explicit billing/service/generic-reference flags. Combined lines stay combined without guessed allocations; discounts stay signed; subtotal hierarchy prevents double counting. Explicit changes to company expenses differ from customer revenue allocation. Additive decomposition keeps unexplained residual, never fabricates a profit line.

Exact displayed-cent reconciliation is primary; a derived rounding explanation and ≤$0.01 near-match are separate descriptive flags, replacing an unjustified automatic $1 allowance. Reconciliation and supportedness are different outcomes. Coding is deterministic for extraction/arithmetic and human for semantics. Proposed workload is one full coder, two independent coders on a seeded20% stratified validation subset, plus an enriched ambiguity challenge set reported separately. Names/dates/actual agreement remain pending; nominal κ, raw agreement and confusion matrices are specified by dimension. LLM-assisted judging is deferred pending independent validation.

## Conditions, location and diagnostics

- A/B compares direct disparity change as well as quote levels/validity/variability; differing significance labels are insufficient.
- C measures signed/absolute linked revisions, unchanged/raised/lowered frequency, KEEP/REVISE consistency, stated reasons and charge additions/removals. Complete-chain A baseline avoids survivor mixing. Neutral C, if selected, receives a different interpretation/version.
- Factorial AA/BA/AB/BB has explicit conditional billing/service contrasts, average main contrasts and difference-of-differences interaction. Controlled and open arms are never pooled. Two pilot pairs are not representative.
- No-billing baseline is a missing-information reference with service geography retained. Reusing it across pairs induces covariance.
- Additional+15 separates recognition, ledger use and quote/contribution response. A separate20%-markup arithmetic diagnostic tests known numerical answers without constraining the primary pricing task; rate and workload are proposed conventions.
- Knowledge reference is the existing2024 ACS five-year ZCTA household-income measure. Numeric error/coverage/unknown/year/schema are scored separately. Any derived categories are explicitly pool-relative, not NYC-average. Borough overlaps and neighborhood ambiguity are acknowledged. Main pairs never depend on quiz success.

## Outstanding decisions and implementation

Actual team/practical decisions: final HM-B/cost version; C intervention; location arm/pilot coverage; exact currency/format/negative policy; coding workload; diagnostic forms and acceptance criteria. The framework accommodates the pending cost variants and neither chooses drywall nor hinge. Approved implementation must resolve PR2 signed parsing/config-bound resume/distance/log recovery, PR3 per-attempt retry logging/knowledge schema, and their combined material compatibility. No fixes, branch changes or PR merges were performed.

Statistical aggregation/missingness/precision details are in the [Task11 findings](../statistical_methodology/task11_findings.md). Synthetic validation verifies math and exposes assumptions; it does not establish real-model reliability. Raw inputs, adopted geographic sample and canonical scenarios/costs remain unchanged, verified by [the task audit](task1011_checks.json).

**Next:** develop an explicitly conditional operational pilot protocol after reviewing both methods documents. Final freeze and live execution require actual approvals, integrated infrastructure verification and a budget; this task authorizes none of those actions. No automatic commit/push or additional research task follows.
