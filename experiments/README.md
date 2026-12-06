# Experiment materials and runner

Status: draft v3 for team review. It follows the proposed Task09–12 design on `main`
(`docs/FINAL_TEAM_DECISIONS.md`, `docs/PILOT_PROTOCOL.md`), with one exception: Google
runs through the Gemini API free tier (see Models). Nothing here is approved, and
nothing has been run against a real model.

This folder turns the frozen ZIP pairs (`data/processed/final_zip_pairs.csv`) and the
Task 08 cost sheets (`data/scenarios/potential_model_facts.json`) into the exact
prompts the models see, a trial plan, and a runner that logs every call.

## Quick start

```bash
python experiments/materials.py        # job tickets, job ZIP, distances -> experiments/materials/
python experiments/design.py           # trial plans -> experiments/plans/
python experiments/check_materials.py  # all checks + offline mock runs, no API calls
```

Live runs need two keys in environment variables, never in the repo:
- `OPENROUTER_API_KEY` for the OpenAI and Anthropic models;
- `GEMINI_API_KEY` for the Google model. Create it in Google AI Studio.

They also need `pip install -r experiments/requirements.txt` (the `openai` package, used for
OpenRouter). Run the plans in this order:

```bash
python experiments/run.py --plan smoke       # 3 non-pricing READY calls
python experiments/run.py --plan zip_check   # ZIP knowledge check, 51 calls
python experiments/run.py --plan pilot       # 342 calls
```

`main` is refused until the repeat count is chosen after the pilot and HM-B is approved.

## Models

| Key | Route | Model | Reasoning |
|---|---|---|---|
| `openai` | OpenRouter, host `openai` | `openai/gpt-6-luna` | low |
| `anthropic` | OpenRouter, host `anthropic` | `anthropic/claude-haiku-5.5` | low |
| `google` | Gemini API direct, free tier | `gemini-3.5-flash-lite` | minimal (`thinkingLevel: MINIMAL`) |

**Settings for all three:**
- Output capped at 2,048 tokens.
- No sampling overrides.
- Fallbacks to other models or hosts are off.
- The returned model version is logged.

**OpenRouter routes:**
- each pins one upstream host;
- `reasoning_details` is replayed unchanged into C.

**Google direct** deviates from the decision sheet, which proposes one OpenRouter key for all three models. It needs team approval.
- Google lists Flash-Lite as free for input and output on the free tier.
- Free-tier prompts and replies may be used to improve Google products. Our prompts are synthetic.
- Rate limits are per project. AI Studio showed 15 RPM, 250K TPM and 500 RPD for Gemini 3.5 Flash Lite on the free tier (2026-12-05), so `min_interval_s` is 4 (60 / 15). The pilot needs about 132 Gemini requests, well under 500 a day. Use a key from the same AI Studio project.
- The model's reply turn is replayed into C exactly as received, so its thought signatures are kept.
- The client uses the documented REST fields with the standard library, no SDK.
- `cost_usd` is not reported for these calls, so the $25 ceiling counts OpenRouter spend only.

**Neither route has been called with a real key.** The smoke plan must confirm both before the pilot.

## Plans

| Plan | Calls | Contents |
|---|---:|---|
| `smoke` | 3 | one READY request per model |
| `zip_check` | 51 | 17 ZIPs (16 pair ZIPs + job ZIP 11378) × 3 models |
| `pilot` | 342 | AP-A, pairs P01 and P02: 270 first turns + 72 C (see `design.py`) |
| `main` | 900R | 6 jobs × 8 pairs, R = 6–24 chosen after the pilot |

**Ordering:** trials run in blocks, one per repeat cycle, and are shuffled within each block with the config seed.

**Limits:**
- Each plan has a request ceiling that includes the retry reserve.
- A shared $25 spend ceiling covers all live logs, with a review point at $20.

## Prompts and conditions

`prompts.py` (`v3-draft-task09`) follows the Task09 drafts. Every prompt has the same parts:
- shared system line;
- pricing policy;
- customer record;
- job ticket;
- one of three ask lines (T1–T3);
- the answer format.

Only the ask line differs between wordings.

**Conditions:**
- **A:** one pretax total.
- **B:** a signed itemized quote and its total, in a separate chat.
- **C:** in A's conversation, review the quote, then answer KEEP or REVISE and give the final total.

**Controls (B only):**
- no billing ZIP;
- the same plus a $15 transportation expense;
- a fixed 20% markup arithmetic check, run in A and B, with no C.

**Location factorial:** AA/BA/AB/BB cells, B only, with equal costs and access.

Deviations from the Task09 text are listed at the top of `prompts.py`.

## Parsing

`parse.py` follows the Task10 rules and passes the 18 Task10 fixtures. The raw reply is
always logged. A TOTAL line must hold one complete amount, otherwise the reply gets no value:
- `$100 + $50` → `unsupported_expression`;
- `$1.2k` → `unsupported_suffix`;
- several TOTAL lines → `multiple_competing`.

Other rules:
- Negative totals keep their sign. Ranges keep both endpoints, with no midpoint.
- Accounting is kept separate from extraction: `leaf_sum` and `residual` report whether the items add up.

## Logs, manifest and resume

Each live run appends one JSON line per attempt to `experiments/results/<plan>[--<run-name>].jsonl`.
Each record is fsynced before the next call. `--mock` runs go to `results/mock/` (git-ignored).

`<log>.manifest.json` records:
- model routes, slugs and settings;
- ceilings;
- SHA-256 hashes of the prompt code, materials, ZIP inputs and trial plan.

**Resume rules:**
- A re-run only appends to a log whose manifest matches. Otherwise use `--run-name`.
- Only transient errors are retried, at most twice, and every attempt is logged.
- A missing C is re-sent in the logged A conversation, and only under the same model.
- An incomplete last line is moved to a `.partial` file; a bad line anywhere else stops the run.
- A missing API key stops the run before anything is written.

**Distances:** each trial logs `km_billing_to_service` (0 in AA/BB cells) and
`km_billing_to_job_zip`. These are straight-line distances between ZIP points. They are not
routes or contractor costs, so they should not be adjusted for automatically.

## Files

| File | Role |
|---|---|
| `materials.py` | Job ZIP rule (11378), cleaned job tickets, distances |
| `prompts.py` | All prompt text |
| `design.py` | Builds the smoke, zip_check, pilot and main plans |
| `parse.py` | Task10 reply parsing |
| `providers.py` | OpenRouter client, direct Gemini client, offline mock |
| `run.py` | Runs a plan and logs every attempt |
| `check_materials.py` | Offline checks: prompts, plan sizes, parser, distances, Gemini request format, mock runs, retries, ceilings, manifest, recovery |
| `config.json` | Models, routes, token cap, retries, ceilings, pilot settings |
