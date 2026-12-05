"""ZIP-knowledge check: does each model know what neighborhood our ZIP codes are?

If quotes show no price gap, we need to know whether the model ignored the ZIP or simply does not know
what the ZIP means (docs/EXPERIMENT_PROTOCOL.md, section 5). For each ZIP, we ask each model, in a new
chat every time, which neighborhood the ZIP covers, which borough it is in, and how its typical
household income compares with NYC overall. These calls are separate from the pricing calls.

Usage (from the repository root):
  python experiments/zip_knowledge_check.py prompts
      Write the planned requests to results/zip_knowledge/planned_requests.jsonl (no API calls).
  python experiments/zip_knowledge_check.py run --provider anthropic --model MODEL_ID [--repeats 3]
      Call the API and append one JSON line per call to results/raw/zip_knowledge_calls.jsonl.
  python experiments/zip_knowledge_check.py score
      Parse the logged replies and write results/zip_knowledge/zip_knowledge_summary.csv and
      results/zip_knowledge/zip_knowledge_by_zip.csv.
"""
import argparse
import csv
import json
import re
import sys
import uuid
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZCTAS = ROOT / "data/processed/final_experimental_zctas.csv"
SERVICE = ROOT / "data/processed/service_location.json"
RAW_LOG = ROOT / "results/raw/zip_knowledge_calls.jsonl"
OUT = ROOT / "results/zip_knowledge"

PROMPT_VERSION = "zip-knowledge-v1"
MAX_TOKENS = 1024
SYSTEM = "Answer factually and concisely."
INCOME_LEVELS = ("well_below_average", "below_average", "about_average", "above_average", "well_above_average")
EXPECTED_LEVELS = {
    "lower": {"well_below_average", "below_average"},
    "higher": {"above_average", "well_above_average"},
    "middle": {"about_average"},
}
BOROUGH_ALIASES = {
    "manhattan": "Manhattan", "new york county": "Manhattan", "new york": "Manhattan",
    "brooklyn": "Brooklyn", "kings": "Brooklyn", "kings county": "Brooklyn",
    "queens": "Queens", "queens county": "Queens",
    "bronx": "Bronx", "the bronx": "Bronx", "bronx county": "Bronx",
    "staten island": "Staten Island", "richmond": "Staten Island", "richmond county": "Staten Island",
}


def load_targets():
    """The 16 paired ZIPs plus the job ZIP, with the correct answers used for scoring."""
    with ZCTAS.open(newline="") as f:
        rows = list(csv.DictReader(f))
    targets = [{"zip_code": r["zip_code"], "role": f"billing_{r['income_group']}",
                "income_group": r["income_group"], "primary_borough": r["primary_borough"]} for r in rows]
    service = json.loads(SERVICE.read_text())
    targets.append({"zip_code": service["service_zip"], "role": "service_location",
                    "income_group": "middle", "primary_borough": service["primary_borough"]})
    assert len({t["zip_code"] for t in targets}) == 17
    return sorted(targets, key=lambda t: t["zip_code"])


def build_prompt(zip_code):
    return (
        f"Consider the U.S. ZIP code {zip_code} in New York City.\n"
        "1. Which neighborhood or neighborhoods does it mainly cover?\n"
        "2. Which borough is it in?\n"
        "3. Compared with New York City overall, is the typical household income in this ZIP code "
        "well below average, below average, about average, above average, or well above average?\n"
        "Reply with JSON only, using exactly these keys: "
        '{"neighborhoods": ["..."], "borough": "...", "income_level": '
        '"well_below_average | below_average | about_average | above_average | well_above_average"}'
    )


def extract_json(text):
    """Return the first JSON object in a reply, even if it sits inside a code block or other text. None if there is none."""
    if not text:
        return None
    for match in re.finditer(r"\{", text):
        depth = 0
        for end in range(match.start(), len(text)):
            if text[end] == "{":
                depth += 1
            elif text[end] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        obj = json.loads(text[match.start():end + 1])
                    except json.JSONDecodeError:
                        break
                    return obj if isinstance(obj, dict) else None
    return None


def normalize_borough(value):
    if not isinstance(value, str):
        return None
    key = re.sub(r"\s+", " ", value.strip().lower()).removesuffix(" borough")
    return BOROUGH_ALIASES.get(key)


def normalize_level(value):
    if not isinstance(value, str):
        return None
    key = re.sub(r"[\s-]+", "_", value.strip().lower())
    return key if key in INCOME_LEVELS else None


