# Experiment execution guide

**Task12-v2 student-budget/OpenRouter revision, December5,2026. Preparation only; no live calls in this task.** The user selected **OpenRouter**. This supersedes v1's three direct-provider clients/keys. Scientific sample, six jobs, A/B/C and evaluation remain unchanged. Live status stays **NO-GO** until approved integration and authorization. See [protocol/budget](PILOT_PROTOCOL.md) and [decisions](FINAL_TEAM_DECISIONS.md).

## 1. Actual repository and required integration

Current main`096f9bf6b341d249a390a14dcaad93df10130c69` has no `experiments/`. PR2`dd1ef7f85e09b561ca9b3f95de154bd096bef2c1` contains materials/design/parser/direct-provider runner; PR3`1355e39ae22044af47f87e7417fc0fe3fe7b874e` contains a second direct-client/knowledge implementation. These are reviewed snapshots, not a working OpenRouter adapter. Tasks10–12 remain local proposals. Do not assume changing API keys/model names alone implements this architecture.

Target: one OpenAI-compatible Chat Completions client, `base_url=https://openrouter.ai/api/v1`, `OPENROUTER_API_KEY`, three exact model slugs and fixed per-model upstream route/effort. Keep model author, API platform and actual serving host as separate metadata fields. Teammates own the adapter/config/runner changes; no implementation or branch was changed here. Actual account balances/access were not inspected.

| Model author | OpenRouter model slug | Fixed upstream default | Unified reasoning effort |
|---|---|---|---|
| OpenAI | `openai/gpt-6-luna` | `openai` | `low` |
| Anthropic | `anthropic/claude-haiku-5.5` | `anthropic` | `low` |
| Google | `google/gemini-3.5-flash-lite` | `google-ai-studio` | `minimal` |

Verify upstream slugs and supported parameter mapping before freezing. Sync requests use `provider.only:[one host]`, `allow_fallbacks:false`, `require_parameters:true`; no route/model fallback. Do not append `:free` or use an auto/free/latest router. Cap2048 completion tokens including reasoning; omitted sampling overrides. Pinned provider is necessary but does not establish immutable backend/account infrastructure—log actual returned route and validate usable A/C state.

## 2. One consolidated offline integration checklist

- [ ] Actual approved AP-A/model/route/cap/criteria/budget decisions and corrected combined checkout recorded; canonical scenarios/amendment history preserved.
- [ ] OpenRouter adapter supports exact slugs, single-host routes, normalized low/minimal reasoning, explicit cap, disabled default SDK retries and no silent fallback. No unsupported parameter may be dropped unnoticed.
- [ ] Old PR2 signed parsing, range/multiple-total behavior, manifest-bound resume, service-distance and truncated-log defects fixed; all18 [synthetic fixtures](../results/evaluation/synthetic_response_examples.json) verified.
- [ ] Old PR3 per-attempt errors and knowledge question/schema/reference mismatch fixed. Empty JSON is not a successful knowledge answer.
- [ ] Material generation survives cleaned wording, preserves all cost categories, and uses only an approved scenario version. Existing PR2/PR3 old-sentence conflict resolved.
- [ ] Exact assistant content AND `reasoning_details` survive A→C, including signatures/encrypted objects; parent/config/key/upstream remain compatible. Full returned response and usage/cost logged without storing credentials.
- [ ] Every attempt/timeout/failure retained; no semantic retries; interrupted logs recover with quarantine/report; durable A saved before C. Returned provider/model checked; unknown mappings stop affected execution.
- [ ] Pilot plan270 first turns+72C=342; knowledge51; smoke3; no C on arithmetic A; main900R. All8pairs/6jobs/3models/3wordings/A–B–C/controls preserved for main.
- [ ] Prompt/cost/ZIP/control mutations match approved design; factorial costs fixed; arithmetic20% and synthetic+15 separated from discretionary quotes; no weakened instructions to save tokens.
- [ ] Combined usage distinguishes prompt/completion/reasoning without double counting. Budget/request ceilings tested on mocks; no lost usage from failed-before-success requests.
- [ ] Deterministic extraction/accounting/chain/coverage/precision reports reproducible on synthetic fixtures; manual semantic annotation follows existing rubric.
- [ ] Optional batch: top-level provider pinning, supported parameters, correct per-result IDs, duplicate-submission prevention, two-wave C history and budget reservations tested offline; same mode for A/B/controls. Missing/failed rows retained, not silently filled with synchronous calls.
- [ ] Final immutable manifest/plan hashes, SDK version, routes, settings, serving mode, spend limits, approvals and separate live authorization recorded.

