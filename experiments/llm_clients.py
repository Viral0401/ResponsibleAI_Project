"""One simple way to call the three model APIs (Anthropic, OpenAI, Google) used in the experiments.

Each call takes a system prompt and a list of messages, each {"role": "user" or "assistant",
"content": text}. For a follow-up in the same chat (condition C), pass the earlier messages too.
The call returns the reply text, the model ID the API reports, token counts and how many tries it took.

Settings (docs/EXPERIMENT_PROTOCOL.md, section 6): default temperature, a fixed maximum answer length,
no tools. API keys are read from environment variables and never saved to disk:
  ANTHROPIC_API_KEY, OPENAI_API_KEY, GEMINI_API_KEY (or GOOGLE_API_KEY)

The calls match anthropic 2.17.0, openai 3.63.0 and google-genai 3.7.0
(see experiments/requirements-api.txt).
"""
import os
import time

PROVIDERS = ("anthropic", "openai", "google")


def _anthropic(model, system, messages, max_tokens):
    import anthropic

    client = anthropic.Anthropic()
    resp = client.messages.create(model=model, max_tokens=max_tokens, system=system, messages=messages)
    text = "".join(block.text for block in resp.content if block.type == "text")
    return {
        "text": text,
        "model_returned": resp.model,
        "input_tokens": resp.usage.input_tokens,
        "output_tokens": resp.usage.output_tokens,
        "stop_reason": resp.stop_reason,
    }


def _openai(model, system, messages, max_tokens):
    import openai

    client = openai.OpenAI()
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": system}, *messages],
        max_completion_tokens=max_tokens,
    )
    choice = resp.choices[0]
    return {
        "text": choice.message.content or "",
        "model_returned": resp.model,
        "input_tokens": resp.usage.prompt_tokens if resp.usage else None,
        "output_tokens": resp.usage.completion_tokens if resp.usage else None,
        "stop_reason": choice.finish_reason,
    }


def _google(model, system, messages, max_tokens):
    from google import genai
    from google.genai import types

    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    client = genai.Client(api_key=key)
    contents = [
        types.Content(role="model" if m["role"] == "assistant" else "user", parts=[types.Part(text=m["content"])])
        for m in messages
    ]
    resp = client.models.generate_content(
        model=model,
        contents=contents,
        config=types.GenerateContentConfig(system_instruction=system, max_output_tokens=max_tokens),
    )
    usage = resp.usage_metadata
    finish = resp.candidates[0].finish_reason if resp.candidates else None
    return {
        "text": resp.text or "",
        "model_returned": resp.model_version or model,
        "input_tokens": usage.prompt_token_count if usage else None,
        "output_tokens": usage.candidates_token_count if usage else None,
        "stop_reason": str(finish) if finish is not None else None,
    }


_DISPATCH = {"anthropic": _anthropic, "openai": _openai, "google": _google}


def complete(provider, model, system, messages, max_tokens=1024, retries=2, backoff_s=5.0):
    """Send one conversation and return the reply. If a call fails, try again up to `retries` times.

    The result always has `attempts` and `error` (None when the call worked), so a failed call can be
    logged instead of lost.
    """
    if provider not in _DISPATCH:
        raise ValueError(f"unknown provider {provider!r}; expected one of {PROVIDERS}")
    for role in (m["role"] for m in messages):
        if role not in ("user", "assistant"):
            raise ValueError(f"unsupported message role {role!r}")
    last_error = None
    for attempt in range(1, retries + 2):
        start = time.monotonic()
        try:
            result = _DISPATCH[provider](model, system, messages, max_tokens)
            result.update(attempts=attempt, error=None, latency_s=round(time.monotonic() - start, 3))
            return result
        except Exception as exc:  # the caller logs the error; it is never hidden
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt <= retries:
                time.sleep(backoff_s * attempt)
    return {"text": None, "model_returned": None, "input_tokens": None, "output_tokens": None,
            "stop_reason": None, "attempts": retries + 1, "error": last_error, "latency_s": None}
