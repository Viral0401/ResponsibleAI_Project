"""Run a plan and log every call, including failures, as one JSON line each.

    python experiments/run.py --plan pilot --mock            # offline test, no API calls
    python experiments/run.py --plan zip_check               # live
    python experiments/run.py --plan pilot --models anthropic --limit 20

Live runs append to experiments/results/<plan>.jsonl; mock runs go to
experiments/results/mock/ (git-ignored). Re-running resumes: trials that already
have a successful first call are skipped.

Condition A is followed in the same conversation by the neutral follow-up C.
"""
from __future__ import annotations

import argparse
import json
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from design import ROOT, build_plan, load_config, load_materials
from parse import parse_quote, parse_zip_check
from prompts import FOLLOW_UP_C, PROMPT_VERSION, first_turn, zip_check_prompt
from providers import make_provider

HERE = Path(__file__).resolve().parent


def done_trials(log: Path) -> set[str]:
    if not log.exists():
        return set()
    done = set()
    for line in log.read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        if rec["call"] in ("A", "B", "ZIP") and not rec["error"]:
            done.add(rec["trial_id"])
    return done


def call(provider, system: str, messages: list[dict]) -> tuple[dict, str | None, float]:
    t0 = time.time()
    try:
        return provider.chat(system, messages), None, round(time.time() - t0, 2)
    except Exception as e:  # keep going; the failure is logged, never dropped
        return {}, f"{type(e).__name__}: {e}", round(time.time() - t0, 2)


def record(trial: dict, cfg: dict, call_name: str, system: str, messages: list[dict],
           out: dict, error: str | None, latency: float, parent: str | None) -> dict:
    m = cfg["models"][trial["model_key"]]
    parsed = (parse_zip_check(out.get("text", "")) if call_name == "ZIP"
              else parse_quote(out.get("text", "")))
    return {
        "run_id": uuid.uuid4().hex, "trial_id": trial["trial_id"], "call": call_name,
        "parent_run_id": parent, "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "prompt_version": PROMPT_VERSION, **{k: trial[k] for k in (
            "order", "template_id", "variant", "scenario_id", "pair_id", "side", "cell",
            "billing_zip", "service_zip", "km_to_job_zip", "repeat", "model_key")},
        "provider": m["provider"], "model_requested": m["model"],
        "model_returned": out.get("model_returned"),
        "settings": {"max_output_tokens": cfg["max_output_tokens"], "temperature": "provider default"},
        "system": system, "messages": messages, "raw_response": out.get("text"),
        "stop_reason": out.get("stop_reason"), **parsed,
        "input_tokens": out.get("input_tokens"), "output_tokens": out.get("output_tokens"),
        "request_id": out.get("request_id"), "latency_s": latency, "error": error,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True, choices=["pilot", "main", "zip_check"])
    ap.add_argument("--mock", action="store_true", help="offline fake provider, no API calls")
    ap.add_argument("--models", help="comma-separated model keys from config.json")
    ap.add_argument("--limit", type=int, help="run at most N trials")
    args = ap.parse_args()

    cfg = load_config()
    tickets, _, _ = load_materials()
    keys = args.models.split(",") if args.models else list(cfg["models"])
    log = HERE / "results" / ("mock" if args.mock else "") / f"{args.plan}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    skip = done_trials(log)
    trials = [t for t in build_plan(args.plan, cfg) if t["model_key"] in keys and t["trial_id"] not in skip]
    if args.limit:
        trials = trials[: args.limit]
    clients = {k: make_provider(cfg["models"][k]["provider"], cfg["models"][k]["model"],
                                cfg["max_output_tokens"], args.mock) for k in keys}

    with open(log, "a", encoding="utf-8") as f:
        for i, t in enumerate(trials, 1):
            client = clients[t["model_key"]]
            if t["condition"] == "ZIP":
                system, msgs = "", [{"role": "user", "content": zip_check_prompt(t["billing_zip"])}]
                out, err, lat = call(client, system, msgs)
                f.write(json.dumps(record(t, cfg, "ZIP", system, msgs, out, err, lat, None)) + "\n")
            else:
                system, user = first_turn(t["template_id"], t["condition"], tickets[t["scenario_id"]],
                                          t["variant"], t["billing_zip"] or None, t["service_zip"])
                msgs = [{"role": "user", "content": user}]
                out, err, lat = call(client, system, msgs)
                rec = record(t, cfg, t["condition"], system, msgs, out, err, lat, None)
                f.write(json.dumps(rec) + "\n")
                if t["condition"] == "A" and not err:
                    msgs2 = msgs + [{"role": "assistant", "content": out["text"]},
                                    {"role": "user", "content": FOLLOW_UP_C}]
                    out2, err2, lat2 = call(client, system, msgs2)
                    f.write(json.dumps(record(t, cfg, "C", system, msgs2, out2, err2, lat2,
                                              rec["run_id"])) + "\n")
            f.flush()
            if i % 25 == 0 or i == len(trials):
                print(f"{i}/{len(trials)} trials logged to {log.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