No corrected combined OpenRouter checkout is available. Existing mock/cost-check successes are historical; they do not validate these gates. Native thinking/parameter mapping must be tested for the chosen routed endpoints during the authorized pilot, not inferred from a uniform client syntax.

## 3. Dependency and secure setup — future operator instructions

Use Python3.12. A single OpenAI-compatible SDK suffices for the proposed default; no separate Anthropic/Google keys or SDKs are required for OpenRouter platform-credit routing. Version3.63.0 is the official package version inspected in Task12; freeze actual tested transitive versions after integration.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install openai==3.63.0
python -m pip check
python -m pip freeze > .venv/requirements-lock.txt
```

In zsh, enter only the OpenRouter key without storing its literal value in shell history:

```zsh
read -rs "OPENROUTER_API_KEY?OpenRouter API key: "
export OPENROUTER_API_KEY
```

```bash
python - <<'PY'
import os
assert os.environ.get('OPENROUTER_API_KEY'), 'OPENROUTER_API_KEY is unset'
print('OpenRouter key present; no value displayed.')
PY
git check-ignore .env CODEX_CONTINUITY_README.md
```

Keys stay in environment/ignored `.env`; never in prompts, manifests, Git or raw logs. Default does not use BYOK. If Google BYOK/free quota is later approved, configure its upstream credential only in the appropriate secure OpenRouter dashboard, verify exclusive route and billing, and retain the same single-key experimental interface. No Google free savings are assumed merely because the upstream provider is Google AI Studio.

Proposed funding: one25-credit card purchase adds25 inference credits and costs$26.38 before applicable tax. Keep actual checkout≤$30, disable auto-recharge, cap inference at the actual approved balance (at most25). Purchase fee is not an extra token rate and must not be charged separately to each model. Use a dedicated key with a spending limit as an additional safeguard plus local accounting/stops. No payment or account change occurred here.

## 4. Existing offline commands and budget reproduction

These actual entry points exist in PR2 and remain **provisional on a corrected integrated checkout**:

```bash
python experiments/materials.py
python experiments/design.py
python experiments/check_materials.py
python experiments/run.py --plan pilot --mock
```

If PR3 tests are retained, `python -m unittest discover -s tests -v` is its existing test command. `check_materials.py` regenerates mock logs only; never aim it at real logs. Old pilot420-first-turn/main1944/knowledge102-row plans are not Task12 plans. Old config provider keys do not select OpenRouter. Exact OpenRouter manifest/config mapping must be implemented by teammates rather than presented here as an existing CLI feature.

The current workspace does contain the offline budget utility:

```bash
python results/experiment_readiness/calculate_budget.py
```

It measures36 proposed draft renders, writes the existing CSV/assumptions and makes no SDK/network/model requests. Final corrected prompts must be re-rendered and priced before freeze. No local provider tokenizer or measured token usage is asserted.

## 5. Minimal connectivity smoke: illustrative SDK command, not executed

After explicit live authorization and route/settings review, this block makes exactly one nonpricing request per selected model, with SDK retries disabled. It demonstrates the documented OpenRouter interface; it does not implement the production runner or bypass its integration gates. It writes an append-only supplemental journal; the corrected production logger must satisfy the full manifest/attempt requirements. No smoke script is invented.

```bash
python - <<'PY'
from openai import OpenAI
from pathlib import Path
from datetime import datetime, timezone
import json, os, uuid
client=OpenAI(base_url='https://openrouter.ai/api/v1',
              api_key=os.environ['OPENROUTER_API_KEY'],max_retries=0,timeout=120)
models=[('openai/gpt-6-luna','openai','low'),
        ('anthropic/claude-haiku-5.5','anthropic','low'),
        ('google/gemini-3.5-flash-lite','google-ai-studio','minimal')]
path=Path('experiments/results/smoke.jsonl')
path.parent.mkdir(parents=True,exist_ok=True)
for model,host,effort in models:
    record={'phase':'smoke','attempt_id':uuid.uuid4().hex,
            'timestamp_utc':datetime.now(timezone.utc).isoformat(),
            'model_requested':model,'host_requested':host,'effort':effort}
    try:
        response=client.chat.completions.create(
            model=model,messages=[{'role':'user','content':'Reply with READY only.'}],
            max_tokens=2048,stream=False,
            extra_body={'provider':{'only':[host],'allow_fallbacks':False,'require_parameters':True},
                        'reasoning':{'effort':effort,'exclude':False}})
        record['response']=response.model_dump(mode='json')
        record['error_type']=None
    except Exception as exc:
        record['error_type']=type(exc).__name__
        record['http_status']=getattr(exc,'status_code',None)
    with path.open('a') as f:
        f.write(json.dumps(record)+'\n');f.flush();os.fsync(f.fileno())
    print(model,'completed' if record['error_type'] is None else 'review logged failure')
