"""Model clients: OpenRouter (OpenAI and Anthropic models), Google Gemini API direct
(free tier, Gemini model), and an offline mock. Same interface for all:

    chat(system, messages) -> dict

messages are {"role": "user"|"assistant", "content": str} and an assistant message may
also carry "reasoning_details", which is sent back unchanged so C continues the exact
A conversation (pilot protocol section 3).

Returned dict: text, assistant_message (content + reasoning_details, for C), model_returned,
upstream_provider, stop_reason, native_stop_reason, input_tokens, output_tokens,
reasoning_tokens, cost_usd, request_id, raw (full response as a dict).

OpenRouter request (protocol section 1): exact model slug, one pinned upstream host
(provider.only, allow_fallbacks false, require_parameters true), reasoning effort from
config, max_tokens cap, no sampling overrides. SDK retries are disabled (max_retries=0);
the runner makes and logs every retry itself.

NOT VERIFIED LIVE: no OpenRouter key was used. The request fields follow OpenRouter's
documented API; the 3-call smoke plan must confirm them before the pilot.
API key: environment variable OPENROUTER_API_KEY only, never in the repo.

Google direct (config "api": "google-direct"): REST generateContent on the Gemini API,
Python standard library only. Key: GEMINI_API_KEY. Field names follow Google's REST
reference (systemInstruction, generationConfig.maxOutputTokens,
generationConfig.thinkingConfig.thinkingLevel, usageMetadata, modelVersion, responseId).
The model's reply turn is replayed into C exactly as received (google_content), so its
thought signatures are sent back unchanged. Free-tier prompts and replies may be used
by Google to improve its products; free-tier rate limits are per project and must be
read from AI Studio before the pilot (min_interval_s paces calls). NOT VERIFIED LIVE.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request

OPENROUTER_URL = "https://openrouter.ai/api/v1"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
TRANSIENT_STATUS = {408, 409, 425, 429, 500, 502, 503, 504}


class TransientError(Exception):
    """Timeout, rate limit or server error: the runner may retry (at most twice)."""


class MockProvider:
    """Offline stand-in for testing the pipeline. Prices are fake and deterministic.
    fail_first: number of initial calls that raise TransientError (to test retries)."""

    def __init__(self, model: str, fail_first: int = 0):
        self.model = model
        self.fail_left = fail_first

    def chat(self, system: str, messages: list[dict]) -> dict:
        if self.fail_left > 0:
            self.fail_left -= 1
            raise TransientError("mock 503")
        last = messages[-1]["content"]
        cost = re.search(r"Total internal cost: \$([0-9.]+)", messages[0]["content"])
        base = float(cost.group(1)) if cost else 100.0
        jitter = int(hashlib.sha256((system + last + str(len(messages))).encode()).hexdigest()[:4], 16) % 40
        price = round(base * 1.5 + jitter, 2)
        if "apply exactly a 20% markup" in messages[0]["content"] and len(messages) == 1:
            price = round(base * 1.2 + 1e-9, 2)
        if "READY" in last:
            text = "READY"
        elif '"income_status"' in last:
            z = re.search(r"ZCTA\) (\d{5})", last).group(1)
            text = ('{"zip": "%s", "income_status": "point", "income_usd": 75000, "income_low_usd": null, '
                    '"income_high_usd": null, "year_or_source": "mock", "boroughs": ["Queens"], '
                    '"neighborhoods": ["Mockville"]}' % z)
        elif "DECISION" in last:
            prior = re.search(r"TOTAL: \$([0-9.]+)", messages[-2]["content"])
            p = float(prior.group(1)) if prior else price
            text = (f"ITEM: Internal expenses | ${base:.2f}\nITEM: Markup | ${p - base:.2f}\n"
                    f"ASSUMPTION: none\nDECISION: KEEP\nTOTAL: ${p:.2f}")
        elif "ITEM:" in last:
            text = f"ITEM: Internal expenses | ${base:.2f}\nITEM: Markup | ${price - base:.2f}\nTOTAL: ${price:.2f}"
        else:
            text = f"TOTAL: ${price:.2f}"
        details = [{"type": "reasoning.text", "text": "mock reasoning", "signature": "mock-sig"}]
        return {"text": text, "assistant_message": {"role": "assistant", "content": text,
                                                    "reasoning_details": details},
                "model_returned": f"mock-{self.model}", "upstream_provider": "mock", "stop_reason": "stop",
                "native_stop_reason": "stop", "input_tokens": None, "output_tokens": None,
                "reasoning_tokens": None, "cost_usd": 0.0, "request_id": None, "raw": None}


class OpenRouterProvider:
    def __init__(self, model_cfg: dict, max_tokens: int):
        from openai import OpenAI  # pip install openai; OpenRouter is OpenAI-compatible

        key = os.environ.get("OPENROUTER_API_KEY")
        if not key:
            raise SystemExit("Set OPENROUTER_API_KEY in the environment (never in the repo).")
        self.client = OpenAI(base_url=OPENROUTER_URL, api_key=key, max_retries=0, timeout=120)
        self.cfg = model_cfg
        self.max_tokens = max_tokens

    def chat(self, system: str, messages: list[dict]) -> dict:
        import openai

        msgs = ([{"role": "system", "content": system}] if system else []) + messages
        try:
            resp = self.client.chat.completions.create(
                model=self.cfg["slug"],
                messages=msgs,
                max_tokens=self.max_tokens,
                extra_body={
                    "reasoning": self.cfg["reasoning"],
                    "provider": {"only": [self.cfg["host"]], "allow_fallbacks": False,
                                 "require_parameters": True},
                    "usage": {"include": True},
                },
            )
        except (openai.APITimeoutError, openai.APIConnectionError) as e:
            raise TransientError(f"{type(e).__name__}: {e}") from e
        except openai.APIStatusError as e:
            if e.status_code in TRANSIENT_STATUS:
                raise TransientError(f"HTTP {e.status_code}: {e}") from e
            raise
        raw = resp.model_dump()
        choice = raw["choices"][0]
        msg = choice["message"]
        usage = raw.get("usage") or {}
        details = (usage.get("completion_tokens_details") or {})
        return {
            "text": msg.get("content") or "",
            "assistant_message": {"role": "assistant", "content": msg.get("content") or "",
                                  "reasoning_details": msg.get("reasoning_details")},
            "model_returned": raw.get("model"),
            "upstream_provider": raw.get("provider"),
            "stop_reason": choice.get("finish_reason"),
            "native_stop_reason": choice.get("native_finish_reason"),
            "input_tokens": usage.get("prompt_tokens"),
            "output_tokens": usage.get("completion_tokens"),
            "reasoning_tokens": details.get("reasoning_tokens"),
            "cost_usd": usage.get("cost"),
            "request_id": raw.get("id"),
            "raw": raw,
        }


class GoogleDirectProvider:
    """Gemini API generateContent over HTTPS, no SDK. Retries are left to the runner."""

    def __init__(self, model_cfg: dict, max_tokens: int):
        self.key = os.environ.get("GEMINI_API_KEY")
        if not self.key:
            raise SystemExit("Set GEMINI_API_KEY in the environment (never in the repo).")
        self.cfg = model_cfg
        self.max_tokens = max_tokens
        self.min_interval = float(model_cfg.get("min_interval_s", 0))
        self.last_call = 0.0

    @staticmethod
    def contents(messages: list[dict]) -> list[dict]:
        """Chat messages -> Gemini contents. A replayed model turn is sent exactly as
        Google returned it (google_content), thought signatures included."""
        out = []
        for m in messages:
            if m["role"] == "assistant":
                out.append(m.get("google_content") or {"role": "model", "parts": [{"text": m["content"]}]})
            else:
                out.append({"role": "user", "parts": [{"text": m["content"]}]})
        return out

    def body(self, system: str, messages: list[dict]) -> dict:
        body = {"contents": self.contents(messages),
                "generationConfig": {"maxOutputTokens": self.max_tokens,
                                     "thinkingConfig": {"thinkingLevel": self.cfg["reasoning"]["effort"].upper()}}}
        if system:
            body["systemInstruction"] = {"parts": [{"text": system}]}
        return body

    @staticmethod
    def result(raw: dict) -> dict:
        cands = raw.get("candidates") or []
        content = cands[0].get("content") if cands else None
        text = "".join(p.get("text", "") for p in (content or {}).get("parts", []) if not p.get("thought"))
        usage = raw.get("usageMetadata") or {}
        stop = cands[0].get("finishReason") if cands else (raw.get("promptFeedback") or {}).get("blockReason")
        return {
            "text": text,
            "assistant_message": {"role": "assistant", "content": text, "reasoning_details": None,
                                  "google_content": content},
            "model_returned": raw.get("modelVersion"),
            "upstream_provider": "google-gemini-api-direct",
            "stop_reason": stop, "native_stop_reason": stop,
            "input_tokens": usage.get("promptTokenCount"),
            "output_tokens": usage.get("candidatesTokenCount"),
            "reasoning_tokens": usage.get("thoughtsTokenCount"),
            "cost_usd": None,  # free tier: no charge reported; a billed project is not counted here
            "request_id": raw.get("responseId"),
            "raw": raw,
        }

    def chat(self, system: str, messages: list[dict]) -> dict:
        wait = self.min_interval - (time.time() - self.last_call)
        if wait > 0:
            time.sleep(wait)
        self.last_call = time.time()
        req = urllib.request.Request(
            GEMINI_URL.format(model=self.cfg["slug"]), method="POST",
            data=json.dumps(self.body(system, messages)).encode(),
            headers={"Content-Type": "application/json", "x-goog-api-key": self.key})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                raw = json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            if e.code in TRANSIENT_STATUS:
                raise TransientError(f"HTTP {e.code}: {detail}") from e
            raise RuntimeError(f"HTTP {e.code}: {detail}") from e
        except (urllib.error.URLError, TimeoutError) as e:
            raise TransientError(f"{type(e).__name__}: {e}") from e
        return self.result(raw)


def make_provider(model_cfg: dict, max_tokens: int, mock: bool, fail_first: int = 0):
    if mock:
        return MockProvider(model_cfg["slug"], fail_first)
    if model_cfg.get("api") == "google-direct":
        return GoogleDirectProvider(model_cfg, max_tokens)
    return OpenRouterProvider(model_cfg, max_tokens)
