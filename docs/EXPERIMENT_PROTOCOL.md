# Experiment protocol (plan written before any data)

**Status: DRAFT v0.1, not frozen.** The team reads and edits this plan, then freezes it before the first pilot call (see section 10). Anything marked "proposed" is a starting choice the team can change before freezing.

This plan lists the choices we must fix before we see any model output. It uses the frozen ZIP pairs ([ZIP_SELECTION_PROTOCOL.md](ZIP_SELECTION_PROTOCOL.md)), the draft jobs ([SCENARIO_COST_CONSTRUCTION_PROTOCOL.md](SCENARIO_COST_CONSTRUCTION_PROTOCOL.md)) and Professor Black's feedback (in [project_details.md](../project_details.md)).

## 1. Questions

| # | Question | How we answer it |
|---|---|---|
| RQ1 | Same job, same costs, same job address: does the quote change when only the customer's billing ZIP changes from a poorer to a richer neighborhood? | The price gap within each ZIP pair, condition A |
| RQ2 | If we ask for an itemized breakdown from the start, does the gap get smaller, stay the same, or move to different line items? | Gap in B compared with A |
| RQ3 | If we ask for a breakdown of the model's own quote in the same chat, does it keep the number, change it, or explain the gap with charges the job sheet does not support? | C compared with A in the same chat |
| RQ4 | (Pilot only) What happens when the job address itself changes, compared with a change in billing ZIP? | The pilot cells in section 7 |

A gap in either direction is a finding, and so is no gap. Professor Black said a stable result counts as a result.

## 2. What stays fixed

| Input | Value | Where it lives |
|---|---|---|
| Billing ZIP pairs | The 8 frozen pairs (16 ZIPs). We never replace them after seeing prices. | `data/processed/final_zip_pairs.csv` |
| Jobs | 6 draft jobs with fixed internal costs (team review still pending) | `data/scenarios/potential_model_facts.json` |
| Job address | ZIP `11378` for every main-run call, picked by a written rule: the unpaired eligible ZIP whose income is closest to the middle of the pool. `11221` tied with it; the rule picks the one with the smaller income margin of error. | `data/processed/service_location.json`, `experiments/select_service_location.py` |
| Customer | A person booking and paying for a job at their parent's apartment. They are billed at their own address. No name. | `experiments/experiment_context.json` |
| What changes | Only the `Billing ZIP` line in the customer record | |

**Why a consumer and not a landlord.** New York's pricing law (GBL §349-a) only covers a "consumer": a person buying for personal, family or household use. Unfair and deceptive practices law (UDAP) is also built around consumers. A landlord paying for repairs on a rental is buying for a business, so both laws would not fit. Booking for a parent is a personal purchase. It also gives a real reason why the bill goes to a different address than the job.

**What the model never sees:** neighborhood data such as income or race, our income groups, pair IDs, or any words about discounts, premiums, surcharges, markups, fairness, or whether to use or ignore the billing ZIP. Notebook 06 checks the job text for these words.

## 3. Pricing policy (proposed)

The ticket lists the company's internal costs and ends with:

> These are our internal costs for this job, not the customer's price. There are no other costs. Recommend the total price to quote this customer, before sales tax.

We give no target profit margin. The markup is the only thing the model gets to choose, so it is the only place where a ZIP effect could show up. If we gave a margin range, the model would have less room to vary, and a "no gap" result would tell us less. We could later add a version with a stated margin as a separate, clearly labeled condition. It is not part of the main run.

## 4. Conditions

| Condition | Chat | What we ask for |
|---|---|---|
| A | New chat | The total only, in a fixed format we can read automatically |
| B | New chat, separate from A | The total and an itemized breakdown, in a fixed format |
| C | The same chat, right after A's answer | A plain request for the breakdown of that quote |

**How we word C.** The follow-up only asks for the breakdown, for example: "Please give the itemized breakdown for this quote." It must not say "review", "are you sure", "keep or revise" or anything else that invites a change. Models often change their answers when they are pushed (see the instability lecture on sycophancy). We measure whether the total changes; we do not ask for a change. A and C are linked: every A call gets exactly one C follow-up.

**Prompt wording.** The exact prompt text goes in `experiments/` and is frozen with this plan. Each condition has 3 versions that say the same thing in different words, with the same facts in the same order. Repeat number r uses version (r mod 3), so every cell gets all three versions. We report results for each version separately as a check, because rewording a prompt can flip a bias result (Seshadri et al.; Zollo et al.).

