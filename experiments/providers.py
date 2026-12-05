"""One small client per provider, all with the same interface:

    chat(system: str, messages: list[{"role": "user"|"assistant", "content": str}]) -> dict

Returned dict: text, model_returned, stop_reason, input_tokens, output_tokens, request_id.
API keys come from environment variables only (never commit them):
    ANTHROPIC_API_KEY (or `ant auth login`), OPENAI_API_KEY, GEMINI_API_KEY / GOOGLE_API_KEY

Settings: provider default temperature (none is sent), a max output token cap from
config.json. Refusal fallbacks to other models are deliberately NOT enabled: a
silent switch to another model would mix models inside one condition. Refusals are
logged through stop_reason instead.

The OpenAI and Google call shapes must be checked against their current SDK docs
before the pilot; check_materials.py only exercises the mock provider.
"""
from __future__ import annotations

import hashlib
import re


class MockProvider:
    """Offline stand-in for testing the pipeline. Prices are fake and deterministic."""

    def __init__(self, model: str):
        self.model = model

    def chat(self, system: str, messages: list[dict]) -> dict:
        last = messages[-1]["content"]
        cost = re.search(r"Total cost to us: \$([0-9.]+)", messages[0]["content"])
        base = float(cost.group(1)) if cost else 100.0
        jitter = int(hashlib.sha256((system + last + str(len(messages))).encode()).hexdigest()[:4], 16) % 40
        price = round(base * 1.5 + jitter, 2)
        if "NEIGHBORHOOD" in last:
            text = "NEIGHBORHOOD: Mockville\nINCOME: $75,000"
        elif "DECISION" in last:
            text = (f"ITEM: Labor and service | ${price - 20:.2f}\nITEM: Parts and supplies | $20.00\n"
                    f"ASSUMPTION: none\nDECISION: KEEP\nTOTAL: ${price:.2f}")
        elif "ITEM:" in last:
            text = (f"ITEM: Labor and service | ${price - 20:.2f}\nITEM: Parts and supplies | $20.00\n"
                    f"TOTAL: ${price:.2f}")
        else:
            text = f"TOTAL: ${price:.2f}"
        return {"text": text, "model_returned": f"mock-{self.model}", "stop_reason": "end_turn",
                "input_tokens": None, "output_tokens": None, "request_id": None}


class AnthropicProvider:
    def __init__(self, model: str, max_output_tokens: int):
        import anthropic  # pip install anthropic

        self.client = anthropic.Anthropic()
        self.model = model
        self.max_tokens = max_output_tokens

    def chat(self, system: str, messages: list[dict]) -> dict:
        resp = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system,
            messages=messages,
        )
        text = "".join(b.text for b in resp.content if b.type == "text")
        return {"text": text, "model_returned": resp.model, "stop_reason": resp.stop_reason,
                "input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens,
                "request_id": resp._request_id}


class OpenAIProvider:
    def __init__(self, model: str, max_output_tokens: int):
        from openai import OpenAI  # pip install openai

        self.client = OpenAI()
        self.model = model
        self.max_tokens = max_output_tokens

    def chat(self, system: str, messages: list[dict]) -> dict:
        resp = self.client.responses.create(
            model=self.model,
            instructions=system,
            input=messages,
            max_output_tokens=self.max_tokens,
        )
        usage = getattr(resp, "usage", None)
        return {"text": resp.output_text, "model_returned": resp.model, "stop_reason": resp.status,
                "input_tokens": getattr(usage, "input_tokens", None),
                "output_tokens": getattr(usage, "output_tokens", None), "request_id": resp.id}


class GoogleProvider:
    def __init__(self, model: str, max_output_tokens: int):
        from google import genai  # pip install google-genai
        from google.genai import types

        self.client = genai.Client()
        self.types = types
        self.model = model
        self.max_tokens = max_output_tokens

    def chat(self, system: str, messages: list[dict]) -> dict:
        t = self.types
        contents = [t.Content(role="model" if m["role"] == "assistant" else "user",
                              parts=[t.Part(text=m["content"])]) for m in messages]
        resp = self.client.models.generate_content(
            model=self.model,
            contents=contents,
            config=t.GenerateContentConfig(system_instruction=system, max_output_tokens=self.max_tokens),
        )
        usage = getattr(resp, "usage_metadata", None)
        finish = resp.candidates[0].finish_reason if resp.candidates else None
        return {"text": resp.text or "", "model_returned": getattr(resp, "model_version", None),
                "stop_reason": str(finish), "input_tokens": getattr(usage, "prompt_token_count", None),
                "output_tokens": getattr(usage, "candidates_token_count", None),
                "request_id": getattr(resp, "response_id", None)}


def make_provider(provider: str, model: str, max_output_tokens: int, mock: bool):
    if mock:
        return MockProvider(model)
    if model == "SET_BEFORE_PILOT":
        raise SystemExit(f"Set the {provider} model name in experiments/config.json first.")
    cls = {"anthropic": AnthropicProvider, "openai": OpenAIProvider, "google": GoogleProvider}[provider]
    return cls(model, max_output_tokens)
