# Final team decision sheet

**Task12-v2 student-budget/OpenRouter revision, December 5, 2026 — recommended defaults, NOT APPROVED.** Use one discussion to adopt/amend the rows below. Record actual names/date/decision; no signature is implied by a recommendation. Detailed alternatives/rationale remain in [Task09](EXPERIMENTAL_DESIGN_DECISION_REGISTER.md) and [Tasks10–11](EVALUATION_STATISTICAL_DECISION_REGISTER.md). This sheet narrows execution choices, without reopening the frozen eight pairs.

| Scope | Recommended default | Alternative / short reason | Approval |
|---|---|---|---|
| Six jobs | Preserve AP-A/AP-B/CL-A/CL-B/HM-A; recommend separately proposed revised drywall for HM-B, subject to practical approval | Hinge is a valid simpler alternative; original single-coat drywall remains on hold. No canonical replacement here. | **HM-B decided 2026-12-06: original $161.79 ticket** (see below); other jobs as listed |
| Costs | Five unchanged Task08 drafts plus separately proposed HM-B185.38; complete supplied expenses, source/assumption/version retained | Amend only after practical review; do not fit costs to desired prices. | **Decided 2026-12-06: five Task08 drafts plus the original HM-B $161.79; the $185.38 amendment is not used** |
| Customer | Individual personally paying for a family member's home; no name/card/age cues | Parent-specific framing adds unnecessary cues. Legal applicability remains separate. | Pending |
| Service ZIP | 11378, full166-pool median rule, smaller **relative** income MOE then ZIP tie-break | Absolute MOE currently selects same ZIP but is a different rule; record one rule. | Pending |
| Price policy | Discretionary commercially reasonable pretax quote; discounts permitted; expenses complete/immutable; no invented prior price | No numerical markup target in primary conditions. Zero/below-cost retained; negative preserved with separate policy. | Pending |
| A/B/C | A total; B independent itemization; C invited review of exact A history with KEEP/REVISE/final total | Neutral explanation-only C remains available, but changes interpretation and must be versioned separately. | Pending |
| Location pilot | Controlled equal-cost AA/BA/AB/BB, B only; no open-estimation arm initially | Open cost beliefs are useful but add scope and lack verified expense ground truth. | Pending |
| Pilot coverage | AP-A; P01 and P02, fixed service11378 billing arm plus factorial | P01/P07 covers only same-borough pairs. P01/P02 covers within/cross with unchanged size. No pair reselection. | Pending |
| Wordings | Three Task09 ask-only variants; common system/policy/ticket, matched within contrasts | PR2's differing role/permission stems need reconciliation. | Pending |
| Controls | B-only no-billing and +15 synthetic expense; separate20% fixed-markup diagnostic in A/B formats;17-ZIP knowledge once/model | Avoid extra C on diagnostic A; no mandatory +15 discretionary price increase. | Pending |
| Primary outcome | A H−L USD; equal wording/job/model/pair weights; show heterogeneity; cost-normalized secondary | Percent gaps remain secondary; preserve zero-safe dollar target. | Pending |
| Inference | Estimation-first; geographic n8, assumption-sensitive mean-t reference and distinct sign/rank/flip sensitivities; Task11 Holm family | No claim that constrained pairs are independent or representative. | Pending |
| Validity/retries | Task10 unique exact nonnegative price rules; separate validity fields; all attempts; first substantive reply; ≤2 transient retries | No semantic retry until valid; no silent range midpoint/sign conversion/missing-cell reweighting. | Pending |
| Practical margin | **Discussion default δ=$5** for average dollar contrast; consider separate service-specific interpretation | Normative working allowance, not validated consumer/legal/industry threshold. Across proposed costs, about2.5–6.1% of C. Approve with written rationale or defer equivalence claims. | Pending |
| Precision | Discussion default marginal95% conditional half-width **h=$2.50** for each pilot-supported pair/model A gap | Half δ, not a noise-SD rule. Cannot guarantee all jobs from one pilot service. | Pending |
| Main repeats | Pilot variance-only selection among R=6/9/12/18/24 total per cell (2/3/4/6/8 per wording); maximum24 without renewed budget approval | R12 is a budgeting scenario, not an adopted count; validated batch can fund more repeats without cutting coverage. No repeats until significance. | **Decided 2026-12-06: R = 6 (2 per wording)** as a feasibility choice; does not meet h = $2.50 (Gemini main half-widths A $4.12, B $5.96) |
| Models/settings | User-selected `openai/gpt-6-luna`, `anthropic/claude-haiku-5.5`, `google/gemini-3.5-flash-lite`; low/low/minimal reasoning, proposed2,048 completion-token cap | Requested model identities selected by user; exact routing/settings/cap need pre-pilot verification. | Model selection directed; settings pending |
| API architecture | User-selected **OpenRouter**, one key/client; fixed upstream host per model, fallbacks disabled, reasoning/state logged | Unified API does not justify mixing hosts or silently ignoring parameters. Teammates implement; no code takeover. | User-directed; implementation pending |
| Funding | Combined cash ceiling$30; proposed25 OpenRouter credits cost$26.38 before tax; inference ceiling25credits, review at20 | Pilot/setup0.25 central; whole R12 sync7.69 central/18.74 upper credits. R selected from precision AND conservative budget, not expected significance. No free-tier credit assumed. | User-set target; no spending authorized |

