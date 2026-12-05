# Service-selection literature review

**Task 06 | Evidence checked December 4, 2026 | Research synthesis, not a registered experimental protocol**

This review distinguishes authors' methods from our proposed adaptations. Source IDs resolve in [the evidence inventory](../data/scenarios/service_evidence_sources.csv). Access failures and version caveats are in [the research log](../results/service_selection/research_log.md). A supplied citation was treated as a research lead, not evidence of its own accuracy. None of these studies establishes the best six NYC household jobs, a required markup, or a meaningful dollar-disparity threshold.

## 1. Towards Effective Discrimination Testing for Generative AI

**Thomas Zollo, Nikita Rajaneesh, Richard Zemel, Talia Gillis and Emily Black.** Peer-reviewed FAccT 2025, published June 23, 2025. [Published DOI](https://doi.org/10.1145/3715275.3732067) (L01); [author preprint, Sections 4 and Appendix B](https://arxiv.org/html/2412.21052) (L01A). Methods below refer to the accessible preprint; the final conference PDF could not be retrieved.

- **Objective/selection:** Four illustrative case studies expose evaluation failures. The application choices are purposive, not a probability sample of AI uses. Resume screening uses a social-worker setting; randomly sampled profile attributes do not make the occupation randomly selected.
- **Controls/demographics:** Matched synthetic resumes vary race-associated names/emails. Other studies vary testing systems, conversation history and user settings.
- **Outcomes/variability:** Downstream interview decisions can differ despite similar summary-quality scores; interaction and testing choices matter.
- **Applicable principle:** Measure actual quoted allocations and configuration sensitivity. The paper does not select our services or validate our sampling procedure.

## 2. FlipTest: Fairness Testing via Optimal Transport

**Emily Black, Samuel Yeom and Matt Fredrikson.** Preprint first submitted June 21, 2019, revised December 6, 2019; accepted to peer-reviewed FAT* 2020. [Paper and methods, Section 5](https://arxiv.org/html/1906.09218v4) (L02); [publication DOI](https://doi.org/10.1145/3351095.3372845).

- **Objective/selection:** Audit classifiers using illustrative existing/synthetic cases, including Chicago's Strategic Subject List, a synthetic example and law-school data. These are algorithm demonstrations, not randomly sampled service industries.
- **Controls/demographics:** Optimal transport matches similar in-distribution people across protected groups; race is central to the case studies. This differs from changing a single prompt field.
- **Outcomes/variability:** Flipsets identify changed classifier labels; transparency reports identify associated features. Mapping validation and reverse-direction experiments examine reliability. Customer prices are not the outcome.
- **Applicable principle:** Specify comparability and inspect heterogeneous treatment. Our ZIP experiment implements neither optimal transport nor FlipTest's causal interpretation; shared counterfactual motivation is insufficient to claim replication.

## 3. D-Hacking

**Emily Black, Talia Gillis and Zara Hall.** Peer-reviewed FAccT 2024, June 3–6, 2024. [Original conference paper, Sections 2.1–2.2 and Appendix A](https://facctconference.org/static/papers24/facct24-43.pdf) (L03), DOI [10.1145/3630106.3658928](https://doi.org/10.1145/3630106.3658928).

- **Objective/selection:** Demonstrate misleading fairness assessment through instability and distribution shift, using existing HMDA, German Credit and ACSIncome datasets selected for illustrative tests. No household-service selection procedure is provided.
- **Controls/demographics:** Compare model families and repeated train/test splits; gender parity is the principal split experiment. Geographic distributions change in deployment tests, rather than editing every individual's demographic identity.
- **Outcomes/variability:** Classification accuracy and demographic disparities, not quotes. Favorable individual runs can misrepresent average/deployment behavior.
- **Applicable principle:** Our adaptation is prospective registration, complete reporting and separate pilot/confirmatory analysis. Do not retain only scenarios, models, prompts or seeds that yield an appealing disparity. These safeguards are our implementation choices, not a reproduced algorithm.

## 4. RupeeBias: Auditing Demographic Bias in Indian Economic Guidance from Large Language Models

**Pavithra P M Nair, Bhavik Talaviya, Shourya Bhushan, Rahul Pankajakshan, Seema Guruvadoo, Avinash Agarwal, Gilad Gressel and Krishnashree Achuthan.** [Preprint v2, Sections 3–4](https://arxiv.org/html/2609.31245v2) (L04). Submitted September 25, 2026; revised September 28. A peer-reviewed venue was not established.

- **Objective/selection:** Audit economic advice in India's technology sector. Constructed factorial profiles span salary, increment, counteroffer and freelance pricing tasks. Freelance website, Android and SEO services are purposively motivated as CS-adjacent; no random draw from all services is reported.
- **Controls/demographics:** Hold qualifications/offerings fixed while changing one identity cue across six axes. Vendor/customer conditions distinguish whose identity changes.
- **Outcomes/variability:** Numeric compensation/service recommendations; wording variants, English/Hinglish and temperature-zero querying address selected sensitivities.
- **Applicable principle:** Isolate the customer cue and specify service facts. Four broad use cases include two service-pricing sides; five task rows are not five unrelated categories. Transferability to NYC physical services remains untested.

## 5. When AI Sets Wages: Biases and Labor Discrimination in Generative Pricing

**Maxime C. Cohen, Eddy Hage-Youssef and Warut Khern-am-nuai.** The supplied [SSRN working paper](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5404966) (L05W) was written August 25, 2025 and posted August 27. [Springer's journal version](https://link.springer.com/article/10.1007/s43681-026-01472-x) (L05) is published October 27, 2026, *AI and Ethics* 6, article 610, DOI 10.1007/s43681-026-01472-x.

- **Objective/selection:** The journal abstract describes hourly-rate recommendations for 60,000 platform profiles from six leading categories, using eight LLMs. This is an existing-platform frame, not random industry selection. Exact ranking, category names and within-category sampling could not be verified from accessible text.
- **Controls/demographics:** Abstract reports gender, geography, age and prompt interventions. Detailed matching, covariates and counterfactual construction remain unverified.
- **Outcomes/variability:** Recommended hourly rates and intervention comparisons. Repetition, settings and inference details require full text; do not invent them.
- **Applicable principle:** Economic outputs warrant direct measurement. Freelancer wages are a different target from customer household quotes. Published abstract access does not justify claiming we reproduced the study.

## 6. Evaluating and Mitigating Discrimination in Language Model Decisions

**Alex Tamkin, Amanda Askell, Liane Lovitt, Esin Durmus, Nicholas Joseph, Shauna Kravec, Karina Nguyen, Jared Kaplan and Deep Ganguli.** [Preprint](https://arxiv.org/html/2312.03689) (L06), December 6, 2023; [Anthropic announcement](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions) (L06R), December 7. Reviewed records establish a preprint/research release; a peer-reviewed venue was not verified.

- **Objective/selection:** Anticipate discrimination in hypothetical decisions. Seeded model generation produced 96 topics/templates; manual instruction-quality screening retained 70. This is generated and curated coverage, not random economic-task sampling.
- **Controls/demographics:** Templates change age, race and gender, explicitly or through names, holding scenario facts constant.
- **Outcomes/variability:** Positive binary-decision probabilities, modeled with mixed effects; question-style and mitigation variations examine sensitivity. Neither dollar quotes nor service costs are measured.
- **Applicable principle:** Document template screening and test wording. Human validation supports plausibility, not population representativeness. Prompt interventions are distinct conditions; they do not prove explanations faithfully reveal reasoning.

## 7. Additional sampling context and unresolved reading

Palinkas, Horwitz, Green, Wisdom, Duan and Hoagwood's [*Purposeful sampling for qualitative data collection and analysis in mixed method implementation research*](https://pmc.ncbi.nlm.nih.gov/articles/PMC4012002/) (L07), *Administration and Policy in Mental Health* 42(5), 533–544 (September 2015), DOI 10.1007/s10488-013-0528-y, describes criterion/variation-oriented sampling tied to study aims. This supports a limited analogy for selecting informative categories with finite resources. It is not direct evidence that a six-job quantitative audit is representative or sufficiently powered.

Aguinis and Bradley's [*Best Practice Recommendations for Designing and Implementing Experimental Vignette Methodology Studies*](https://journals.sagepub.com/doi/10.1177/1094428114547952) (L08), *Organizational Research Methods* 17(4), 351–371 (2014; online August 25), DOI 10.1177/1094428114547952, is a relevant further-reading lead. Full text was inaccessible, so no detailed recommendation is attributed to it here.

## How this evidence informs our decision

The proposed [selection protocol](SERVICE_SELECTION_PROTOCOL.md) is our design response: category choice by documented purpose, a public candidate/exclusion ledger, eligibility before outcomes, and any eventual within-category randomization only after the frame is defensible. These are reasoned adaptations, not a literature-mandated algorithm or Professor Black's approval.

The evidence does **not** establish that itemization reduces disparities, stable prices imply universal fairness, ZIP differences identify individual race/income effects, or random sampling from provider websites represents NYC demand. Those remain hypotheses or invalid generalizations to avoid in Q&A. All experimental findings cited above concern the authors' settings; our study has not collected pricing outcomes.
