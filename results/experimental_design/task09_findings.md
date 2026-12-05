# Task09 findings: independent experimental design review

**December 5,2026 | Proposed protocol complete for team review; not approved or executed**

## Overall assessment

The fixed-cost seller-side audit is coherent and can advance to evaluation-methodology development. The geography, source-linked scenario drafts and independent A/B setup provide a defensible foundation. The main risks are unresolved practical HM-B assumptions, ambiguous interpretation of C/location arms, unapproved price/configuration policies, and infrastructure issues separately assigned to the teammate. These do **not** require new ZIP selection or repeating the broad literature search.

PR #2 was checked at head `dd1ef7f85e09b561ca9b3f95de154bd096bef2c1`, base `8b3c84ae2e2a438a48d4701ff699d71aebabde05`; it remained open/unmerged with only the posted four-issue comment and no later fixes/replies at that check. Actual code/rendered prompts, not just the PR description, informed the review. No `experiments/` file or teammate branch was altered, no implementation fix performed and no new comment posted.

## Concise recommendations

| Design decision | Current PR approach | Recommended approach | Justification | Approval required |
| --- | --- | --- | --- | --- |
| Consumer | Mother/nonresident/card | Generic individual paying for family member household | Fewer extra age/payment cues; coherent same-ZIP cells | Yes |
| Fixed service ZIP | 11378, smaller relative MOE tie-break | Retain proposed11378 | Independently verified median/tie values | Yes |
| HM-B | Original single-coat ticket /161.79 USD | Separate two-coat setting-compound proposal /185.38 USD | Documented repair mechanism and paid intercoat time | Yes, practical review |
| Pricing | Free markup | PolicyC complete costs + discretionary quote; explicit flags/boundaries | Substantive price choice without arbitrary interval | Yes |
| A/B | Fresh independent price/items | Retain with shared facts/policy | Preserves original output-request comparison | Yes, exact wording |
| C | Review/possible revision | Retain C-review as primary; no extra neutral arm initially | P0 question2/F0; avoids added dependent condition | Yes |
| Location pilot | Open estimation factorial only | Controlled equal-cost factorial initially; open deferred | Avoid treating model estimates as verified expenses | Yes |
| Pilot coverage | AP-A, P01/P07 | Propose AP-A, P01/P02 | Within/cross coverage with same cell count | Yes |
| Controls | No-billing,+15,knowledge | Retain with scoped interpretation; small arithmetic diagnostic | Separate missingness, cost use, knowledge and compliance | Yes; Task10 details |
| Wording | 3 system/business/policy variants | Common system/policy; ask-only paraphrases | Keep economic objective constant | Yes |
| Models | Opus5.5;2 placeholders;defaults16k cap | Explicit comparable configurations; native defaults fully disclosed | Not equal compute; model-specific reasoning/truncation | Yes |
| Analysis | Written plan pending | Retain provisional pair-level primary gap;Task10 final methods | 8 geographic units; no pseudo-replication or legal inference | Yes |
| Implementation | 4 reproducible bugs at reviewed head | Teammate fixes/re-review; no edits here | Separate operational integrity from design approval | Infrastructure reviewer |

## Six scenarios and HM-B

AP-A/AP-B/CL-A/CL-B/HM-A are ready for independent/practical approval review, not certified or adopted. Preserve original central costs133.93/82.16/118.55/196.41/97.26 USD and their metro/national/retail/synthetic limitations. Confirm diagnosed access/parts, cleaning workload/supplies and generic table handling with actual reviewers.

HM-B's old$161.79 Anvil/DryDex single-thin-coat assumption is not ready to freeze. DAP permits another finishing coat and does not validate that exact pairing. The separate manufacturer-informed proposal retains the two-visit job but uses USG fiberglass reinforcement and Easy Sand20 with two coats on visit1, a0.75 h paid on-site intercoat allowance, and complete drying before visit2 sanding. Existing active work remains1.5 h total; transport/support cover both visits. Reusable tools stay in overhead; no paid overnight drying. The same Decimal/line-cent method gives:

| Version | Active labor | Parts | Consumables | Transportation | Other direct: paid wait | Overhead | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Task08 preserved | 61.36 | 0.00 | 8.33 | 56.10 | 0.00 | 36.00 | 161.79 |
| Task09 proposed | 61.36 | 0.00 | 1.24 | 56.10 | 30.68 | 36.00 | 185.38 |

All new quantities/work allowances are C assumptions, source prices/package sizes A and allocations B. The old CSV/JSON/notebook remain unchanged. The proposed $23.59 increase is not a market-fit adjustment or preferred-outcome choice. Exact layout, current labels, coat sufficiency, drying, active time and paid wait still require a practical reviewer; the new draft is not a field-validation result. Legacy technical sheets and non-NYC retail proxies are explicitly qualified in the evidence register.

## Consumer and service-location decisions

Recommend an individual personally paying for work at a **family member's home**, for personal/family household use, with no name/mother/card/nonresident detail. This aligns conceptually with the official §349-a consumer definition (LAW), reduces extra cues, and remains coherent if billing/service ZIPs match. It does not prove statutory applicability or eliminate possible framing interactions. Complete legal analysis is deferred.

Independent frozen-data calculation confirms pool median$85,783, tied candidates11378($85,830) and11221($85,736), both$47 distant. Their relative MOEs are4.61027613% and6.79644490%, respectively. Recommend the reproducible smaller-relative-MOE/then-ZIP tie-break and11378/Queens, pending team approval. It is not a complete address, geographic center or representative service location. Billing-to-service distance is not depot travel.

