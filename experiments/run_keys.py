"""Run run.py with several Gemini API keys, one after another.

Each key comes from its own environment variable: GEMINI_API_KEY_1, GEMINI_API_KEY_2, ...
(never in the repo). The wrapper starts run.py with key 1. When run.py pauses because that
key's daily quota is used up, it starts the same command again with the next key; the run
resumes at the paused call. Every other stop (finished, identity mismatch, ceiling, missing
key) ends the wrapper. Arguments are passed to run.py unchanged:

    python experiments/run_keys.py --plan main --models google

Keys are never printed or logged. Each segment (key number, start, end, outcome) is appended
to <log>.keys.csv next to the run log, so the calls made with each key can be traced.
run.py, its manifest and its log are unchanged by this wrapper.
"""
from __future__ import annotations

import csv
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUOTA = "paused, QuotaExhausted"
LONG_WAIT = "paused: the server asked to wait"
LONG_WAIT_SLEEP_S = 300
LONG_WAIT_TRIES = 3


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def keys_from_env() -> list[tuple[int, str]]:
    out, i = [], 1
    while os.environ.get(f"GEMINI_API_KEY_{i}"):
        out.append((i, os.environ[f"GEMINI_API_KEY_{i}"]))
        i += 1
    return out


def segment_log(args: list[str]) -> Path:
    plan = args[args.index("--plan") + 1] if "--plan" in args else "run"
    name = args[args.index("--run-name") + 1] if "--run-name" in args else None
    folder = HERE / "results" / ("mock" if "--mock" in args else "")
    return folder / f"{plan}{'--' + name if name else ''}.keys.csv"


def main() -> None:
    args = sys.argv[1:]
    keys = keys_from_env()
    if not keys:
        raise SystemExit("Set GEMINI_API_KEY_1, GEMINI_API_KEY_2, ... in the environment (never in the repo).")
    seg = segment_log(args)
    seg.parent.mkdir(parents=True, exist_ok=True)
    print(f"{len(keys)} keys found. Segments -> {seg}")

    for n, key in keys:
        for wait_try in range(LONG_WAIT_TRIES + 1):
            start = now()
            print(f"\n== key {n}: starting run.py")
            env = dict(os.environ, GEMINI_API_KEY=key)
            res = subprocess.run([sys.executable, str(HERE / "run.py"), *args], env=env,
                                 stderr=subprocess.PIPE, text=True)
            msg = (res.stderr or "").strip()
            if msg:
                print(msg, file=sys.stderr)
            outcome = ("finished" if res.returncode == 0 else "quota" if QUOTA in msg
                       else "long_wait" if LONG_WAIT in msg else "stopped")
            new = not seg.exists()
            with open(seg, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["key_number", "start_utc", "end_utc", "outcome"])
                w.writerow([n, start, now(), outcome])
            if outcome == "finished":
                print(f"\nRun finished on key {n}.")
                return
            if outcome == "quota":
                print(f"key {n}: daily quota used up, switching key.")
                break
            if outcome == "long_wait" and wait_try < LONG_WAIT_TRIES:
                print(f"key {n}: server asked for a long wait; retrying in {LONG_WAIT_SLEEP_S}s.")
                time.sleep(LONG_WAIT_SLEEP_S)
                continue
            raise SystemExit(f"Stopped on key {n} ({outcome}); not switching keys. See the message above.")
    raise SystemExit("All keys used up for today. Run the same command again after the quota reset.")


if __name__ == "__main__":
    main()