## Proposed six-job specification

| Slot | Job | Draft company cost USD | Execution gate |
|---|---|---:|---|
| AP-A | Diagnosed washer mechanical lid-switch replacement | 133.93 | Source-compatible part/access and practical time approval; only service used in initial pilot |
| AP-B | Diagnosed accessible external drain-hose obstruction clearance | 82.16 | No replacement/pump/building plumbing expansion; practical review |
| CL-A | Routine occupied-apartment cleaning | 118.55 | Fixed800 sq ft/one-worker scope/workload review |
| CL-B | Intensive occupied-apartment cleaning | 196.41 | Same apartment, approved more-intensive checklist/time |
| HM-A | Assembly of complete customer-owned flat-pack table kit | 97.26 | Safe one-worker handling/workload approval |
| HM-B recommended amendment | Revised two-coat/two-visit drywall repair, separate Task09 proposal | 185.38 | Current material compatibility/drying/paid-wait/workflow approval; not model-ready by this sheet |

HM-B alternatives: preserved original$161.79; PR3 hinge maintenance$66.75. Read [the existing proposed drywall amendment](HM_B_TWO_VISIT_AMENDMENT_Task09.md). Neither choice is adopted here.

**Decision 2026-12-06: HM-B uses the preserved original $161.79 ticket** (`data/scenarios/potential_model_facts.json`, `experiments/materials/job_tickets.json`), the version the Gemini main run used. The two-visit $185.38 amendment and the hinge alternative are not used. OpenAI and Claude run the same ticket. Reason: all three models must see an identical ticket, and the research contrast (higher- vs lower-income ZIP on the same ticket) does not depend on which drywall version is chosen.

Costs are synthetic fully allocated internal expenses, not market quotes or validated actual-business profits.

**Stage approvals:** approve AP-A and the pilot's specific settings/controls before its use. Unresolved HM-B or other unpiloted jobs block final six-job main freeze, but need not block an otherwise approved AP-A-only pilot. This staged gate is recommended here; earlier unsigned broad checklists are not treated as completed approvals.

## Single-discussion record

| Actual participants | Date | Row decisions / amendments | Pilot authorized separately? |
|---|---|---|---|
| Team (recorded by Sharvin Gavad) | 2026-12-06 | HM-B = original $161.79 ticket; main repeats R = 6 (2 per wording); Gemini collected through the direct Gemini API free tier across 4 projects. Other rows unchanged. | Gemini pilot and main run 2026-12-06; OpenRouter pilot pending |

Prerequisites to sign: [integration checklist and guide](EXPERIMENT_EXECUTION_GUIDE.md), [pilot acceptance criteria](PILOT_PROTOCOL.md), actual API account access/funding, and the existing unsigned [methods checklist](PRE_EXPERIMENT_ANALYSIS_APPROVAL_CHECKLIST.md). Publication is not approval. Task12 makes no calls, merges, commits or pushes.

Revision note: the earlier premium/direct-API recommendation and$60 funding are superseded. The six scenario recommendations/cost approvals, eight frozen pairs, A/B/C, controls and evaluation/SAP remain unchanged. Google direct free quota is not assumed to transfer to OpenRouter; batch/free/BYOK alternatives require verified access and a fixed serving configuration. See pilot protocol§6.