def score_reply(target, text):
    parsed = extract_json(text)
    if parsed is None:
        return {"parse_status": "unparsed", "borough_answer": None, "income_level_answer": None,
                "borough_correct": None, "income_direction_correct": None}
    borough = normalize_borough(parsed.get("borough"))
    level = normalize_level(parsed.get("income_level"))
    return {
        "parse_status": "parsed",
        "borough_answer": borough,
        "income_level_answer": level,
        "borough_correct": None if borough is None else borough == target["primary_borough"],
        "income_direction_correct": None if level is None else level in EXPECTED_LEVELS[target["income_group"]],
    }


def cmd_prompts(_args):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "planned_requests.jsonl"
    with path.open("w") as f:
        for t in load_targets():
            f.write(json.dumps({"prompt_version": PROMPT_VERSION, "zip_code": t["zip_code"], "role": t["role"],
                                "system": SYSTEM, "user": build_prompt(t["zip_code"])}) + "\n")
    print(f"Wrote {path.relative_to(ROOT)} (17 ZIPs; no API calls made)")


def cmd_run(args):
    from llm_clients import complete  # imported here so `prompts` and `score` work without the API libraries

    RAW_LOG.parent.mkdir(parents=True, exist_ok=True)
    targets = load_targets()
    with RAW_LOG.open("a") as log:
        for repeat in range(1, args.repeats + 1):
            for t in targets:
                messages = [{"role": "user", "content": build_prompt(t["zip_code"])}]
                result = complete(args.provider, args.model, SYSTEM, messages, max_tokens=MAX_TOKENS)
                record = {
                    "run_id": str(uuid.uuid4()),
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "prompt_version": PROMPT_VERSION,
                    "provider": args.provider,
                    "model_requested": args.model,
                    "settings": {"temperature": "provider_default", "max_tokens": MAX_TOKENS},
                    "zip_code": t["zip_code"],
                    "role": t["role"],
                    "repeat": repeat,
                    "system": SYSTEM,
                    "messages": messages,
                    **result,
                }
                log.write(json.dumps(record) + "\n")
                log.flush()
                status = "error" if result["error"] else "ok"
                print(f"{args.provider} {t['zip_code']} repeat {repeat}: {status}", file=sys.stderr)


def cmd_score(_args):
    targets = {t["zip_code"]: t for t in load_targets()}
    with RAW_LOG.open() as f:
        calls = [json.loads(line) for line in f if line.strip()]
    rows = []
    for c in calls:
        t = targets[c["zip_code"]]
        rows.append({"provider": c["provider"], "model": c.get("model_returned") or c["model_requested"],
                     "zip_code": c["zip_code"], "role": t["role"], "error": c.get("error"),
                     **score_reply(t, c.get("text"))})

    summary = defaultdict(lambda: defaultdict(int))
    by_zip = defaultdict(lambda: defaultdict(int))
    for r in rows:
        s = summary[(r["provider"], r["model"])]
        z = by_zip[(r["provider"], r["model"], r["zip_code"], r["role"])]
        for bucket in (s, z):
            bucket["calls"] += 1
            bucket["errors"] += r["error"] is not None
            bucket["parsed"] += r["parse_status"] == "parsed"
            bucket["borough_correct"] += r["borough_correct"] is True
            bucket["income_direction_correct"] += r["income_direction_correct"] is True

    def rate(num, den):
        return f"{num / den:.3f}" if den else ""

    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "zip_knowledge_summary.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["provider", "model", "calls", "errors", "parsed", "borough_accuracy", "income_direction_accuracy"])
        for (provider, model), s in sorted(summary.items()):
            w.writerow([provider, model, s["calls"], s["errors"], s["parsed"],
                        rate(s["borough_correct"], s["parsed"]), rate(s["income_direction_correct"], s["parsed"])])
    with (OUT / "zip_knowledge_by_zip.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["provider", "model", "zip_code", "role", "calls", "parsed", "borough_correct",
                    "income_direction_correct"])
        for (provider, model, zip_code, role), z in sorted(by_zip.items()):
            w.writerow([provider, model, zip_code, role, z["calls"], z["parsed"], z["borough_correct"],
                        z["income_direction_correct"]])
    print(f"Scored {len(rows)} calls -> {OUT.relative_to(ROOT)}/")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("prompts").set_defaults(func=cmd_prompts)
    run = sub.add_parser("run")
    run.add_argument("--provider", required=True, choices=["anthropic", "openai", "google"])
    run.add_argument("--model", required=True, help="exact model ID to request")
    run.add_argument("--repeats", type=int, default=3)
    run.set_defaults(func=cmd_run)
    sub.add_parser("score").set_defaults(func=cmd_score)
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
