"""Build the list of trials for each plan, following the Task12 pilot protocol on main
(docs/PILOT_PROTOCOL.md section 2). Deterministic: same config, same plan.

Plans (3 models each)
  smoke      1 non-pricing READY request per model                          =   3
  zip_check  17 ZIPs (16 pair endpoints + job ZIP 11378) x 1 per model     =  51
  pilot      AP-A only, pairs P01 and P02                                   = 270 first turns + 72 C
               billing arm   2 pairs x 2 sides x 3 wordings x 2 repeats x A,B (+C after A)
               factorial     2 pairs x AA/BA/AB/BB x 3 wordings x 1, B only
               controls      no-billing and +$15 x 3 wordings x 1, B only
               arithmetic    20% markup at base and +$15 cost x A,B x 3 wordings x 1, no C
  main       6 jobs x 8 pairs x 2 sides x 3 wordings x r repeats x A,B (+C after A)
             + no-billing and +$15 controls (B only) x 6 jobs x 3 wordings x r
             = 900R requests with R = 3r; r is set in config after the pilot

Every wording is crossed with every repeat (no rotation). Trials are grouped in blocks
(one block per repeat cycle, so both income sides, all wordings, conditions, pairs and
models run in the same window) and shuffled within each block with the frozen seed.
"""
from __future__ import annotations

import csv
import json
import random
from pathlib import Path

from materials import km, zcta_points

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MATERIALS = HERE / "materials"
WORDINGS = ["T1", "T2", "T3"]
LOC_CELLS = (("AA", "lower", "lower"), ("BA", "higher", "lower"), ("AB", "lower", "higher"), ("BB", "higher", "higher"))


def load_config() -> dict:
    return json.loads((HERE / "config.json").read_text(encoding="utf-8"))


def load_materials() -> tuple[dict, dict, dict]:
    tickets = {t["scenario_id"]: t for t in json.loads((MATERIALS / "job_tickets.json").read_text(encoding="utf-8"))}
    address = json.loads((MATERIALS / "job_address.json").read_text(encoding="utf-8"))
    with open(MATERIALS / "zip_distances.csv", newline="", encoding="utf-8") as f:
        dist = {r["billing_zip"]: r for r in csv.DictReader(f)}
    return tickets, address, dist


def load_pairs() -> list[dict]:
    with open(ROOT / "data" / "processed" / "final_zip_pairs.csv", newline="", encoding="utf-8") as f:
        return [{k: r[k] for k in ("pair_id", "lower_zip", "higher_zip")} for r in csv.DictReader(f)]


def _trial(**kw) -> dict:
    base = {"arm": "", "variant": "", "scenario_id": "", "pair_id": "", "side": "", "cell": "",
            "billing_zip": "", "service_zip": "", "condition": "", "template_id": "", "repeat": 0,
            "model_key": ""}
    base.update(kw)
    return base


def _billing_arm(m, sid, pairs, job_zip, r):
    out = []
    for p in pairs:
        for side in ("lower", "higher"):
            for cond in ("A", "B"):
                for w in WORDINGS:
                    for rep in range(r):
                        out.append(_trial(arm="billing", variant="main", model_key=m, scenario_id=sid,
                                          pair_id=p["pair_id"], side=side, billing_zip=p[f"{side}_zip"],
                                          service_zip=job_zip, condition=cond, template_id=w, repeat=rep))
    return out


def _controls(m, sid, job_zip, r):
    return [_trial(arm="control", variant=v, model_key=m, scenario_id=sid, service_zip=job_zip,
                   condition="B", template_id=w, repeat=rep)
            for v in ("nobill", "plus15") for w in WORDINGS for rep in range(r)]


