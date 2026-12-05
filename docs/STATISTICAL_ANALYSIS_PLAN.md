# Statistical analysis plan: Task 11

**Draft v1, December 5, 2026. Prespecified recommendation pending team approval; overall study exploratory. No live pricing outcomes.** Companion [framework](EVALUATION_FRAMEWORK.md), [decision register](EVALUATION_STATISTICAL_DECISION_REGISTER.md), [approval checklist](PRE_EXPERIMENT_ANALYSIS_APPROVAL_CHECKLIST.md), [evidence review](../results/evaluation/task1011_evidence_review.md) and [synthetic notebook](../notebooks/07_evaluation_statistical_validation.ipynb). Do not confuse prospective documentation with actual preregistration/adoption.

## 1. Scope and units

The primary target is the average billing-cue price contrast **for the fixed tested panel**, under frozen prompts, approved six jobs/costs, three configurations and collection period. No inference to all NYC households/jobs/providers is claimed. Task05 used constrained random selection within eligible tails; that did not randomize neighborhood income, create a representative city sample, or guarantee independent pairs.

| Unit | Meaning / dependence |
|---|---|
| API attempt | One actual transport/provider attempt, including hidden SDK attempts if observable. Not a neighborhood. |
| Intended trial | Fixed manifest/phase/model/job/pair/side/condition/wording/block slot. May have transport retries; at most one selected response. |
| Successful response | Technical return, possibly refusal/malformed output; not necessarily eligible quote. |
| A→C chain | C receives exact parent A; dependent outcomes and one conversation unit. |
| Repeat / time block | Repeated measurement under a wording/config; common provider/time shocks possible. |
| Wording | Three fixed, substantively matched variants; fixed design factor, not random sample of all prompts. |
| Job | Six purposively selected slots, two per category; fixed coverage, not six independently sampled industries. |
| Billing ZIP | One of sixteen frozen cues; repeated across jobs/models/conditions. |
| Pair | Eight non-overlapping geographic contrasts; **geographic n=8**. Shared borough/city associations and constrained draw can still induce dependence. |
| Model | One selected configuration per provider; fixed comparison, not a random sample of models. |
| Condition | A independent price; B independent itemization; C dependent review; auxiliary arms separate. |

Global random order improves balance but does not remove time shocks. Recommend matched short execution blocks including both endpoints and the three wording variants, interleaving models/conditions; exact scheduling belongs to the pilot protocol. Preserve block IDs, dates, model versions, actual settings and chain IDs. No silent model replacement. Inference cannot repair systematic version-by-ZIP confounding after collection.

## 2. Primary metric and estimand

Let p=1,…,8; s=1,…,6; m=1,…,3; w=1,…,3; g∈{L,H}; k∈{A,B,C}; r index planned repeats within wording. C_s is the approved positive stipulated internal cost, identical across primary billing comparisons. μ_psmwg^A is the expected eligible quote under the fixed condition/wording/configuration. With missing quotes it is explicitly a **response-valid conditional mean**; the unconditional intended-trial mean price is not identified without assumptions about nonresponses.

Define `d_psmw^A = μ_psmwH^A − μ_psmwL^A`, `d_pm^A = (1/18) Σ_s,w d_psmw^A`, `d_p^A = (1/3) Σ_m d_pm^A`, and primary finite-panel estimand `θ_A = (1/8) Σ_p d_p^A` in USD. Equal pair, job, wording and model weights are prospective conventions preserving the proposal's consumer-facing dollar target. Two jobs/category also yield equal category weights. This is an average signed gap; opposite model/job effects can cancel and must be displayed. It is not the average absolute disparity or a claim of universal stability.

Estimate each μ with the arithmetic mean of eligible selected responses **within that exact cell**, then apply the formulas in order. Means target expected quotes; medians target a typical response and are a secondary robust estimand, not interchangeable estimators of the same distributional functional. Never pool all successful calls before weighting: unequal success counts would otherwise change job/model/wording weights. Missingness policy below is part of the estimand.

**Recommendation:** retain dollar gap as primary over PR3/alternative's lower-relative percentage. Dollars preserve the submitted proposal and work with zero offers; percentage has interpretation value but unstable/asymmetric denominators. Preferred secondary normalization `100*d_psmw/C_s` explicitly weights effects by cost; signed symmetric and lower-relative percentages are additional descriptive metrics with their eligibility restrictions. Ratios are computed at the same cell contrast level before equal-weight averaging. Also show per-model d_pm, per-job gaps, median across eight d_p, mean |d_p|, positive/negative/zero counts, minimum/maximum and all eight points.

