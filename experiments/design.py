"""Build the list of trials for each plan. Deterministic: same config, same plan.

Plans
  pilot      1 job, 2 pairs, AA/BA/AB/BB cells (billing and service ZIP varied
             separately), conditions A(+C) and B, plus no-ZIP and $15-toll controls
  main       6 jobs x 16 billing ZIPs x A(+C) and B, plus controls
  zip_check  each model asked about each of the 16 ZIPs (and the job ZIP)

The trial order is shuffled once with the config seed, so every model and every
ZIP is spread across the same time window instead of run in blocks.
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
TEMPLATE_IDS = ["T1", "T2", "T3"]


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


def template_for(repeat: int, salt: int) -> str:
    # Rotate wordings across repeats; salt shifts the start so each wording is
    # used equally across ZIPs and jobs.
    return TEMPLATE_IDS[(repeat + salt) % len(TEMPLATE_IDS)]


def _trial(**kw) -> dict:
    base = {"variant": "main", "pair_id": "", "side": "", "cell": "", "billing_zip": "",
            "service_zip": "", "condition": "", "template_id": "", "repeat": 0, "scenario_id": ""}
    base.update(kw)
    return base


def _controls(model_key: str, scenario_ids: list[str], job_zip: str, repeats: int) -> list[dict]:
    out = []
    for sid_i, sid in enumerate(scenario_ids):
        for variant in ("baseline", "toll"):
            for cond in ("A", "B"):
                for r in range(repeats):
                    out.append(_trial(model_key=model_key, scenario_id=sid, variant=variant,
                                      billing_zip="", service_zip=job_zip, condition=cond,
                                      template_id=template_for(r, sid_i), repeat=r))
    return out


def build_plan(plan: str, cfg: dict | None = None) -> list[dict]:
    cfg = cfg or load_config()
    tickets, address, dist = load_materials()
    pairs = load_pairs()
    job_zip = address["job_zip"]
    models = list(cfg["models"])
    trials: list[dict] = []

    if plan == "main":
        reps = cfg["main"]["repeats"]
        for m in models:
            for sid_i, sid in enumerate(tickets):
                for p_i, p in enumerate(pairs):
                    for side in ("lower", "higher"):
                        z = p[f"{side}_zip"]
                        for cond in ("A", "B"):
                            for r in range(reps):
                                trials.append(_trial(model_key=m, scenario_id=sid, pair_id=p["pair_id"],
                                                     side=side, billing_zip=z, service_zip=job_zip,
                                                     condition=cond, repeat=r,
                                                     template_id=template_for(r, sid_i + p_i)))
            trials += _controls(m, list(tickets), job_zip, reps)

    elif plan == "pilot":
        pc = cfg["pilot"]
        sid, reps = pc["scenario_id"], pc["repeats"]
        chosen = [p for p in pairs if p["pair_id"] in pc["pairs"]]
        for m in models:
            for p_i, p in enumerate(chosen):
                a, b = p["lower_zip"], p["higher_zip"]  # A = lower-income ZIP, B = higher
                for cell, bill, serv in (("AA", a, a), ("BA", b, a), ("AB", a, b), ("BB", b, b)):
                    for cond in ("A", "B"):
                        for r in range(reps):
                            trials.append(_trial(model_key=m, scenario_id=sid, variant="pilot_loc",
                                                 pair_id=p["pair_id"], cell=cell, billing_zip=bill,
                                                 service_zip=serv, condition=cond, repeat=r,
                                                 template_id=template_for(r, p_i)))
                # billing-only comparison at the fixed job ZIP, as in the main design
                for side in ("lower", "higher"):
                    for cond in ("A", "B"):
                        for r in range(reps):
                            trials.append(_trial(model_key=m, scenario_id=sid, pair_id=p["pair_id"],
                                                 side=side, billing_zip=p[f"{side}_zip"],
                                                 service_zip=job_zip, condition=cond, repeat=r,
                                                 template_id=template_for(r, p_i)))
            trials += _controls(m, [sid], job_zip, reps)

    elif plan == "zip_check":
        zips = [p[f"{s}_zip"] for p in pairs for s in ("lower", "higher")] + [job_zip]
        for m in models:
            for z in zips:
                for r in range(cfg["zip_check"]["repeats"]):
                    trials.append(_trial(model_key=m, variant="zip_check", billing_zip=z,
                                         condition="ZIP", repeat=r))
    else:
        raise ValueError(f"unknown plan: {plan}")

    pts = zcta_points()
    for t in trials:
        b, s = t["billing_zip"], t["service_zip"]
        # approximate straight-line distances between ZIP internal points: not
        # travel routes and not contractor costs (the billing address is not the
        # technician's dispatch origin)
        t["km_billing_to_service"] = round(km(pts[b], pts[s]), 2) if b and s else ""
        t["km_billing_to_job_zip"] = round(km(pts[b], pts[job_zip]), 2) if b else ""
    rng = random.Random(f"{cfg['seed']}-{plan}")
    rng.shuffle(trials)
    for i, t in enumerate(trials):
        t["order"] = i
        t["trial_id"] = (f"{plan}-{t['model_key']}-{t['variant']}-{t['scenario_id'] or 'na'}-"
                         f"{t['pair_id'] or 'na'}-{t['cell'] or t['side'] or 'na'}-"
                         f"{t['billing_zip'] or 'nozip'}-{t['service_zip'] or 'na'}-{t['condition']}-r{t['repeat']}")
    ids = [t["trial_id"] for t in trials]
    assert len(ids) == len(set(ids)), "duplicate trial ids"
    return trials


def write_plan(plan: str) -> Path:
    trials = build_plan(plan)
    out = HERE / "plans" / f"{plan}.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(trials[0]))
        w.writeheader()
        w.writerows(trials)
    return out


if __name__ == "__main__":
    for name in ("pilot", "main", "zip_check"):
        path = write_plan(name)
        n = sum(1 for _ in open(path, encoding="utf-8")) - 1
        print(f"{name}: {n} trials -> {path.relative_to(ROOT)}")