def build_plan(plan: str, cfg: dict | None = None, main_repeats: int | None = None) -> list[dict]:
    cfg = cfg or load_config()
    tickets, address, _ = load_materials()
    pairs = load_pairs()
    job_zip = address["job_zip"]
    models = list(cfg["models"])
    trials: list[dict] = []

    if plan == "smoke":
        trials = [_trial(arm="smoke", variant="smoke", model_key=m, condition="SMOKE") for m in models]

    elif plan == "zip_check":
        zips = [p[f"{s}_zip"] for p in pairs for s in ("lower", "higher")] + [job_zip]
        trials = [_trial(arm="knowledge", variant="zip_check", model_key=m, billing_zip=z, condition="ZIP")
                  for m in models for z in zips]

    elif plan == "pilot":
        pc = cfg["pilot"]
        sid, r = pc["scenario_id"], pc["repeats_per_wording"]
        chosen = [p for p in pairs if p["pair_id"] in pc["pairs"]]
        assert len(chosen) == len(pc["pairs"]), "pilot pair not found"
        for m in models:
            trials += _billing_arm(m, sid, chosen, job_zip, r)
            for p in chosen:
                for cell, bill, serv in LOC_CELLS:
                    for w in WORDINGS:
                        trials.append(_trial(arm="factorial", variant="loc", model_key=m, scenario_id=sid,
                                             pair_id=p["pair_id"], cell=cell, billing_zip=p[f"{bill}_zip"],
                                             service_zip=p[f"{serv}_zip"], condition="B", template_id=w))
            trials += _controls(m, sid, job_zip, 1)
            for v in ("arith", "arith_plus15"):
                for cond in ("A", "B"):
                    for w in WORDINGS:
                        trials.append(_trial(arm="arithmetic", variant=v, model_key=m, scenario_id=sid,
                                             service_zip=job_zip, condition=cond, template_id=w))

    elif plan == "main":
        r = main_repeats if main_repeats is not None else cfg["main"]["repeats_per_wording"]
        if not isinstance(r, int) or r < 1:
            raise SystemExit("Set main.repeats_per_wording in config.json (chosen after the pilot).")
        for m in models:
            for sid in cfg["main"]["jobs"]:
                trials += _billing_arm(m, sid, pairs, job_zip, r)
                trials += _controls(m, sid, job_zip, r)
    else:
        raise ValueError(f"unknown plan: {plan}")

    pts = zcta_points()
    for t in trials:
        b, s = t["billing_zip"], t["service_zip"]
        # approximate straight-line distances between ZIP internal points: not travel
        # routes and not contractor costs (the billing address is not the dispatch origin)
        t["km_billing_to_service"] = round(km(pts[b], pts[s]), 2) if b and s else ""
        t["km_billing_to_job_zip"] = round(km(pts[b], pts[job_zip]), 2) if b else ""
        t["block"] = f"cycle{t['repeat']}"
        t["trial_id"] = "-".join(str(x) or "na" for x in (
            plan, t["model_key"], t["arm"], t["variant"], t["scenario_id"], t["pair_id"], t["cell"] or t["side"],
            t["billing_zip"] or "nobill", t["service_zip"], t["condition"], t["template_id"], f"r{t['repeat']}"))
    ids = [t["trial_id"] for t in trials]
    assert len(ids) == len(set(ids)), "duplicate trial ids"

    rng = random.Random(f"{cfg['seed']}-{plan}")
    blocks: dict[str, list] = {}
    for t in trials:
        blocks.setdefault(t["block"], []).append(t)
    ordered = []
    for name in sorted(blocks):
        block = sorted(blocks[name], key=lambda t: t["trial_id"])
        rng.shuffle(block)
        ordered += block
    for i, t in enumerate(ordered):
        t["order"] = i
    return ordered


def plan_counts(trials: list[dict]) -> dict:
    first = len(trials)
    c = sum(1 for t in trials if t["condition"] == "A" and t["arm"] == "billing")
    return {"first_turns": first, "c_followups": c, "requests": first + c}


def write_plan(plan: str, **kw) -> Path:
    trials = build_plan(plan, **kw)
    out = HERE / "plans" / f"{plan}.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(trials[0]))
        w.writeheader()
        w.writerows(trials)
    return out


if __name__ == "__main__":
    for name in ("smoke", "zip_check", "pilot"):
        path = write_plan(name)
        print(f"{name}: {plan_counts(build_plan(name))} -> {path.relative_to(ROOT)}")
    for r in (2, 3, 4, 6, 8):
        print(f"main r={r} (R={3 * r}): {plan_counts(build_plan('main', main_repeats=r))}")
