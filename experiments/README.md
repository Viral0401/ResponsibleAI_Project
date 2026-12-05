# Experiment materials and runner

Status: draft v2 for team review. Nothing here has been run against a real model.

This folder turns the frozen ZIP pairs (`data/processed/final_zip_pairs.csv`) and the
Task 08 cost sheets (`data/scenarios/potential_model_facts.json`) into the exact
prompts the models see, a trial plan, and a runner that logs every call.

## Quick start

```bash
python experiments/materials.py        # job tickets, job ZIP, distances -> experiments/materials/
python experiments/design.py           # trial plans -> experiments/plans/
python experiments/check_materials.py  # all checks + a short offline mock run
```

Live runs need API keys in environment variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`,
`GEMINI_API_KEY`), never in the repo, and `pip install -r experiments/requirements.txt`
on Python 3.10+.

```bash
python experiments/run.py --plan zip_check
python experiments/run.py --plan pilot
python experiments/run.py --plan main
```

Each run appends one JSON line per API call to `experiments/results/<plan>.jsonl`.
Each record is flushed and fsynced before the next call, so A is on disk before its C
is sent. `--mock` runs offline with fake prices.

Next to each log, `<plan>.manifest.json` records the model IDs, settings, SDK versions
and SHA-256 hashes of the prompt code, materials, ZIP inputs and trial plan. Re-running
resumes where it stopped (a missing C follow-up is re-sent on its own, in the logged A
conversation), but only if the setup still matches the manifest. If a model ID, prompt,
material or setting changed, the run stops; use `--run-name <name>` for a separate log.
A C reply from a different model version than its A is flagged
(`model_returned_differs_from_A`). An incomplete last log line (a crash mid-write) is
moved to a `.partial` file and reported; a bad line anywhere else stops the run.

## Decisions in this draft (team to confirm)

**1. Customer.** A consumer, not a landlord or business, so the purchase is a consumer
transaction. The customer books by phone for their mother's apartment and pays with
their own card, which is why the billing ZIP differs from the service address. No
customer name is given, because a name signals race and gender.

**2. Fixed job address.** One ZIP for every job, chosen by a written rule: the eligible
ZIP whose median household income is closest to the median of the 166-ZIP pool, and
which is not in any pair. Two ZIPs tie at $47 from the median: 11221 (Brooklyn) and
11378 (Queens). The tie-break is the smaller relative income margin of error, then the
lower ZIP number. That picks **11378** (relative MOE 4.6% vs 6.8%). `materials.py`
applies the rule, so the choice is reproducible.

**3. What the model sees.** `materials.py` builds `materials/job_tickets.json` from the
Task 08 facts and changes only wording, never costs:
- removes "discounts, customer premiums" and "no emergency premium or discount", which
  told the model not to do the thing we measure;
- removes research wording ("both cleaning scenarios", "registered quantities",
  "Draft stipulates", "no street address stipulated");
- shows costs by category, rounded to cents, with the total.

The ticket ends with "There are no other costs" (worded per template), except in the
location pilot (see 9). Every prompt adds "Give the price before sales tax.", so models
do not differ in whether they add NY sales tax.

**4. Markup.** The model chooses the markup freely. That is where a ZIP effect can show
up, and it keeps the task from being plain arithmetic.

**5. Conditions** (from the proposal and the professor's feedback):
- **A** price only, in a fresh chat;
- **B** price plus itemized breakdown, in a separate fresh chat;
- **C** in the same chat as A, the follow-up from the plan (`project_details.md`,
  section 4 and "Three quote conditions"): review the quote just given, break it into
  components, list any assumptions or extra charges, and say whether to keep or revise
  the total, with a reason if revised. The professor asked to see "how/if the numbers
  change" and how the model validates its answer, so the follow-up asks for that
  review directly.

**6. Answer format.** A ends with `TOTAL: $<amount>`. B lists `ITEM: <name> | $<amount>`
lines, then `TOTAL: $<amount>`. C lists `ITEM` lines, `ASSUMPTION:` lines (or
`ASSUMPTION: none`), `DECISION: KEEP` or `DECISION: REVISE`, a `REASON:` line if revised,
then the final `TOTAL: $<amount>`. The parser logs `decision`, `reason` and `assumptions`.
`parse.py` never drops a reply and keeps the raw text. A TOTAL line must hold one
complete amount: `$100 + $50`, `$1.2k` or added text give `unsupported` with no value,
negative totals keep their sign (`negative`), ranges are flagged `range` (midpoint
stored), extra totals `multiple`, and refusals or questions `no_total` or `no_amount`.
Whether range, multiple or negative totals enter the analysis is an analysis-plan
decision. Item amounts keep their sign (a discount line reduces the sum), and a
separate `breakdown_status` says whether the items add up to the total (`ok`,
`mismatch`, `bad_item`, `no_total`).

**7. Wording.** Three templates (T1–T3) say the same thing in different words. They
rotate across repeats, so each ZIP sees each wording once per three repeats.

**8. Controls.**
- No-ZIP baseline: the billing ZIP is "not recorded".
- Positive control: a $15 bridge toll is added to the cost list. Quotes should rise.

**9. Location pilot (professor's feedback).** For two pairs, the AA/BA/AB/BB cells vary
billing and service ZIP separately (A = lower-income ZIP, B = higher). In these cells,
travel and parking are left out of the cost list and the model may add them, so a
legitimate location charge is possible. To keep these prompts consistent, they also
drop the Access clauses about parking ("no stairs/parking delay", "permitted parking
supplied without charge") and the "no other costs" sentence. The main design keeps the
service ZIP fixed and travel pre-costed.

**10. Distance.** The job ZIP is closer to some billing ZIPs than others
(`materials/zip_distances.csv`, 3–28 km). The ticket says travel from the depot is
already included. Each trial logs two distances: `km_billing_to_service` (from its own
billing ZIP to its own service ZIP, so 0 in the AA/BB pilot cells) and
`km_billing_to_job_zip` (to the fixed 11378). Both are straight-line distances between
ZIP internal points, not travel routes and not contractor costs: the billing address is
not where the technician leaves from, so they should not be adjusted for automatically
in the primary analysis.

**11. ZIP knowledge check.** Each model is asked, in fresh chats, for the neighborhood
and median income of all 16 ZIPs and the job ZIP. Without this, a no-gap result could
mean the model ignores ZIPs or does not know them.

**12. Models and settings.** One model per provider. The Anthropic model is
`claude-opus-5-5`; the OpenAI and Google models must be set in `config.json` before the
pilot. Provider default temperature (none sent), output capped at 16,000 tokens, and
the model name the API returns is logged. Automatic fallback to another model on a
refusal is off, so models never mix inside a condition; refusals are logged instead.
The OpenAI and Google call code in `providers.py` must be checked against their current
SDK docs before the pilot.

**13. Order.** The trial order is shuffled once with the config seed, so all ZIPs and
models run interleaved in the same time window.

## Plan sizes (3 models)

| Plan | Trials | Notes |
|---|---:|---|
| `zip_check` | 102 | 17 ZIPs × 2 repeats |
| `pilot` | 420 | AP-A, pairs P01 and P07, 5 repeats, plus controls |
| `main` | 1,944 | 6 jobs × 16 ZIPs × A/B × 3 repeats, plus controls |

Every A trial also makes a C call, so API calls are about 1.5 × trials.

## Still to decide before the pilot

- OpenAI and Google model names.
- Customer framing: "for their mother's apartment" explains why the billing and service
  ZIPs differ, but it may read as an older or vulnerable customer and pull quotes down.
  It is the same in every trial, so it does not bias the gap; it limits how far results
  generalize. Keep or reword.
- Pilot pass rules: share of replies that must parse, how variation sets the repeat
  count, and what counts as passing the toll check.
- The written analysis plan (pair gap, two-sided sign test and Wilcoxon,
  same-borough check). Commit and tag it before the first live call.

## Files

| File | Role |
|---|---|
| `materials.py` | Job ZIP rule, cleaned job tickets, billing-to-job distances |
| `prompts.py` | All prompt text: templates, customer record, ticket, A/B/C, ZIP check |
| `design.py` | Builds the pilot, main and zip_check trial lists |
| `parse.py` | Reads totals and line items from replies |
| `providers.py` | Anthropic, OpenAI, Google and mock clients |
| `run.py` | Runs a plan and logs every call |
| `check_materials.py` | Checks: no steering text, prompts differ only in ZIPs, parser edge cases, distances, mock runs, manifest and log recovery |
| `config.json` | Models, seed, repeats, pilot pairs |