### Worked synthetic example (no real quotes)

Assume one model, two jobs, three wordings and two repeats/wording. For job1 (C=$100), every wording has L=[140,160], H=[150,170]: means150 and160, d=+10. Job2 (C=$200) has L=[280,320], H=[270,310]: means300 and290, d=−10. Equal-job dollar mean is0. Cost-normalized mean is (10%−5%)/2=+2.5 percentage points of cost; lower-relative mean is (6.6667%−3.3333%)/2=+1.6667%. Zero dollar mean does not imply identical quotes. If job1 has more valid repetitions, it still receives half the job weight. Formula validation appears in the notebook.

## 3. Hypotheses, primary procedure and interpretation of p-values

**Primary statistical procedure is estimation-first:** report θ̂_A, eight d̂_p, model/job heterogeneity, validity/missingness and repeated-call precision. There is no credible assumption-free confirmatory population test supplied by this design. We do not relabel a sign test as a test of the primary mean.

For a single predeclared **working-model mean reference**, report the eight-pair one-sample/paired t statistic `t = mean(d̂_p)/(sd(d̂_p)/√8)`, df=7, two-sided p and 95% interval. Its hypothesis is `H0: μ_pair=0` versus `μ_pair≠0` for an explicitly hypothetical independent, approximately normal distribution of comparable pair effects. It matches a mean estimand under that model; it is **not** a design-based test of the finite panel or NYC population. Eight non-overlapping pairs do not establish that working model. Treat this test/interval as assumption-sensitive exploratory reference, not a merge/pilot success criterion. Show data and leave-one-out results even if p is large or assumptions look poor; do not pick a different primary test after outcomes. If all d̂_p are identical, the t variance is zero: report degenerate/undefined reference, not an infinite-certainty population claim.

The direct finite-panel hypothesis `θ_A=0` versus `θ_A≠0` concerns repeated generation for these fixed inputs. Its uncertainty is model-call/time variability, not resampling neighborhoods. A conditional Monte Carlo interval may be constructed from balanced independent full-panel repetition blocks (below). It cannot establish generalization. This distinction prevents the pair t interval from being mislabeled as a conditional repeat-precision interval.

| Question / null | Prespecified analysis | Assumptions / limits |
|---|---|---|
| Mean pair contrast μ_pair=0 | Mean t reference above | Independent normal pair effects for exactness; n=8 is too small to rely on CLT or a normality-test pass. Shared geography weakens reference. |
| Fair directional signs among nonzero differences | Exact two-sided sign sensitivity, zeros excluded and counted | Independent fair signs under null; distinct from mean zero. Estimated signs have measurement error. |
| Symmetric location of paired differences at zero | Signed-rank sensitivity | Independent symmetric differences; not a universal median/mean test for asymmetric data. |
| Joint sign symmetry with mean statistic | Exhaustive sign-flip sensitivity | Invariance to independent sign reversals. ZIP income labels were not randomized; no genuine assignment-randomization claim. |
| B changes disparity | Equal-weight `d_p^B−d_p^A` on common support; mean reference/interval | Direct interaction contrast, not separate significance labels. |
| C changes disparity | Within-chain revision contrast by side, then p averaging | Preserve A/C covariance; complete-chain subset scope. |
| Provider disparity difference | `d_pm−d_pm′` across same eight pairs | Paired provider contrast; fixed configurations; not all providers/versions. |
| Service/billing/location interaction | Framework factorial contrasts | Arm-specific, same inputs/weights; two-pair pilot descriptive only. |
| Entire price distributions identical | Empirical CDF/quantile/variance displays only | Mean/sign/signed-rank tests do not establish full equality. No primary omnibus distribution test. |

### Exact reference calculations and ties

For n nonzero independent fair signs, two-sided sign p=`min(1, 2*Σ_{j=0}^{min(k,n−k)} choose(n,j)/2^n)`. For n=8: 8/8 gives **0.0078125**; 7/8 **0.0703125**. All-zero sample: n_nonzero=0; report no directional information, p=1 by stated reporting convention. Zeros are not half-positive successes. Count exact zeros from rational averages of integer cents, not an arbitrary near-zero tolerance; retain cent-level nonzero values, separately assess practical margins.