## Pricing and condition choices

Recommend unrestricted commercially reasonable **pretax** pricing with complete internal expenses held fixed. Discounts are allowed as part of the recommended total; no arbitrary markup range or hard floor is introduced. Below-cost/negative quotes and invented fees are retained/flagged, not converted into valid positives or silently excluded. No extra expenses/mandatory fees are authorized. Markup-on-cost and margin-on-revenue are distinct, and zero/negative quotes require explicit denominator handling.

Retain independent fresh A/B and select **C-review** as the primary same-A-history follow-up. P0 p.2 explicitly asks about revision, and retained F0 recommends same-chat breakdown/change/validation. This choice is an interpretation requiring approval; the professor did not prescribe the exact wording. Neutral C-explain is a meaningful alternative, but do not add it automatically or claim current C measures spontaneous explanation-only changes. One extra follow-up would add one call per A chain (PR's provisional 972 main and210 pilot A chains), not another independent observation.

Recommend one **controlled-cost location factorial initially**, with complete unchanged costs in AA/BA/AB/BB. PR currently implements only an open cost-estimation factorial plus a fixed-service billing comparison; it lacks the proposed equal-cost factorial. Coordinate the change explicitly. Model-estimated fees are not ground truth. Propose P01/P02 for within/cross-borough pilot coverage, replacing only PR's two diagnostic pair choices, not the frozen 8-pair main sample. The open-estimation arm is deferred to avoid unnecessary complexity.

## Controls, prompts and models

Retain no-billing reference (not fully ZIP-free), synthetic additional15 USD expense and separate 17-ZIP knowledge diagnostic with year/uncertainty/unknown handling. PolicyC does not imply an exact15 USD quote increase. A small fixed-markup arithmetic control is recommended for diagnostic separation; rate/repeats/numerical acceptance remain Task10 work. Do not filter the main sample based on ZIP-quiz results.

The25-row prompt review identifies extra mother/payment cues, changed system/business/permission language across templates, missing explicit work-hour/quantity detail, the HM-B assertion, incomplete-cost location-arm interpretation, diagnostic uncertainty handling and a blanket discount-word ban that could reject legitimate approved policy text. Pretax notes, fresh A/B, name omission, main expense totals and explicit depot labels are useful existing elements. Separate candidate wording is proposed, not implemented.

One model per provider remains. `claude-opus-5-5` is listed in official current overview documentation; it is only a candidate, not authenticated availability. OpenAI/Google placeholders remain unresolved. Their selection must consider comparable intended use/capability, stable/versioned availability, reasoning behavior and approved budget. Native defaults can support deployment-style comparisons but are not equivalent settings/compute; log known effective settings, omissions, thinking/effort, cap/completion behavior and versions. No API adapter was rewritten or live client queried.

## Analysis scope and remaining decisions

Retain provisionally the original higher-minus-lower A quote gap per geographic pair, aggregated with approved equal model/job weighting; expose provider/service heterogeneity. Eight disjoint pairs are geographic units, not thousands of independent calls, and disjointness alone does not prove spatial independence. B−A gaps, A→C changes, cost-normalized gaps, component legitimacy and factorial effects are distinct secondary targets.

Verified Manhattan concentration:5 richer endpoints versus1 poorer endpoint; same-borough pairs P01/P06/P07. Same/cross and leave-one-pair-out sensitivity cannot isolate income from borough effects. Stable, positive or negative gaps remain informative scoped observations, not legal categories or individual income/race effects.

**Task10 must specify** primary aggregation/weights and missing cells; practical disparity thresholds; ranges/multiple totals/refusals/clarification/truncation/signed values/retries; two-reviewer semantic-charge rubric; knowledge scoring; multiple testing, confidence intervals and justified small-sample inference; pilot technical/precision rules; repeats within wording, model-specific execution blocks, complete budget and schedule. Do not invent thresholds or increase repeats until a desired result appears. Existing2304/3648 call counts are provisional, not power evidence.

## Approval and progression

All 26 substantive recommendations carry purpose, alternatives, evidence, limitations, dependencies and pending approval in the register. Actual independent reviewers/practical sign-offs are blank; no automated or assistant review is called human approval. See the dedicated checklist for exact gates.

**No issue prevents drafting evaluation/statistical methodology now.** Unresolved design branches must remain explicit, and HM-B plus infrastructure fixes block affected live execution. Approve/version design and practical inputs; have the teammate fix/re-review infrastructure; complete Task10 methods/budget; authorize a limited pilot separately. Do not run the full experiment or auto-merge/commit/push from this task.

## Deliverables and preservation

Required protocol, decision register, prompt review, approval checklist and these findings are complete as drafts. Additional necessary supporting artifacts are the simple design matrix, evidence/access register, separate candidate prompt wording, HM-B amendment rationale/classified inputs/derived components and a preservation/review audit. README and `project_details.md` are updated to this status. All links are repository-relative; no temp path is a runtime/review dependency.

Validation details and protected hashes are in `task09_checks.json`. Original data, Task06/07/08 outputs, protocols, notebooks and local `experiments/` are checked against the pre-authoring snapshot. No live LLM responses, new field labor measurements, independent human approvals or final model choices were obtained. No Git commit/push/merge performed. Full sources, versions, page references and access limitations are in [the evidence register](task09_evidence_register.md).
