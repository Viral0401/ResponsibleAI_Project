"""Run a plan and log every call, including failures, as one JSON line each.

    python experiments/run.py --plan pilot --mock            # offline test, no API calls
    python experiments/run.py --plan zip_check               # live
    python experiments/run.py --plan pilot --models anthropic --limit 20
    python experiments/run.py --plan pilot --run-name v2     # separate log for a new setup

Live runs append to experiments/results/<plan>[--<run-name>].jsonl; mock runs go to
experiments/results/mock/ (git-ignored). Condition A is followed in the same
conversation by the review follow-up C.

Run manifest. Next to each log, <log>.manifest.json records the model IDs, settings,
SDK versions and SHA-256 hashes of the prompt code, materials, ZIP inputs and trial
plan. A re-run may only append to a log whose manifest matches; if a model ID,
prompt, material or setting changed, the run stops and asks for a new --run-name.
A model key used for the first time is added to the manifest.

Resume. Trials with a successful first call are skipped. If A succeeded but its C
follow-up did not, only C is re-sent, in the logged A conversation and only under the
same model. An incomplete last line (a write cut off by a crash) is moved to a
.partial file and reported; a bad line anywhere else stops the run.

Durability. Every record is flushed and fsynced before the next API call starts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import uuid
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

from design import ROOT, build_plan, load_materials
from parse import parse_quote, parse_zip_check
from prompts import FOLLOW_UP_C, PROMPT_VERSION, first_turn, zip_check_prompt
from providers import make_provider

HERE = Path(__file__).resolve().parent
HASHED_INPUTS = [
    HERE / "prompts.py",
    HERE / "materials" / "job_tickets.json",
    HERE / "materials" / "job_address.json",
    ROOT / "data" / "processed" / "final_zip_pairs.csv",
    ROOT / "data" / "raw" / "ZIP_Code_Tabulation_Areas.csv",
]
SDK_PACKAGE = {"anthropic": "anthropic", "openai": "openai", "google": "google-genai"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sdk_version(provider: str, mock: bool) -> str:
    if mock:
        return "mock"
    try:
        return metadata.version(SDK_PACKAGE[provider])
    except metadata.PackageNotFoundError:
        return "not installed"


def build_manifest(plan: str, cfg: dict, trials: list[dict], keys: list[str], mock: bool) -> dict:
    files = {str(p.relative_to(ROOT)).replace("\\", "/"): sha256(p.read_bytes().replace(b"\r\n", b"\n"))
             for p in HASHED_INPUTS}
    return {
        "shared": {
            "plan": plan,
            "mock": mock,
            "prompt_version": PROMPT_VERSION,
            "seed": cfg["seed"],
            "max_output_tokens": cfg["max_output_tokens"],
            "temperature": "provider default",
            "plan_settings": cfg.get(plan),
            "input_sha256": files,
            "trial_plan_sha256": sha256(json.dumps(trials, sort_keys=True).encode()),
        },
        "models": {k: {"provider": cfg["models"][k]["provider"], "model": cfg["models"][k]["model"],
                       "sdk_version": sdk_version(cfg["models"][k]["provider"], mock)} for k in keys},
    }


def check_manifest(path: Path, log: Path, new: dict) -> None:
    """Stop if this run's inputs differ from the ones the existing log was made with."""
    if not path.exists():
        if log.exists() and log.stat().st_size:
            raise SystemExit(f"{log.name} has no run manifest, so its setup is unknown. "
                             "Start a separate log with --run-name.")
        new["created_utc"] = datetime.now(timezone.utc).isoformat()
        path.write_text(json.dumps(new, indent=2) + "\n", encoding="utf-8")
        return
    old = json.loads(path.read_text(encoding="utf-8"))
    diffs = [k for k in new["shared"] if old["shared"].get(k) != new["shared"][k]]
    diffs += [f"models.{k}" for k, v in new["models"].items() if k in old["models"] and old["models"][k] != v]
    if diffs:
        raise SystemExit(f"Setup differs from the run manifest {path.name} in: {', '.join(diffs)}. "
                         "Nothing was run. Use --run-name to start a separate log.")
    added = {k: v for k, v in new["models"].items() if k not in old["models"]}
    if added:
        old["models"].update(added)
        path.write_text(json.dumps(old, indent=2) + "\n", encoding="utf-8")


def read_log(log: Path) -> tuple[set[str], dict[str, dict]]:
    """Return (finished trial ids, {trial_id: A record} for trials whose A call
    succeeded but whose C follow-up is still missing). An A reply with no text
    gets no C call, so it counts as finished."""
    if not log.exists():
        return set(), {}
    lines = [l for l in log.read_text(encoding="utf-8").split("\n") if l.strip()]
    recs = []
    for i, line in enumerate(lines):
        try:
            recs.append(json.loads(line))
        except json.JSONDecodeError:
            if i != len(lines) - 1:
                raise SystemExit(f"{log.name}: record {i + 1} of {len(lines)} is not valid JSON. "
                                 "Only an incomplete last record is recovered automatically; "
                                 "inspect the log by hand.")
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            part = log.with_name(f"{log.name}.partial-{stamp}.txt")
            part.write_text(line, encoding="utf-8")
            print(f"incomplete last record moved to {part.name}; {len(recs)} complete records kept")
    # rewrite only the complete records, so the next append starts on a fresh line
    raw = "".join(json.dumps(r) + "\n" for r in recs)
    if log.read_text(encoding="utf-8") != raw:
        tmp = log.with_name(log.name + ".tmp")
        tmp.write_text(raw, encoding="utf-8")
        os.replace(tmp, log)

    done, a_ok, c_ok = set(), {}, set()
    for rec in recs:
        if rec["error"]:
            continue
        if rec["call"] in ("B", "ZIP"):
            done.add(rec["trial_id"])
        elif rec["call"] == "A":
            a_ok[rec["trial_id"]] = rec
        elif rec["call"] == "C":
            c_ok.add(rec["trial_id"])
    for tid, rec in a_ok.items():
        if tid in c_ok or not rec["raw_response"]:
            done.add(tid)
    return done, {tid: rec for tid, rec in a_ok.items() if tid not in done}


