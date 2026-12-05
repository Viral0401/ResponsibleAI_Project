"""Model client interface, offline mock only.

    chat(system: str, messages: list[{"role": "user"|"assistant", "content": str}]) -> dict

Returned dict: text, model_returned, stop_reason, input_tokens, output_tokens, request_id.

Live calls are not in this file yet. They will go through OpenRouter (one key, one
client; see docs/FINAL_TEAM_DECISIONS.md), added in a separate PR after the team
approves the models and settings. Until then only --mock runs work.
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


def make_provider(provider: str, model: str, max_output_tokens: int, mock: bool):
    if mock:
        return MockProvider(model)
    raise SystemExit("Live calls are not implemented yet: they will go through OpenRouter in a "
                     "separate PR. Use --mock.")
