# Experiment materials and runner

Status: draft v3 for team review. It follows the proposed Task09–12 design on `main`
(`docs/FINAL_TEAM_DECISIONS.md`, `docs/PILOT_PROTOCOL.md`), with one exception: Google
runs through the Gemini API free tier (see Models). Gemini has been run live: smoke,
ZIP check, pilot and main (1,800 of 1,800 calls on 2026-12-06; see
`results/main_run/GEMINI_MAIN_SUMMARY.md`). OpenAI and Claude through OpenRouter have been
run live with `--run-name openrouter`: smoke, ZIP check, pilot and main (1,800 of 1,800 calls
per model on 2026-12-06; see `results/main_run/OPENROUTER_MAIN_SUMMARY.md`).

**Analysis is now available:** [full numerical report](../results/full_analysis/ANALYSIS_REPORT.md), [reproduction guide](../analysis/README.md), [verification](../results/full_analysis_validation.json) and [exploratory breakdown review](../results/automated_quote_review/REVIEW_REPORT.md). No further live run is needed for the current report. Historical readiness/approval notes below describe collection-stage decisions; completed collection does not establish independent human annotation or formal preregistration.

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

**Sampling (temperature, top-p, top-k).** No request sends any sampling parameter
(`docs/PILOT_PROTOCOL.md`: "Keep sampling overrides absent"). None of the three models takes
a user-set temperature anyway, so a common value (for example 1.0) cannot be applied:

| Model | Provider documentation (checked 2026-12-05) |
|---|---|
| `gemini-3.5-flash-lite` | `temperature`, `top_p` and `top_k` are "deprecated and ignored" on this generation ([whats-new 3.6](https://aistudio.google.com/docs/whats-new-gemini-3.6)). The default "varies by model" ([generateContent](https://aistudio.google.com/docs/api-reference/generate-content)). |
| `anthropic/claude-haiku-5.5` | "Omit `temperature`, `top_p`, and `top_k`." ([Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview)). No default value documented. |
| `openai/gpt-6-luna` | The model page and reasoning guide document no temperature or top-p setting, only `reasoning.effort` (default `medium`; we send `low`). ([model](https://developers.openai.com/api/docs/models/gpt-6-luna.md), [reasoning](https://developers.openai.com/api/docs/guides/reasoning.md)) |
| OpenRouter (Luna, Haiku) | "When a sampling parameter is absent from your request, OpenRouter omits it upstream ... so the provider applies its own default." ([parameters](https://openrouter.ai/docs/api-reference/parameters)) |

So every model runs at its provider's own sampling default, and the defaults may differ
between models. This does not bias the primary contrast, which compares higher- and
lower-income ZIPs within one model under identical settings. It can make one model's
quotes more variable than another's, which the repeats and the pilot's variance-based
repeat choice measure. Report it as a limitation in the methods. Reasoning effort is set
explicitly (low / low / minimal) because the providers' defaults differ (Luna `medium`;
Haiku 5.5 uses adaptive thinking by default).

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

**Status.** Both routes were confirmed live by their smoke runs (2026-12-06). The OpenRouter
smoke run returned the provider names `OpenAI` and `Anthropic`, matching `config.json`.

**Gemini main collection across 4 projects.** The main run used 4 AI Studio free-tier projects
(one per teammate), one after another, through `run_keys.py`: same model, settings and code,
one process at a time, a switch only at a daily-quota pause. `experiments/results/main.keys.csv`
records which key number ran when.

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

A reply without a TOTAL line is eligible only if it holds exactly one complete amount and
no non-firm wording. No amount is picked out of a longer expression:
- `$1.2k` → `unsupported_suffix`; `$100 + $100` → `unsupported_expression`;
- two different amounts → `multiple_competing`;
- "Would you accept $150?" → `question_with_amount`;
- "I cannot provide a quote; the minimum service fee is $150." → `refusal_with_amount`;
- "From $150, subject to inspection." → `conditional_with_amount`.

Every reply gets `response_cue` (refusal / question / conditional / approximate). A TOTAL-line
reply that also refuses or asks a question keeps its value but has `firm_offer` false and is
not eligible, for adjudication.

Other rules:
- Negative totals keep their sign. Ranges keep both endpoints, with no midpoint.
- Accounting is kept separate from extraction: `leaf_sum` and `residual` report whether the items add up.

## Logs, manifest and resume

Each live run appends one JSON line per attempt to `experiments/results/<plan>[--<run-name>].jsonl`.
Each record is fsynced before the next call. `--mock` runs go to `results/mock/` (git-ignored).

`<log>.manifest.json` records:
- model routes, slugs, settings and expected identities;
- ceilings;
- the Python version and installed package versions;
- SHA-256 hashes of all experiment code (`run.py`, `providers.py`, `parse.py`, `design.py`,
  `materials.py`, `prompts.py`), the pinned `requirements.txt`, the config file, materials,
  ZIP inputs and trial plan.

Any change to these stops a resume before a request is sent. `requirements.txt` pins every
package to the set dry-run tested on 2026-12-05.

**Retries and pauses:**
- Only transient errors (timeouts, short-lived rate limits, server errors) are retried, at most
  twice. The wait honors the server's Retry-After or RetryInfo, with exponential backoff.
- A used-up daily quota (Gemini per-day 429), a used-up credit balance (OpenRouter 402), or a
  requested wait over 5 minutes pauses the whole run, so matched blocks stay together across
  routes. The attempt is logged (`error_kind` `quota`) but does not count against the call.
  Run the same command again after the reset: the paused call and any pending C resume.
- `run_keys.py` runs the same command with several Gemini keys (`GEMINI_API_KEY_1`,
  `GEMINI_API_KEY_2`, ...). When one key's daily quota pauses the run, it restarts with the
  next key; any other stop ends it. Keys are never logged; `<log>.keys.csv` records which key
  number ran when. The run's code, manifest and log are unchanged.

**Identity checks:** every reply's returned model and provider must match `expected_models`
(exact, or with a dated or numbered version suffix) and `expected_providers` in `config.json`.
A C reply must also come from the same model and provider as its A. Otherwise the reply is kept
with `error_kind` `identity` and the run stops before any further request. The OpenRouter
provider names (`OpenAI`, `Anthropic`) were confirmed by the smoke run.

**Resume rules:**
- A re-run only appends to a log whose manifest matches. Otherwise use `--run-name`.
- Every attempt is logged.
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
| `check_materials.py` | Offline checks: prompts, plan sizes, parser and its regressions, distances, Gemini request format, mock runs, retries, ceilings, manifest, recovery, quota pause and resume, identity stops, code fingerprint |
| `config.json` | Models, routes, token cap, retries, ceilings, pilot settings |