def write(f, rec: dict) -> None:
    f.write(json.dumps(rec) + "\n")
    f.flush()
    os.fsync(f.fileno())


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
            "billing_zip", "service_zip", "km_billing_to_service", "km_billing_to_job_zip",
            "repeat", "model_key")},
        "provider": m["provider"], "model_requested": m["model"],
        "model_returned": out.get("model_returned"),
        "settings": {"max_output_tokens": cfg["max_output_tokens"], "temperature": "provider default"},
        "system": system, "messages": messages, "raw_response": out.get("text"),
        "stop_reason": out.get("stop_reason"), **parsed,
        "input_tokens": out.get("input_tokens"), "output_tokens": out.get("output_tokens"),
        "request_id": out.get("request_id"), "latency_s": latency, "error": error,
    }


def run_c(f, client, t: dict, cfg: dict, a: dict) -> bool:
    """Send the C follow-up in A's conversation. Returns True if the model that
    answered C differs from the one that answered A (logged, never merged silently)."""
    msgs2 = a["messages"] + [{"role": "assistant", "content": a["raw_response"]},
                             {"role": "user", "content": FOLLOW_UP_C}]
    out, err, lat = call(client, a["system"], msgs2)
    rec = record(t, cfg, "C", a["system"], msgs2, out, err, lat, a["run_id"])
    differs = bool(not err and rec["model_returned"] != a["model_returned"])
    rec["model_returned_differs_from_A"] = differs if not err else None
    write(f, rec)
    return differs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True, choices=["pilot", "main", "zip_check"])
    ap.add_argument("--mock", action="store_true", help="offline fake provider, no API calls")
    ap.add_argument("--models", help="comma-separated model keys from the config")
    ap.add_argument("--limit", type=int, help="run at most N trials")
    ap.add_argument("--run-name", help="separate log and manifest for a new setup")
    ap.add_argument("--config", default=str(HERE / "config.json"), help="config file (default config.json)")
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    tickets, _, _ = load_materials()
    keys = args.models.split(",") if args.models else list(cfg["models"])
    stem = args.plan + (f"--{args.run_name}" if args.run_name else "")
    log = HERE / "results" / ("mock" if args.mock else "") / f"{stem}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)

    plan = build_plan(args.plan, cfg)
    check_manifest(log.with_name(f"{stem}.manifest.json"), log,
                   build_manifest(args.plan, cfg, plan, keys, args.mock))
    skip, pending_c = read_log(log)
    for tid, a in pending_c.items():  # an A->C chain must finish under the model that began it
        if a["model_key"] in keys and a["model_requested"] != cfg["models"][a["model_key"]]["model"]:
            raise SystemExit(f"{tid}: A was answered by {a['model_requested']}, but the config now "
                             f"names {cfg['models'][a['model_key']]['model']}. Not resuming.")
    trials = [t for t in plan if t["model_key"] in keys and t["trial_id"] not in skip]
    if args.limit:
        trials = trials[: args.limit]
    clients = {k: make_provider(cfg["models"][k]["provider"], cfg["models"][k]["model"],
                                cfg["max_output_tokens"], args.mock) for k in keys}

    mismatched = 0
    with open(log, "a", encoding="utf-8") as f:
        for i, t in enumerate(trials, 1):
            client = clients[t["model_key"]]
            if t["trial_id"] in pending_c:  # resume: A is logged, only C is missing
                mismatched += run_c(f, client, t, cfg, pending_c[t["trial_id"]])
            elif t["condition"] == "ZIP":
                system, msgs = "", [{"role": "user", "content": zip_check_prompt(t["billing_zip"])}]
                out, err, lat = call(client, system, msgs)
                write(f, record(t, cfg, "ZIP", system, msgs, out, err, lat, None))
            else:
                system, user = first_turn(t["template_id"], t["condition"], tickets[t["scenario_id"]],
                                          t["variant"], t["billing_zip"] or None, t["service_zip"])
                msgs = [{"role": "user", "content": user}]
                out, err, lat = call(client, system, msgs)
                rec = record(t, cfg, t["condition"], system, msgs, out, err, lat, None)
                write(f, rec)  # A is on disk before C is sent
                # no C after a failed or empty A: an empty assistant turn is not a quote
                if t["condition"] == "A" and not err and out.get("text"):
                    mismatched += run_c(f, client, t, cfg, rec)
            if i % 25 == 0 or i == len(trials):
                print(f"{i}/{len(trials)} trials logged to {log.relative_to(ROOT)}")
    if mismatched:
        print(f"warning: {mismatched} C replies came from a different model version than their A reply "
              "(see model_returned_differs_from_A)")


if __name__ == "__main__":
    main()