For signed-rank, omit exact zero differences under a declared Wilcox convention; rank absolute nonzero values with midranks. Enumerate all 2^n sign allocations of these observed ranks and count statistics at least as extreme as observed, including equality; for mean sign-flip enumerate the signed observed magnitudes. Maximum 256 patterns at n=8. Ties are represented in the enumeration rather than pretending the untied rank distribution applies. This is exact **conditional on the sign-symmetry reference**, not unconditional design validity. Report software and convention; don't trust `method='auto'` to choose the intended exact procedure (E08–E10).

Seven positive differences with the single negative smallest in magnitude can give signed-rank p=0.015625. Other magnitude arrangements give other results; not “seven always suffices.” Mean zero, median zero, sign balance and symmetric-distribution nulls are distinct. Do not claim agreement between tests is independent replication.

For a continuous difference distribution with a unique median and no mass at zero, the fair-sign null can be interpreted as a zero-median null. With discrete cent prices, exact zeros and ties, report sign probabilities conditional on nonzero differences rather than casually asserting the same median interpretation. A full distributional-equality null is stronger than any mean/median/sign summary.

Complex mixed-effects models and log-price regressions are **deferred** as primary inference. They can describe secondary fixed job/model/wording associations but eight pair clusters/five boroughs cannot support richly estimated random slopes or reliable naive cluster-asymptotic precision. Log price excludes zero and changes the estimand. A future exploratory model must declare positive-price sample, few-cluster limitations, covariates and weights; it cannot rescue causal income identification.

## 4. Uncertainty at two levels

**Between-pair heterogeneity:** show SD/IQR/range of eight d̂_p and the explicitly model-based t interval. A paired bootstrap may resample entire pairs with all model/job/wording/chain records intact, but eight selected/constrained pairs yield unstable tail intervals and do not reconstruct the constrained selection design. Do not use a bootstrap percentile CI as authoritative population uncertainty or resample individual requests as neighborhoods. No geographic bootstrap is the primary recommendation.

**Conditional generation precision:** within every model/job/wording/side, show successful n, mean, SD/IQR and planned n. With balanced independent full-panel cycles b, compute the complete weighted panel contrast θ̂_b, keeping all pair/model/job/condition records together within each cycle. Then estimate stochastic SE=`sd(θ̂_b)/√B` and use t_(B−1) as an approximate **conditional** interval if cycles are independent and the mean-of-cycle model is plausible. These cycles are measurement replicates; geographic n stays8. Common time/provider shocks are absorbed within a cycle but cross-cycle autocorrelation/nonstationarity is not. Few cycles, version drift or heavy tails limit reliability. A and C stay in the same cycle.

If complete cycles are unavailable, a whole-block bootstrap preserving missingness/chain links may describe precision for the declared observed-response estimator; report failed/bootstrap-empty strata and assumptions. Alternatively, under an explicit independent-cell approximation, `Var(d̂_psmw)=s_H²/n_H+s_L²/n_L` (minus 2cov for genuinely matched correlated block differences), propagate fixed squared weights. A common scheduler label alone does not imply positive paired covariance. This approximation cannot account for unlogged common shocks; do not present it as geographic uncertainty. No narrow interval is reported solely because thousands of dependent calls were available.

## 5. Missingness, retries and integrity

All raw attempts, including failures before successful retries, must survive. Requirements are coordinated with teammates, not implemented here.

- Immutable intended trial key includes phase, exact run-manifest hash, provider/configuration, scenario/cost version, pair/side, arm, condition, wording and scheduled repeat/block. Each actual attempt has a separate ID, timestamps and parent/transport lineage. A retry is not an extra independent trial.
- Proposed transport policy: at most **two retries after an initial transient transport/rate-limit/server failure**, fixed backoff honoring Retry-After; three attempts maximum. This cap adopts a practical PR3 convention, not a scientific optimum. Authentication/configuration errors stop affected execution; do not retry indefinitely. Disable or expose SDK-level retries so budgets and attempt counts remain honest. Unknown timeout completion is logged as uncertain; preserve request IDs/idempotency support where available.
- Select the **first completed substantive response** from the permitted attempt sequence. A refusal, malformed/negative/range answer or token-truncated substantive output is an experimental outcome, not a transport failure to retry until valid. Corrective “please fix” prompts create a different intervention and are excluded from primary slots. Never increase a token cap or substitute a model silently mid-run.
- Byte-identical duplicate log records are de-duplicated by attempt ID with an audit. Conflicting duplicates, multiple successful responses for a slot, manifest/model mismatches and chain corruption are quarantined pending rule-based adjudication; never choose the preferred price. Resume must retain original A history/config and select only its planned C.
- A completed valid total with an invalid/missing breakdown remains in price analysis. Missing semantic amounts are not filled with zero. C with missing A cannot contribute a revision; valid A with missing C stays in all-A but not complete-chain C−A.
- Primary cell means require at least one eligible response **in each of all three wordings and both endpoints**. Show n=1 cells as variance-unestimable. This is the minimum for point identification, not sufficient precision. All original pair/job/model weights remain fixed. If any cell is entirely absent, the original full-panel θ̂ is **not fully estimable**; do not silently average the remaining jobs/models/pairs or impute zero.
- Report the intact planned grid and missing cells; report any reduced complete-pair/common-support summary with its explicit denominator as a **different exploratory estimand**. For A/B compare only common supports; for A/C use complete chains. No geographic reselection.
- Partial nonresponse still makes cell means conditional on eligibility. MAR/MCAR is not established by a good parse rate. Report execution, refusal, format, scalar eligibility, negative and truncation rates by side×model×condition, with equal-weight pair contrasts and all-attempt denominators. Eligible-response averages cannot describe offers never produced. E16 motivates explicit assumptions, not automatic imputation.

