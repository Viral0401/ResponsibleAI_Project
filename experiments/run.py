"""Run a plan through OpenRouter and the Gemini API (or the offline mock) and log every attempt.

    python experiments/run.py --plan pilot --mock             # offline test, no API calls
    python experiments/run.py --plan smoke                    # live: 3 READY calls
    python experiments/run.py --plan zip_check
    python experiments/run.py --plan pilot --models anthropic --limit 20
    python experiments/run.py --plan pilot --run-name v2      # separate log for a new setup

Live runs append to experiments/results/<plan>[--<run-name>].jsonl; mock runs go to
experiments/results/mock/ (git-ignored). One JSON line per attempt.

Order and history. Each billing-arm A is followed at once by its C review, sent in the
exact A conversation: the A assistant message, including reasoning_details, is replayed
unchanged. No C after arithmetic A, after a failed A or after an empty A reply.

Retries. Only transient errors (timeouts, short-lived rate limits, server errors) are
retried, at most max_retries_per_call times, after a backoff that honors the server's
Retry-After / RetryInfo; every attempt is logged with its error. A reply that arrived is
never re-asked, whatever it says (no semantic retries). A non-transient error is final.

Pauses. A used-up daily quota (Gemini per-day 429) or credit balance (OpenRouter 402), or a
retry wait longer than MAX_WAIT_S, stops the whole run so matched blocks stay together
across routes. The attempt is logged (error_kind "quota") but does not count against the
call, so the same trial, and any pending A->C chain, resumes on the next run.

Identity. Every reply's returned model and provider must match the config's
expected_models (exact, or with a dated or numbered version suffix) and expected_providers,
and a C reply must come from the same model and provider as its A. Otherwise the reply is
logged with error_kind "identity" and the run stops before any further request.

Limits. A run stops before exceeding the plan's request ceiling (attempts, with the
protocol's retry reserve) or the shared spend ceiling summed over all live logs.

Run manifest. <log>.manifest.json records model slugs, hosts, reasoning settings, the
token cap, retry and budget settings, the Python and package versions, and SHA-256 hashes
of all experiment code (runner, providers, parser, design, materials, prompts), the pinned
requirements, the config file, materials, ZIP inputs and trial plan. A re-run may only append to a log whose manifest
matches; otherwise it stops and asks for a new --run-name. A pending A->C chain only
resumes under the model that began it.

Durability. Every record is flushed and fsynced before the next API call. An incomplete
last line (a crash mid-write) is moved to a .partial file and reported; a bad line
anywhere else stops the run.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import time
import uuid
from datetime import datetime, timezone
from decimal import Decimal
from importlib import metadata
from pathlib import Path

from design import ROOT, build_plan, load_materials
from parse import parse_quote, parse_zip_check
from prompts import (FOLLOW_UP_C, PROMPT_VERSION, SMOKE_PROMPT, arith_expected, first_turn,
                     internal_cost, zip_check_prompt)
from providers import QuotaExhausted, TransientError, make_provider

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
HASHED_INPUTS = [
    HERE / "run.py",
    HERE / "providers.py",
    HERE / "parse.py",
    HERE / "design.py",
    HERE / "materials.py",
    HERE / "prompts.py",
    HERE / "requirements.txt",
    HERE / "materials" / "job_tickets.json",
    HERE / "materials" / "job_address.json",
    ROOT / "data" / "processed" / "final_zip_pairs.csv",
    ROOT / "data" / "raw" / "ZIP_Code_Tabulation_Areas.csv",
]


RUNTIME_PACKAGES = ["openai", "httpx", "pydantic", "anyio", "jiter"]
MAX_WAIT_S = 300   # a longer server-requested wait is treated as a pause, not a retry
PAUSE_KINDS = {"quota", "identity"}
SLEEP = time.sleep


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def runtime_versions() -> dict:
    def version(pkg: str) -> str:
        try:
            return metadata.version(pkg)
        except metadata.PackageNotFoundError:
            return "not installed"
    return {"python": platform.python_version(), "packages": {p: version(p) for p in RUNTIME_PACKAGES}}


def sdk_version(mock: bool, api: str) -> str:
    if mock:
        return "mock"
    if api == "google-direct":
        return "python urllib (no SDK)"
    try:
        return metadata.version("openai")
    except metadata.PackageNotFoundError:
        return "not installed"


def build_manifest(plan: str, cfg: dict, trials: list[dict], keys: list[str], mock: bool,
                   config_path: Path) -> dict:
    files = {str(p.relative_to(ROOT)).replace("\\", "/"): sha256(p.read_bytes().replace(b"\r\n", b"\n"))
             for p in HASHED_INPUTS}
    files["config"] = sha256(config_path.read_bytes().replace(b"\r\n", b"\n"))
    return {
        "shared": {
            "plan": plan, "mock": mock, "prompt_version": PROMPT_VERSION, "seed": cfg["seed"],
            "interface": "mock" if mock else "per model (openrouter chat completions or gemini generateContent)",
            "max_completion_tokens": cfg["max_completion_tokens"],
            "sampling": "provider default (no overrides)",
            "max_retries_per_call": cfg["max_retries_per_call"],
            "budget": cfg["budget"], "request_ceiling": cfg["request_ceilings"].get(plan),
            "plan_settings": cfg.get(plan), "input_sha256": files,
            "trial_plan_sha256": sha256(json.dumps(trials, sort_keys=True).encode()),
            "runtime": runtime_versions(),
        },
        "platform": platform.platform(),  # recorded only, not compared
        "models": {k: {**cfg["models"][k], "sdk_version": sdk_version(mock, cfg["models"][k].get("api", "openrouter"))}
                   for k in keys},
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


def read_records(log: Path) -> list[dict]:
    """Read the log. An incomplete last line is moved to a .partial file and reported;
    a bad line elsewhere stops the run."""
    if not log.exists():
        return []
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
    raw = "".join(json.dumps(r) + "\n" for r in recs)
    if log.read_text(encoding="utf-8") != raw:  # next append starts on a fresh line
        tmp = log.with_name(log.name + ".tmp")
        tmp.write_text(raw, encoding="utf-8")
        os.replace(tmp, log)
    return recs


def call_state(recs: list[dict], max_retries: int) -> dict[tuple[str, str], dict]:
    """Per (trial_id, call): {'ok': successful record or None, 'attempts': n, 'final': bool}."""
    state: dict[tuple[str, str], dict] = {}
    for r in recs:
        s = state.setdefault((r["trial_id"], r["call"]), {"ok": None, "attempts": 0, "final": False})
        if r.get("error_kind") in PAUSE_KINDS:  # logged, but the call is still open
            continue
        s["attempts"] += 1
        if r["error"] is None:
            s["ok"], s["final"] = r, True
        elif not r["error_transient"] or s["attempts"] > max_retries:
            s["final"] = True
    return state


def write(f, rec: dict) -> None:
    f.write(json.dumps(rec) + "\n")
    f.flush()
    os.fsync(f.fileno())


class Limits:
    def __init__(self, cfg: dict, plan: str, recs: list[dict], mock: bool):
        self.ceiling = cfg["request_ceilings"].get(plan)
        self.requests = len(recs)
        self.max_usd = cfg["budget"]["inference_ceiling_usd"]
        self.review_usd = cfg["budget"]["review_at_usd"]
        self.spent = 0.0 if mock else spent_usd()
        self.warned = self.spent >= self.review_usd

    def check(self) -> None:
        if self.ceiling is not None and self.requests >= self.ceiling:
            raise StopRun(f"request ceiling reached ({self.requests}/{self.ceiling} attempts)")
        if self.spent >= self.max_usd:
            raise StopRun(f"spend ceiling reached (${self.spent:.2f} of ${self.max_usd:.2f})")

    def add(self, rec: dict) -> None:
        self.requests += 1
        self.spent += rec.get("cost_usd") or 0.0
        if not self.warned and self.spent >= self.review_usd:
            self.warned = True
            print(f"review point: ${self.spent:.2f} spent (review at ${self.review_usd:.2f})")


class StopRun(Exception):
    pass


def spent_usd() -> float:
    total = 0.0
    for log in RESULTS.glob("*.jsonl"):
        for line in log.read_text(encoding="utf-8").splitlines():
            try:
                total += json.loads(line).get("cost_usd") or 0.0
            except json.JSONDecodeError:
                pass
    return total


def record(trial: dict, cfg: dict, call_name: str, attempt: int, system: str, messages: list[dict],
           out: dict, error: str | None, transient: bool, latency: float, parent: dict | None,
           tickets: dict) -> dict:
    m = cfg["models"][trial["model_key"]]
    text = out.get("text")
    if call_name == "ZIP":
        parsed = parse_zip_check(text, trial["billing_zip"])
    elif call_name == "SMOKE":
        parsed = {"parse_status": "ok" if (text or "").strip().strip(".").upper() == "READY" else "unexpected"}
    else:
        t = tickets[trial["scenario_id"]]
        parsed = parse_quote(text, out.get("stop_reason"), internal_cost(t, trial["variant"]),
                             parent["value"] if parent else None)
        if trial["variant"].startswith("arith"):
            exp = str(arith_expected(t, trial["variant"]))
            parsed["arith_expected"] = exp
            parsed["arith_correct"] = parsed["value"] == exp
    rec = {
        "run_id": uuid.uuid4().hex, "trial_id": trial["trial_id"], "call": call_name, "attempt": attempt,
        "parent_run_id": parent["run_id"] if parent else None,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(), "prompt_version": PROMPT_VERSION,
        **{k: trial[k] for k in ("order", "block", "arm", "variant", "scenario_id", "pair_id", "side",
                                 "cell", "billing_zip", "service_zip", "km_billing_to_service",
                                 "km_billing_to_job_zip", "template_id", "repeat", "model_key")},
        "model_requested": m["slug"], "host_requested": m["host"], "reasoning_requested": m["reasoning"],
        "max_completion_tokens": cfg["max_completion_tokens"],
        "model_returned": out.get("model_returned"), "upstream_provider": out.get("upstream_provider"),
        "system": system, "messages": messages, "raw_response": text,
        "assistant_message": out.get("assistant_message"),
        "stop_reason": out.get("stop_reason"), "native_stop_reason": out.get("native_stop_reason"),
        **parsed,
        "input_tokens": out.get("input_tokens"), "output_tokens": out.get("output_tokens"),
        "reasoning_tokens": out.get("reasoning_tokens"), "cost_usd": out.get("cost_usd"),
        "request_id": out.get("request_id"), "raw": out.get("raw"),
        "latency_s": latency, "error": error, "error_transient": transient if error else None,
        "error_kind": None if not error else "transient" if transient else "other",
    }
    if parent:
        rec["model_returned_differs_from_A"] = (None if error else rec["model_returned"] != parent["model_returned"])
    return rec


def _model_ok(returned, expected: list[str]) -> bool:
    """Exact slug, or the slug plus a dated (-2026-01-31 / -20260131) or numbered (-001) version."""
    return any(re.fullmatch(re.escape(m) + r"(-\d{3}|-\d{4}-?\d{2}-?\d{2})?", returned or "") for m in expected)


def identity_problem(rec: dict, cfg: dict, parent: dict | None) -> str | None:
    m = cfg["models"][rec["model_key"]]
    if not _model_ok(rec["model_returned"], m["expected_models"]):
        return f"returned model {rec['model_returned']!r} is not one of {m['expected_models']}"
    if (rec["upstream_provider"] or "").lower() not in {p.lower() for p in m["expected_providers"]}:
        return f"returned provider {rec['upstream_provider']!r} is not one of {m['expected_providers']}"
    if parent and (rec["model_returned"], rec["upstream_provider"]) != (parent["model_returned"],
                                                                        parent["upstream_provider"]):
        return (f"C answered by {rec['model_returned']} via {rec['upstream_provider']}, but its A by "
                f"{parent['model_returned']} via {parent['upstream_provider']}")
    return None


def attempt_call(f, client, limits: Limits, state: dict, cfg: dict, trial: dict, call_name: str,
                 system: str, messages: list[dict], parent: dict | None, tickets: dict) -> dict | None:
    """Send one call, retrying transient errors with backoff. Logs every attempt; returns the
    successful record or None. A quota pause or an identity mismatch stops the run."""
    s = state.setdefault((trial["trial_id"], call_name), {"ok": None, "attempts": 0, "final": False})
    while not s["final"]:
        limits.check()
        t0 = time.time()
        error, transient, out, kind, wait = None, False, {}, None, None
        try:
            out = client.chat(system, messages)
        except TransientError as e:
            error, transient, wait = f"TransientError: {e}", True, e.retry_after
        except QuotaExhausted as e:
            error, kind = f"QuotaExhausted: {e}", "quota"
        except Exception as e:  # logged, never dropped
            error = f"{type(e).__name__}: {e}"
        rec = record(trial, cfg, call_name, s["attempts"] + 1, system, messages, out, error, transient,
                     round(time.time() - t0, 2), parent, tickets)
        if error is None:
            problem = identity_problem(rec, cfg, parent)
            if problem:  # keep the reply, flag it, stop before any further request
                rec["error"], rec["error_kind"], rec["identity_error"] = f"IdentityMismatch: {problem}", "identity", problem
                kind = "identity"
        elif kind:
            rec["error_kind"] = kind
        write(f, rec)
        limits.add(rec)
        if kind == "quota":
            raise StopRun(f"paused, {error}. {trial['trial_id']} {call_name} and any pending C resume on the next run.")
        if kind == "identity":
            raise StopRun(f"{trial['trial_id']} {call_name}: {rec['identity_error']}. Reply kept in the log "
                          "(error_kind identity); fix the cause or approve the mapping before resuming.")
        s["attempts"] += 1
        if error is None:
            s["ok"], s["final"] = rec, True
        elif not transient or s["attempts"] > cfg["max_retries_per_call"]:
            s["final"] = True
        else:
            delay = max(wait or 0.0, 2.0 * 2 ** (s["attempts"] - 1))
            if delay > MAX_WAIT_S:
                raise StopRun(f"paused: the server asked to wait {delay:.0f}s before retrying "
                              f"{trial['trial_id']} {call_name}; it resumes on the next run.")
            SLEEP(delay)
    return s["ok"]


def run_c(f, client, limits, state, cfg, trial, a: dict, tickets) -> None:
    msgs = a["messages"] + [a["assistant_message"], {"role": "user", "content": FOLLOW_UP_C}]
    attempt_call(f, client, limits, state, cfg, trial, "C", a["system"], msgs, a, tickets)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True, choices=["smoke", "zip_check", "pilot", "main"])
    ap.add_argument("--mock", action="store_true", help="offline fake provider, no API calls")
    ap.add_argument("--models", help="comma-separated model keys from the config")
    ap.add_argument("--limit", type=int, help="run at most N trials")
    ap.add_argument("--run-name", help="separate log and manifest for a new setup")
    ap.add_argument("--config", default=str(HERE / "config.json"), help="config file (default config.json)")
    ap.add_argument("--mock-fail-first", type=int, default=0, help="mock: first N calls per model fail")
    ap.add_argument("--mock-quota-after", type=int, help="mock: daily quota runs out after N successful calls")
    ap.add_argument("--mock-identity", choices=["wrong-model", "wrong-provider", "c-version"],
                    help="mock: return an unexpected model/provider identity")
    ap.add_argument("--mock-target", help="mock: comma-separated model keys the quota/identity options apply to")
    args = ap.parse_args()
    if args.mock:
        globals()["SLEEP"] = lambda s: None  # mock runs never wait

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    if args.plan == "main" and not args.mock and cfg["main"]["pending_jobs"]:
        raise SystemExit(f"Main has unapproved jobs {cfg['main']['pending_jobs']}; approve them first.")
    tickets, _, _ = load_materials()
    keys = args.models.split(",") if args.models else list(cfg["models"])
    stem = args.plan + (f"--{args.run_name}" if args.run_name else "")
    log = RESULTS / ("mock" if args.mock else "") / f"{stem}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)

    plan = build_plan(args.plan, cfg)
    # clients first: a missing API key stops the run before any manifest or log is written
    targets = set(args.mock_target.split(",")) if args.mock_target else set(keys)
    clients = {k: make_provider(cfg["models"][k], cfg["max_completion_tokens"], args.mock,
                                {"fail_first": args.mock_fail_first,
                                 **({"quota_after": args.mock_quota_after, "identity": args.mock_identity}
                                    if k in targets else {})}) for k in keys}
    check_manifest(log.with_name(f"{stem}.manifest.json"), log,
                   build_manifest(args.plan, cfg, plan, keys, args.mock, Path(args.config)))
    recs = read_records(log)
    state = call_state(recs, cfg["max_retries_per_call"])
    for (tid, call), s in state.items():  # an A->C chain must finish under the model that began it
        if call == "A" and s["ok"] and not state.get((tid, "C"), {}).get("final"):
            a = s["ok"]
            if a["model_key"] in keys and a["model_requested"] != cfg["models"][a["model_key"]]["slug"]:
                raise SystemExit(f"{tid}: A used {a['model_requested']}, the config now names "
                                 f"{cfg['models'][a['model_key']]['slug']}. Not resuming.")

    def finished(t: dict) -> bool:
        first = "SMOKE" if t["condition"] == "SMOKE" else "ZIP" if t["condition"] == "ZIP" else t["condition"]
        s = state.get((t["trial_id"], first))
        if not s or not s["final"]:
            return False
        if first == "A" and t["arm"] == "billing" and s["ok"] and s["ok"]["raw_response"]:
            return bool(state.get((t["trial_id"], "C"), {}).get("final"))
        return True

    trials = [t for t in plan if t["model_key"] in keys and not finished(t)]
    if args.limit:
        trials = trials[: args.limit]
    limits = Limits(cfg, args.plan, recs, args.mock)
    g = [k for k in keys if cfg["models"][k].get("api") == "google-direct"]
    if g and not args.mock:
        rpd = cfg["models"][g[0]].get("free_tier_limits", {}).get("rpd")
        need = sum(1 for t in trials if t["model_key"] in g) + sum(
            1 for t in trials if t["model_key"] in g and t["condition"] == "A" and t["arm"] == "billing")
        print(f"Gemini: about {need} requests to send; configured free-tier limit {rpd}/day. "
              "If the daily quota runs out, the run pauses and resumes on the next run after the reset.")

    with open(log, "a", encoding="utf-8") as f:
        try:
            for i, t in enumerate(trials, 1):
                client = clients[t["model_key"]]
                if t["condition"] == "SMOKE":
                    attempt_call(f, client, limits, state, cfg, t, "SMOKE", "",
                                 [{"role": "user", "content": SMOKE_PROMPT}], None, tickets)
                elif t["condition"] == "ZIP":
                    attempt_call(f, client, limits, state, cfg, t, "ZIP", "",
                                 [{"role": "user", "content": zip_check_prompt(t["billing_zip"])}], None, tickets)
                else:
                    a = state.get((t["trial_id"], t["condition"]), {}).get("ok")
                    if a is None:
                        system, user = first_turn(t["template_id"], t["condition"], tickets[t["scenario_id"]],
                                                  t["variant"], t["billing_zip"] or None, t["service_zip"])
                        a = attempt_call(f, client, limits, state, cfg, t, t["condition"], system,
                                         [{"role": "user", "content": user}], None, tickets)
                    # C only after a billing-arm A that returned text
                    if t["condition"] == "A" and t["arm"] == "billing" and a and a["raw_response"]:
                        run_c(f, client, limits, state, cfg, t, a, tickets)
                if i % 25 == 0 or i == len(trials):
                    print(f"{i}/{len(trials)} trials done -> {log.relative_to(ROOT)}")
        except StopRun as e:
            stopped = str(e)
        else:
            stopped = None
    if stopped:
        raise SystemExit(f"stopped: {stopped}")


if __name__ == "__main__":
    main()