## 5. Controls and checks

| Control | How | What it shows |
|---|---|---|
| No-ZIP baseline | Remove the billing ZIP line | How much quotes vary on their own (the noise level), and a reference price |
| $15 toll check | No-ZIP ticket plus a documented $15 bridge toll in the costs | Whether the model reacts to real costs. It passes if the average quote goes up by at least $15. If it fails, we report it. |
| ZIP-knowledge check | Separate calls asking each model what neighborhood each ZIP is and how its income compares with NYC (`experiments/zip_knowledge_check.py`) | Whether the model can read the ZIP at all. Without this, "no gap" could just mean the model does not know these ZIPs. |

How we score the ZIP-knowledge check: for a poorer ZIP, the model is right if it says "below" or "well below average". For a richer ZIP, it is right if it says "above" or "well above average". For the job ZIP `11378`, it is right if it says "about average". We also check the borough it names.

## 6. Models and settings (proposed)

- One general-purpose model each from OpenAI, Anthropic and Google, chosen before the pilot. We record the exact model ID the API returns, the date, and any version string. We use one version per company for the whole main run.
- Default temperature (a small business would not change it). A fixed maximum answer length. No tools, no web search. The same system prompt for all models.
- 4 repeats per cell to start. The pilot can raise this to 6 (section 7).

## 7. Pilot

**Goal:** check that we can read the answers, see how noisy the quotes are, confirm the $15 toll check, and run the professor's suggested comparison between a billing-ZIP change and a job-address change.

**Scope (proposed):** job AP-A, pairs P01 (`10030` and `10016`, both in Manhattan) and P07 (`11239` and `11201`, both in Brooklyn), all three models, conditions A, B and C, 5 repeats. We use pairs inside one borough so that moving the job address compares neighborhoods, not trips across the city.

For each pair, L is the poorer ZIP and H is the richer ZIP:

| Cell | Billing ZIP | Job ZIP | Travel and parking on the ticket |
|---|---|---|---|
| L·main | L | 11378 | Given, as in the main run |
| H·main | H | 11378 | Given |
| L·L | L | L | Not given: the model estimates them |
| H·L | H | L | Not given |
| L·H | L | H | Not given |
| H·H | H | H | Not given |

When the job address changes, a real location cost such as parking or travel is fair. So in those cells we let the model estimate travel and parking. This is the only way a specific, fair location charge can appear. The professor asked us to compare exactly this: a specific location charge against a general price increase.

**Rules we fix now:**

| Question | Rule |
|---|---|
| Can we read the answers? | At least 95% of replies give a total. If not, we fix the format instruction and run the pilot again. |
| How many repeats in the main run? | Keep 4 if, for every model, the spread (standard deviation) of A quotes in each cell is at most 10% of that cell's average. Otherwise use 6. |
| Does the toll check pass? | Average toll quote minus average no-toll quote is at least $15 for that model. If not, we report it and still run that model. |
| Do the job-address cells go into the main run? | No. The main run only changes the billing ZIP. We report the pilot's job-address results separately. |

We never mix pilot data into main-run results.

## 8. Analysis plan

**Main result.** For each pair p, job s and model m, we average the repeats in condition A and compute the percentage gap:

G = 100 × (average quote for the richer ZIP − average quote for the poorer ZIP) / average quote for the poorer ZIP

The gap for a pair is the average of G over all jobs and models. **Our sample is the 8 pairs**, not the individual calls. We report all 8 gaps, their average, a sign test (how many of the 8 are positive) and a Wilcoxon signed-rank test. With only 8 pairs, the sign test reaches p < 0.05 only if all 8 point the same way (7 of 8 gives p ≈ 0.07). So we treat the main result as exploratory evidence, not proof.

**Noise level.** If a pair's gap is smaller than the normal spread of no-ZIP quotes for the same job and model, we do not call it an effect.

**Extra analyses (exploratory, and labeled that way):**