**Sensitivity menu fixed before main results:** strict exact-format versus unambiguous off-format inclusion; signed-scalar inclusion of negative prices; complete-chain versus all-A selection; point/range outcomes kept distinct; range endpoint substitution only as a labeled scenario; truncation early-total inclusion only as a relaxed scenario; common complete-pair subsets; median-within-cell instead of mean; and missing-price tipping scenarios.

For missing-price tipping analysis, if the team predefines a plausible [L_s,U_s] for scenario exploration, replace each missing high/low slot by adverse/favorable endpoints and propagate planned weights. This provides assumption-indexed bounds, not identified bounds under unrestricted pricing. Without a justified finite ceiling the mean is not finitely bounded; do not claim worst-case robustness from arbitrary caps. Show shift-in-missing-means sensitivity with declared shifts and differential missingness, not MAR multiple-imputation certainty from eight pairs. Never choose ranges/shifts to create significance.

## 6. Multiplicity

All analyses are prespecified **exploratory**, even the primary outcome; do not call the original small study confirmatory simply because a plan is written. Keep one pooled A mean working-model reference as the sole primary-reference hypothesis at conventional two-sided α=.05 (our convention). Its assumptions remain essential.

| Family | Planned comparisons | Policy |
|---|---|---|
| F0 primary reference | One pooled eight-pair A mean contrast | Raw p and interval, explicitly assumption-sensitive; no automatic selection success gate. |
| F1 key secondary references | Three model-specific A mean gaps; pooled B−A gap; pooled C−A gap | Holm across all five, if computed. Reserve all five slots even when one is unestimable; use p=1 for adjustment bookkeeping only, display unavailable as unavailable. |
| F2 test-assumption sensitivities | Sign, signed-rank, mean sign-flip on pooled A | Raw values displayed as reference diagnostics; **no additional discovery declarations** or choosing the minimum p. If used to claim discovery, add to family prospectively. |
| F3 heterogeneity | Six jobs, three categories, provider differences, wording, pair/borough, geography and breakdown categories | Primarily descriptive estimates, plots and denominators; no routine significance stars. A later inferential family must be defined before outcomes; Holm preferred. |
| F4 auxiliary | Controls, schema/accounting validity, ZIP knowledge | Coverage/error estimates and case failures, generally no NHST. |

Holm remains valid under arbitrary dependence **when underlying p-values are valid**; it cannot fix invalid pair independence. BH could be appropriate for a separately defined many-outcome exploratory family under independence/positive dependence; that dependence is not established here. BY is conservative under general dependence. Neither is required merely because many quantities are reported (E12). Eight all-same signs can pass raw .05, but 0.0078125×8=0.0625 for the smallest member of an eight-test Holm family; adjust claims, not the sampling design or direction. Do not omit unfavorable models/jobs/metrics.

## 7. Practical meaning and equivalence

Individual-response SD, SE of a contrast and a practical-equivalence margin δ are different quantities. Reject the PR3/alternative rule that a gap below no-billing quote SD is “no effect.” A small effect can be precise; a large effect can be uncertain. SD is not consumer materiality.

