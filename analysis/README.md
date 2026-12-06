# Offline analysis of the completed three-model experiment

This local analysis uses the frozen collection at commit `a3b27500080b515c57e555e71e63ec8ad11daf2b` from `gemini-main-run`. It implements the numerical comparisons in [the existing SAP](../docs/STATISTICAL_ANALYSIS_PLAN.md). All results remain exploratory; implementing an existing draft plan does not establish formal preregistration or retroactive approvals.

Run from the repository root with Python 3.12 and the analysis dependencies:

```bash
python analysis/analyze_experiment.py
python analysis/test_analysis.py
python analysis/validate_reproduction.py
```

The saved execution used `/opt/anaconda3/bin/python3`; exact package versions are in [the input audit](../results/full_analysis/input_audit.json). No network, credentials, or API calls are involved. Raw logs and manifests are read-only inputs; the script checks their SHA-256 hashes before and after analysis. Output files go to `results/full_analysis/`. Re-execution overwrites only generated analysis outputs and blank annotation templates; **save real coder labels separately**.

Read [ANALYSIS_REPORT.md](../results/full_analysis/ANALYSIS_REPORT.md) first. It links the core figures. Machine-readable CSVs contain full numerical precision, and [validation](../results/full_analysis_validation.json) records independent checks and deterministic reproduction.

## What is computed

- F0: pooled A higher-minus-lower gap with equal pair/model/job/wording weights; eight-pair working-model t reference.
- F1: three model-specific A references, pooled B−A, and pooled within-chain C−A; Holm over five fixed slots.
- F2: sign, midrank signed-rank and mean sign-flip reference tests by inclusive exhaustive enumeration; exact rational zero/tie handling.
- Separate conditional generation precision from two constructed full-panel cycles, B=2 and df=1; not an eight-pair or all-cell precision claim.
- Job/category/wording/model heterogeneity; cost normalization; quote levels and implied fully allocated surplus; paired model differences.
- Same-/cross-borough descriptions, all eight leave-one-pair-out results and an eight-point income association.
- Post-outcome descriptive additions: all three leave-one-model-out views, plus centered individual-ZIP offsets and borough/income composition. The three-model F0 remains primary; omitted-model panels are different estimands, not replacements or new discoveries. No 16-ZIP regression/permutation inference is added.
- Strict-format and within-cell-median sensitivities, full cell support, validity, controls, fixed-markup arithmetic, equal-cost location factorial, accounting, revisions, knowledge and collection windows.
- A seeded, blinded human-annotation work package with blank templates. It is **not completed semantic annotation**.

## Conventions and limits

Money and contrast arithmetic use exact fractions of integer cents before conversion to floating-point inference. Empty required cells stop computation instead of changing weights. The one unusable OpenAI additional-cost control remains invalid, with one surviving observation in that wording cell; no replacement request or invented amount is used. The two-replicate median equals the mean by construction and is weak robustness evidence.

Geographic n remains eight. Mean-t, sign, signed-rank and sign-flip references address distinct nulls with distinct assumptions. The two full-panel repeat cycles are constructed from repeat indices across sequential model collection windows; independent/stationary cycles are an approximation. Inferences do not establish NYC-wide effects, hidden reasoning, demographic causality, discrimination or legal liability.

No formal equivalence/TOST conclusion is computed: no approved pre-outcome practical margin was located. No semantic fee/labor/parts allocation or inter-coder agreement is fabricated. Human annotation and an independent methodological review remain required.

The Gemini pre-main parser history is preserved. Twelve pilot accounting flags are reparsed into derived analysis data using the documented leading-plus correction; historical JSONL values are not edited.

## Selected additions after the alternative-branch review

The [teammate’s independent review](https://github.com/Viral0401/ResponsibleAI_Project/blob/79712d00409f693eb8cef2ec9e4a099c3afd75de/analysis/BRANCH_REVIEW.md) at `alternative` commit `79712d00409f693eb8cef2ec9e4a099c3afd75de` reproduced the core results and motivated the additional model-composition and individual-ZIP views. These are implemented independently in the existing pipeline. No alternative ZIP pairs, scenarios, prompts, rerun configuration or collection protocol are imported.

`leave_one_model_out.csv` and `leave_one_model_out_pairs.csv` report every possible single-model exclusion. Reference intervals/p-values retain the eight-pair working-model assumptions and are labeled post-outcome exploratory; do not select an exclusion because it changes a significance label. `individual_zip_offsets.csv`, `individual_zip_groups.csv` and `individual_zip_offsets.png` center quotes within each model/job/wording before equal averaging. The offsets sum to zero and reconstruct every existing pair contrast exactly. Borough/income overlap is described, not causally separated. Existing wording and overall quote-level tables are now highlighted in the report.

Extra placebo tests, 16-endpoint label-permutation tests, Manhattan regressions and broad variance/semantic/mechanism claims are intentionally outside this addition. The frozen primary and adjusted secondary results are unchanged. These additions neither make new model calls nor resolve the separate provenance question about Google quota rotation.

## Human annotation handoff

`annotation_blinded_materials.jsonl` contains visible replies, masked original prompts/tickets and parent A replies where applicable. Coders need [the rubric](../docs/QUOTE_ANNOTATION_RUBRIC.md). They must expand the blank template into **one row per claim/leaf**, retaining verbatim spans and subtotal links; a single response can contain many claims.

The primary coder labels all 3,672 intended main B/C responses. The probability-validation sample keeps paired ZIP endpoints together within model×job×condition×arm strata, takes 20% of paired units rounded up (minimum two), and separately samples auxiliary control units. Seed: 10112026; 774 responses. The initial challenge set covers deterministic accounting/format/decision failures. The primary coder must add semantic ambiguity and contradiction cases. Probability-sample agreement must remain separate from the enriched challenge set.

Give coders the blinded materials and their templates, **not** `annotation_assignment_key.csv`, effect tables or model/income metadata. Explicit neighborhood text can still reveal geography; blinding is incomplete. Preserve both independent label sets before adjudication. No labels or kappa estimates have been supplied by this script.

## Lower-workload alternative requested by the user

The user subsequently asked us to review the breakdowns here because a full manual coding workload is infeasible. `python analysis/review_quotes.py` screens every main B/C response using conservative, evidence-preserving rules. `python analysis/test_quote_review.py` checks the rules on synthetic counterexamples. See `results/automated_quote_review/REVIEW_REPORT.md` for the scope and assistant spot review.

This is a documented exploratory alternative to the earlier **proposed** two-human-coder workflow, not completion of that workflow. The full manual package remains available but is not a prerequisite for reporting the numerical price-gap results or the explicitly labeled automated screens. Ambiguous expense/revenue roles remain unresolved; no independent human-validation, semantic-accuracy, kappa, complete category-level gap decomposition or hidden-reasoning claim is made. No external LLM evaluator or new API call is used. Stronger semantic conclusions must either obtain validation or remain outside the report's claims.