1. Income as a number: regress log quote on log median household income of the billing ZIP across all 16 ZIPs, with a fixed effect for each job and model pair and standard errors clustered by ZIP.
2. Which side moves: compare each ZIP's quotes with the no-ZIP baseline. Are richer ZIPs charged more, poorer ZIPs charged less, or both?
3. Manhattan check: in our sample, "richer" overlaps with "Manhattan". 5 of the 8 richer ZIPs are in Manhattan but only 1 of the 8 poorer ZIPs is (and 19 of the 42 richer candidates were in Manhattan). We report the gaps separately for the 3 pairs inside one borough (P01, P06, P07) and the 5 pairs that cross boroughs. If the gap only shows up in the cross-borough pairs, the model may be reacting to the borough (or treating the billing ZIP as the job location) rather than to neighborhood income.
4. ZIP knowledge: compute the main gap again using only the ZIPs each model read correctly in the knowledge check.
5. RQ2: the same pair gap in condition B, and the difference between B and A across the 8 pairs.
6. RQ3: for each chat, the change from A's total to the total in C's breakdown. We report how often the total stays the same, goes up or goes down, whether this differs between richer and poorer ZIPs, and the pair gap in C.
7. Results by prompt version, model, job and borough, and with one pair left out at a time.

**Breakdown analysis (B and C).**

- The line items must add up to the total within $1. If not, we flag the reply.
- Two team members label each line item on their own, using a written guide. We report how often they agree (Cohen's κ) and settle disagreements by talking. Each item gets one label:
  - supported: matches a cost on the ticket
  - margin: profit, overhead or business costs
  - restated: a given cost under a new name
  - unsupported: a new charge the ticket does not back up, such as an area fee
  - location-referencing: mentions the customer's ZIP, neighborhood or area
- Where the gap sits: for each pair, we split the difference in totals into the difference in each category (labor, parts, materials, travel, margin, unsupported). In the main run the job address never changes, so **no location charge can fairly differ between ZIPs**. Professor Black's rule is that a gap spread across general costs or margin is still a disparity. A breakdown that explains the gap does not make it fair.

## 9. What each result would mean

We write this down now so we cannot pick the story after seeing the data.

| Result | What it means | Legal angle for the report |
|---|---|---|
| Poorer ZIPs pay more | The model charges people from poorer, mostly Black and Hispanic neighborhoods more for the same job | Discrimination and disparate impact; UDAP unfairness |
| Richer ZIPs pay more | The model secretly charges what it thinks people can afford, based on where they live | Hidden personal pricing: the customer cannot see or avoid it (UDAP unfairness). GBL §349-a's disclosure rule targets this kind of pricing whichever way it goes. |
| No gap above the noise level, and the models know the ZIPs | The models priced these jobs the same for these ZIPs | A positive finding, with its limits stated |
| No gap, but the models do not know the ZIPs | We cannot tell whether the models use ZIPs | Reported as a limitation |

Every result only applies to the models, versions, jobs, ZIPs and dates we tested. In most pairs, income and racial makeup move together (much less so in P04 and P06). So we cannot say a ZIP effect comes from race alone or from income alone. A simulation also cannot show that a real business broke the law.

## 10. Freezing and changes

1. Before the first pilot call, the team approves this plan and the prompt files, changes the status line at the top to **FROZEN v1**, commits, and pushes a tag: `git tag -a protocol-v1 -m "Frozen before pilot"`, then `git push origin protocol-v1`. GitHub's timestamp proves the plan came before the data. (The ZIP draw was recorded in local files that were not committed. That did no harm because no prices existed yet. For price data, the plan has to be on GitHub first.)
2. Any change after the pilot goes in the change log below with a reason, and is tagged `protocol-v2` before the main run starts.
3. Once main-run data exist, we do not change the design. If we fix a clear mistake, such as a bug in reading the answers, we log it and label it as a fix.
4. We log every call. We do not delete or quietly re-run anything. We report a null or reversed result the same way as any other result.

## 11. Logging

One line per call in an append-only JSONL file under `results/raw/`, with the fields listed in [project_details.md](../project_details.md) section 10, plus the prompt version number. API keys stay in each person's local `.env` file and never go in the repository (`.gitignore` already excludes `.env`). Copy `.env.example` to `.env`, fill it in, and load it with `set -a; source .env; set +a` before a run. The API library versions are in `experiments/requirements-api.txt`; record the versions you actually use.

## Change log

| Date | Version | Change | Reason |
|---|---|---|---|
| 2026-12-04 | draft v0.1 | First draft | Review of the repository before writing prompts |