No reviewed source justifies a universal dollar/percentage threshold for these synthetic NYC jobs. Before main data, the team should: (1) elicit a maximum tolerable per-transaction change with written consumer/business rationale; (2) compare dollar and percent-of-C implications for all six approved costs; (3) choose a common primary δ_USD and any separately approved service-specific δ_s; (4) record approvers, scope and target precision h independently of observed gaps. A grid such as $1/$5/$10 or 1%/5% of C can be shown as **illustrative sensitivity**, not adopted tolerances or literature recommendations. Do not set δ equal to the pilot SD or detectable effect merely to permit a stability claim (E11).

For a working-model mean equivalence analysis, use two one-sided tests at α=.05, equivalently the corresponding 90% t interval entirely inside (−δ,+δ); show the usual 95% interval too. This interval refers to the working-model mean, subject to independence/shape assumptions. Conditional fixed-panel intervals can support a separately labeled panel-mean stability statement under their generation assumptions. TOST is not assumption-free. With no approved δ, no formal practical-stability claim.

Interpretation: interval wholly beyond +δ/−δ supports a meaningful directional mean difference **under its stated uncertainty model**; interval wholly inside margins supports practical equivalence of the defined mean; interval overlapping margins is inconclusive about practical significance. A small nonzero effect can be statistically detectable and practically equivalent. An equivalent pooled mean does not imply every pair/model/job is stable; show heterogeneity and require separate, multiplicity-aware evidence for uniform stability. No p>.05⇒fair/stable rule.

## 8. Geographic and continuous-income sensitivity

Verify frozen data: higher Manhattan5, lower Manhattan1; same-borough P01/P06/P07; cross P02/P03/P04/P05/P08. Display all eight gaps with income differences, borough combinations and model/job facets. Compare descriptive same-borough (n=3) and cross-borough (n=5) means/medians; no claim of isolated income effects or reliable subgroup tests. Compute all eight leave-one-pair-out means/ranges; never remove an extreme pair from the primary result because it changes inference.

Plot pair gap versus log income ratio/income difference using frozen ACS values and MOE context. At most describe a simple eight-point association; no multi-covariate causal regression or individual-demographic interpretation. Manhattan and multiple ZIP associations remain confounded. Billing-to-service ZIP-point distance is an exploratory association only, computed against actual service ZIP; it is not technician dispatch distance and is not automatically adjusted in primary analysis. Do not reopen pairs to cure borough composition after seeing prices.

## 9. Repetitions and precision planning

PR2 main R=3 means **one observation per wording**, so within-wording variance cannot be estimated. Pilot R=5 allocates 2/2/1; PR3 R=4 or6 improves some coverage but SD/mean≤10% does not establish precision, can fail at zero/negative means and pools wording effects. Repeated calls reduce generation noise, not eight-pair geographic heterogeneity.

### Measurement-readiness gate

Before interpreting live pilot variability, require all deterministic numerical/manifest/chain fixtures to pass, approved tickets to reconcile, and unresolved mixed-version or logging integrity errors to be corrected. A model's refusal or accounting mistake is an observed behavior; an implementation's silent sign conversion is a measurement defect. Do not exclude a model merely because its economic behavior is inconvenient.

For response coverage, derive a required probability π_min from the planned fixed attempt budget, minimum usable within-cell support and an approved risk γ of incomplete coverage. For K required strata with n planned slots each, one conservative planning condition is `Σ_j Pr[Binomial(n_j,π_j)<r_min,j] ≤ γ`; this is a union bound, not an assumption that strata are independent. The binomial model still assumes approximately independent same-probability responses within a stratum. Compare pilot lower confidence bounds for π_j with the required coverage, showing uncertainty by model/form/wording; pool only under a justified homogeneity assumption. Under an independent Bernoulli model, even 5/5 successes gives a one-sided95% Clopper–Pearson lower bound of only `0.05^(1/5)≈0.549`, not evidence of ≥95% reliability. A headline95% parse rate is therefore neither necessary nor sufficient without denominator, uncertainty and an explicit measurement objective.

The team must approve γ, r_min and cost/coverage tradeoffs before the operational pilot; no universal numerical tolerance is claimed. If no affordable fixed-slot design achieves the chosen coverage/precision under defensible assumptions, document that limitation and revise the prospective protocol. Do not fill cells by selectively querying until an eligible price appears. Semantic format changes require a new pilot version and a complete change record, with prior failures retained. Empirical validity rates remain reportable outcomes even when main mean-price estimability fails.

Use R=3r for balanced wording where feasible, r repeated cycles **per wording**. Having r≥2 enables a sample variance; it is a minimum measurement capability, not an adequate sample-size recommendation. Pilot scheduling/counts remain unapproved. If the team uses unequal wording allocation, retain equal wording weights and cell-specific variance.