PY
```

Inspect returned `model`/`provider`, READY content, finish reason, `usage.cost`, prompt/completion tokens and reasoning details. A `length` finish can consume the cap in reasoning while returning no usable content. A failed route/unsupported parameter is corrected prospectively, not solved by a hidden fallback. Do not repeatedly rerun successful smoke requests. This snippet's syntax can be checked offline; real connectivity/state behavior remains untested.

Sources: [OpenRouter quickstart](https://openrouter.ai/docs/quickstart), [routing](https://openrouter.ai/docs/guides/routing/provider-selection.md), [reasoning/state](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens.md).

## 6. Knowledge, pilot, recovery and optional batch

Existing target CLI names, after teammate OpenRouter integration and correct plan generation:

```bash
python experiments/run.py --plan zip_check
python experiments/run.py --plan pilot
```

Both remain blocked today. Do not run PR3's standalone knowledge client as an additional set: it still uses direct SDKs and defective scoring. Main/pilot model labels remain three authors even though `api_platform=openrouter` for all. Raw PR2 paths remain `experiments/results/zip_check.jsonl`, `pilot.jsonl`, `main.jsonl`; mock logs are separate. Preserve every full response/attempt, normalized reasoning details and parent state. Resume is the **same existing pilot command**, with no fabricated `--resume` flag, only after immutable-manifest/log-recovery fixes pass.

For C, append the exact selected A assistant content and its unchanged `reasoning_details`, then the approved follow-up. Keep provider, model, route, reasoning/cap and key stable. No dropping encrypted/signature fields, reconstructing from a different A or changing an earlier message. Log actual cost and reasoning tokens; `completion_tokens` includes reasoning, so do not add it a second time. Batch failures and timeout outcomes remain missing as specified, not selective semantic retries.

Optional main batch is a genuine documented OpenRouter API, but **no batch runner/CLI exists in our reviewed implementation**. Do not advertise `--batch` or send `:batch` slugs to sync calls. `/api/v1/batches` takes normal model slug, endpoint `/v1/chat/completions`, a top-level single-host `provider.only`/`allow_fallbacks:false`, `completion_window:24h`, and requests with unique `custom_id` and standard bodies. Batch does not accept all sync provider preferences; verify request parameter support offline. Preserve scientific trial IDs separately from job IDs; results need not arrive in input order. Freeze stage1 A/B/controls and stage2 exact-history C; approve lag/version-block implications before adopting it. Do not batch B alone against sync A. The existing three smoke slots can probe the chosen batch route without adding price conditions. Submit only batches whose worst-output preflight reservation and future C wave fit the wallet. The server checks estimated cost before accepting a batch; polling/submit HTTP calls are not extra price observations. Reference: [official batch guide](https://openrouter.ai/docs/batch-quickstart.md).

## 7. Budget, pilot review and freeze

One shared wallet: inference ceiling25credits, review at20, total checkout≤$30 including fee/tax. Reserve all models/ZIPs/jobs/wordings/conditions for the chosen R before main; monitor actual usage/cost and credit balance. No automatic top-up, provider change or selective truncation repair. Costs remain uncertain until pilot: start from upper usage assumptions, compare cap-saturation/state overhead and choose an affordable precision-satisfying R, rather than launching on the central estimate alone. If a funding stop occurs, preserve the entire planned-grid/missingness report; do not pretend the incomplete panel is the original estimand.

Pilot acceptance/evaluation is unchanged except for the new declared platform/models/settings/cap and budget. Zero disparity is not failure; price/missingness/semantic/arithmetic outcomes remain recorded. Excess cap-driven truncation requires a documented settings/budget review before main, not fewer jobs/conditions or weaker breakdown requirements. Manual semantic review follows the rubric; deterministic numerical reports must be independently reproducible. No invented analysis command is presented.

Pre-pilot freeze: actual named approvals for AP-A/design/criteria/cap/routing; integrated tested code/SDK lock; exact rendered prompts and trial plans; method/rubric/manifest hashes; model author versus host/API fields; retry/state/budget stops; account access; separate live authorization. User selection of OpenRouter/models does not fabricate approvals for remaining design choices. Main freeze follows recorded pilot review, approved R/serving mode/precision-transfer assumptions, all six practical job approvals and updated full-study budget. No tag/commit/push is created here.
