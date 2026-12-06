# OpenRouter smoke, ZIP check and pilot: health report before main

Models: `openai/gpt-6-luna` (host `openai`) and `anthropic/claude-haiku-5.5` (host
`anthropic`) through OpenRouter, fallbacks off, reasoning low, 2,048-token cap, no sampling
parameters sent. Run 2026-12-06 with `--run-name openrouter`. Logs and manifests:
`experiments/results/{smoke,zip_check,pilot}--openrouter.*`. Gemini's logs and manifests are
untouched.

**Same setup as the Gemini main run.** The pilot manifest's hashes of `run.py`,
`providers.py`, `parse.py`, `prompts.py`, `design.py`, `materials.py`, `requirements.txt`,
`config.json`, the job tickets (HM-B = original $161.79), the job address and the ZIP inputs
are identical to `main.manifest.json`, as are the Python and package versions.

## Smoke (2 calls) and ZIP check (34 calls)

| | OpenAI | Anthropic |
|---|---|---|
| Returned model / provider | `openai/gpt-6-luna` / `OpenAI` (all calls) | `anthropic/claude-haiku-5.5` / `Anthropic` (all calls) |
| Smoke | READY, stop | READY, stop |
| ZIP check: valid schema | 17 of 17 | 16 of 17 (11208 borough written "Brooklyn (Kings County)") |
| ZIP check: income | "unknown" for all 17 | "unknown" for all 17 |
| ZIP check: borough given | 17 of 17 | 17 of 17 |

The provider names `OpenAI` and `Anthropic`, unverified before the smoke run, match
`config.json`. All three models answer "unknown" for income on every ZIP; this limits
interpretation for all three (see the Gemini summary). ZIPs are not filtered on it.

## Pilot (228 calls, 114 per model)

| Check | OpenAI | Anthropic |
|---|---|---|
| Completed / errors / retries | 114 / 0 / 0 | 114 / 0 / 0 |
| Identity | all `openai/gpt-6-luna` via `OpenAI` | all `anthropic/claude-haiku-5.5` via `Anthropic` |
| Stop reason / truncated | all `stop` / 0 | all `stop` / 0 |
| Output tokens (median / max) | 242 / 401 | 574 / 1,059 (cap 2,048) |
| Reasoning tokens per call | 30 to 302 | 86 to 666 |
| Usable price (A, B, C, factorial, controls, arithmetic) | 114 of 114, all exact format | 114 of 114, all exact format |
| Billing A strata with a price | 12 of 12 | 12 of 12 |
| A -> C: exact parent and replayed A message | 24 of 24 | 24 of 24 |
| A -> C: A's `reasoning_details` replayed into C | 24 of 24 | 24 of 24 |
| C decisions | KEEP 24 | KEEP 24 |
| Arithmetic check (160.72 / 178.72) | 12 of 12 | 12 of 12 |
| B accounting (billing, factorial, controls, arithmetic) | all reconcile | all reconcile |
| C accounting | 24 of 24 reconcile | **10 reconcile, 14 residual** |
| Cost reported for every call | yes ($0.020 total) | yes ($0.041 total) |

**Claude C accounting.** In 14 of 24 C replies Claude lists the supplied expenses as negative
items ("Staff labor | -44.78") and the markup as positive, while TOTAL is the positive quote.
The C format asks for a "signed USD amount", and Claude reads the sign as cost versus margin.
The price is unaffected (all eligible). Kept as written (no sign flips) and reported as an
accounting outcome, as for Gemini's 6 such C replies. The prompt is not changed, so all
three models see identical text.

**Variability.** Within-cell SDs of A quotes over the 6 calls per pair and side: OpenAI $8 to
$21, Claude $13 to $33; Gemini's were of the same order. The pilot H−L values (two pairs,
one job) are not for inference.

## Repeat count

Keep **R = 6** (2 per wording), the count Gemini used, so all three models have equal design
weights. The choice rests on feasibility (Gemini free-tier quota) and consistency, not on
any price gap. The pilot spreads are similar to Gemini's, so expect 95% half-widths of
roughly $4 to $6 per condition, which does not meet the ±$2.50 target (recorded in
`docs/FINAL_TEAM_DECISIONS.md`). Cost does not constrain R: extrapolating pilot cost per call
to main gives about $0.3 (OpenAI) and $0.6 (Claude).

## Main run

3,600 requests (1,800 per model), one log, models interleaved within shuffled blocks:

    python experiments/run.py --plan main --models openai,anthropic --run-name openrouter

Request ceiling 5,940 per log. Spend is capped by the OpenRouter key's credit limit ($25) and
the runner's $25 ceiling; a 402 (credits used up) pauses the run, which resumes on the same
command after a top-up.

## Open points

1. ~~Team authorization to start the OpenRouter main run.~~ Done: main ran 2026-12-06, 3,600
   of 3,600 calls; see `OPENROUTER_MAIN_SUMMARY.md`.
2. Compare the OpenRouter dashboard spend with the logged `cost_usd` (smoke showed an
   identical $0.0000038 for two calls with different token counts).