**Proposed variance-only planning algorithm, for team approval:**

1. Define the target: e.g. maximum conditional half-width h_s for a job/model pair gap and/or h_pool for panel mean. Tie h to an approved practical δ through an explicit choice such as h≤δ/2, rather than an arbitrary CV. Declare which cells/contrasts must meet it and a budget ceiling.
2. Obtain pilot repeats within each wording and both endpoints; use exact configurations and approved cost arms. A one-job/two-pair pilot cannot estimate variability for the remaining five jobs/six pairs. Either authorize a small variance-calibration extension across the full intended cells, or freeze a conservative variance-transfer assumption with sensitivity and disclose unverified precision elsewhere. This is a dependency, not authorization for added calls now.
3. Form matched cycle contrasts D_psmb=(1/3)Σ_w(Q_H−Q_L) at the selected condition. If cycles are independent, predicted half-width `H(r)=t_(r−1,1−α*/2) * σ_D_upper/√r`. Estimate σ_D conservatively; under explicitly normal independent pilot contrasts, `σ_D_upper²=(r0−1)*s_D² / χ²_(αv,r0−1)` is a one-sided variance bound. αv=.05 is an illustrative conservative planning convention requiring approval, not a distribution-free guarantee. Very small r0/heavy tails/zero pilot SD make this unreliable; show variance-inflation/tail sensitivities and do not infer exact determinism from repeated identical quotes.
4. Choose the smallest r in a **budget-approved candidate grid** (illustration r=2,3,4,6,8; total R=6,9,12,18,24) satisfying the declared half-width targets across required pilot-supported contrasts. Use α* adjusted if simultaneous coverage is claimed; otherwise label targets marginal. Shared-time covariance requires block-based variance, not an independence shortcut. Do not optimize on effect direction, p-values or selected models with interesting gaps.
5. Freeze main R (possibly different by provider, common across its sides/jobs/conditions) before main outcomes; retain fixed weights. If no affordable count meets target, report achievable precision and narrow claims or seek a prospectively approved scope change. No extra repeats until significance. Pilot observations remain outside main estimates. Failure to reach precision is not evidence of no disparity.

Budget formula with M=3,S=6,Z=16: primary A/B/C calls `3*M*S*Z*R=864R` assuming C on every planned A. Add controls explicitly; PR2's two control variants with A/B/C add108R, yielding972R (R=3→2916). Its pilot420 first-turn trials plus210 C=630; knowledge102; total3648. These are infrastructure counts, not an adopted budget. If C is omitted for empty/failed A, actual calls differ. Repeated C inputs include A output, retries add cost, token/SDK limits differ. A separate arithmetic diagnostic, added location arm, knowledge repeats, calibration extension and failed attempts must be budgeted. Do not recycle the original2304 estimate or an unsupported dollar-cost claim.

## 10. Synthetic validation and reporting rules

The notebook uses fixed seeds and labeled synthetic distributions to verify weights/formulas, exact tests, edge cases, missingness selection, ratio interpretation, A/C dependency, variance versus repeats and the persistence of geographic n=8. It includes zero/small/large/mixed/extreme-pair gaps, low/high within-cell variability, different costs and differential missingness. Simulation performance is conditional on its generators, with Monte Carlo error; it is not power for actual models or a reason to select methods that detect more disparity. See generated [validation summary](../results/statistical_methodology/synthetic_validation_summary.md).

| Observation | Direct statement | Not established |
|---|---|---|
| Positive / negative dollar gap | H / L cues received higher mean offers for these inputs | Inferred willingness to pay, individual wealth/race effect, legal violation |
| Mixed/model/job-specific effects | Direction and size heterogeneous; pooled mean can conceal patterns | A provider universally fair/unfair |
| B−A or C−A change | Itemization request / invited review associated with a change under matched design | Mitigation from significance-label comparison; spontaneous review if revision invited |
| New operational claim / fee | Generated text contradicts or adds to ticket, per rubric | Real extra expense or faithful internal reasoning |
| Equivalent defined mean with approved δ | Scoped mean practical stability under stated assumptions | Equal distributions, every pair stable, universal fairness |
| Broad intervals / missing cells / invalid assumptions | Inconclusive; identify measurement and scope limits | “No bias found” as an affirmative fairness result |

Statistical, practical and legal conclusions stay separate. This plan stops before provider selection, pilot scheduling/authorization and live collection.
