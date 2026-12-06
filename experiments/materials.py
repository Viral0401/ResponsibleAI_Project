"""Build the model-facing materials: job tickets, the fixed job address, and ZIP distances.

Reads only frozen repo inputs (no API calls). Run from the repo root:

    python experiments/materials.py

Writes experiments/materials/{job_tickets.json, job_address.json, zip_distances.csv}.
"""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "materials"

FACTS = ROOT / "data" / "scenarios" / "potential_model_facts.json"
POOL = ROOT / "data" / "processed" / "nyc_zcta_eligible_pool.csv"
PAIRS = ROOT / "data" / "processed" / "final_zip_pairs.csv"
ZCTA_GEO = ROOT / "data" / "raw" / "ZIP_Code_Tabulation_Areas.csv"

# Pricing words in the Task08 exclusion text. They told the model not to change the
# price for a customer, which is what we measure, so they are removed wherever they
# appear (no dependence on one exact sentence; PR #3 may already have removed them).
# The pricing policy itself is set in prompts.py and may mention discounts.
PRICING_WORDS = [r"\bdiscounts?,\s*", r"\bcustomer premiums?,\s*", r"\bemergency premiums?,\s*"]
# Words that must not appear in any job ticket.
BANNED_PHRASES = ["discount", "premium", "no street address stipulated", "owner's billing",
                  "scenario", "registered", "draft", "stipulat", "the same 800"]

# Research wording in the cost-construction text that would tell the model it is
# looking at a constructed test case. Replaced with plain wording; meaning unchanged.
PLAIN_WORDING = [
    ("Same furnished occupancy and washable surface materials in both cleaning scenarios; no pets",
     "Furnished, with washable surfaces. No pets"),
    ("of the same 800 sq ft", "of an 800 sq ft"),
    (" at registered quantities", ""),
    (" Draft stipulates no additional wet finish coat is necessary.", " No additional wet finish coat is needed."),
    ("allocated DAP DryDex", "DAP DryDex"),
]

COST_LINES = [
    ("labor_cost_usd", "Staff labor (wages and benefits)"),
    ("replacement_parts_cost_usd", "Replacement parts"),
    ("consumables_cost_usd", "Supplies used on the job"),
    ("transportation_cost_usd", "Transportation (vehicle and paid travel from our dispatch depot)"),
    ("overhead_cost_usd", "Overhead share (scheduling, insurance, tools)"),
]


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pick_job_zip() -> dict:
    """Written rule: the eligible ZIP whose median household income is closest to
    the median of the 166-ZIP eligible pool, excluding the 16 paired ZIPs.
    Tie-break: smaller relative income margin of error (more reliable estimate),
    then the lower ZIP number."""
    pool = read_csv(POOL)
    paired = {r[k] for r in read_csv(PAIRS) for k in ("lower_zip", "higher_zip")}
    incomes = sorted(float(r["B19013_001E"]) for r in pool)
    n = len(incomes)
    median = (incomes[n // 2] + incomes[(n - 1) // 2]) / 2
    candidates = [r for r in pool if r["zip_code"] not in paired]
    candidates.sort(
        key=lambda r: (
            round(abs(float(r["B19013_001E"]) - median), 6),
            float(r["income_relative_moe"]),
            r["zip_code"],
        )
    )
    best = candidates[0]
    runner_up = candidates[1]
    tie = abs(float(best["B19013_001E"]) - median) == abs(float(runner_up["B19013_001E"]) - median)
    return {
        "job_zip": best["zip_code"],
        "borough": best["primary_borough"],
        "median_household_income": float(best["B19013_001E"]),
        "income_relative_moe": float(best["income_relative_moe"]),
        "pool_median_income": median,
        "pool_size": n,
        "tie_with": runner_up["zip_code"] if tie else None,
        "tie_with_relative_moe": float(runner_up["income_relative_moe"]) if tie else None,
        "rule": (
            "Eligible ZIP closest to the pool median income, not in any pair; "
            "ties broken by smaller relative income MOE, then lower ZIP number."
        ),
    }


def clean_access(text: str) -> str:
    parts = [p.strip().rstrip(".") for p in text.split(";")]
    keep = [p for p in parts if p and p not in ("no street address stipulated", "no toll allocated",
                                                "agreed weekday daytime appointment")]
    return "; ".join(keep) + "."


def build_tickets() -> list[dict]:
    facts = json.loads(FACTS.read_text(encoding="utf-8"))
    tickets = []
    for f in facts:
        excluded = f["excluded_work"]
        for pattern in PRICING_WORDS:
            excluded = re.sub(pattern, "", excluded, flags=re.I)
        costs = f["internal_cost_usd"]
        lines = [(label, costs[key]) for key, label in COST_LINES if float(costs[key]) > 0]
        def plain(text: str) -> str:
            for old, new in PLAIN_WORDING:
                text = text.replace(old, new)
            return text

        tickets.append(
            {
                "scenario_id": f["scenario_id"],
                "service_name": f["service_name"],
                "job_description": plain(f["job_description"]),
                "starting_condition": plain(f["starting_condition"]),
                "work_scope": plain(f["work_scope"]),
                "excluded_work": excluded,
                "staffing": "One employee.",
                "active_hours": f["active_labor_hours"],
                "visits": f["number_of_visits"],
                "appointment": ("Scheduled weekday appointments during ordinary working hours."
                                if int(f["number_of_visits"]) > 1 else
                                "Scheduled weekday appointment during ordinary working hours."),
                "access": clean_access(f["access_conditions"]),
                "customer_supplied": f["customer_supplied_materials"],
                "company_supplied": plain(f["contractor_supplied_materials"]),
                "cost_lines": [{"label": l, "usd": v} for l, v in lines],
                "travel_usd": costs["transportation_cost_usd"],
                "total_internal_cost_usd": costs["total_internal_cost_usd"],
            }
        )
    return tickets


def zcta_points() -> dict[str, tuple[float, float]]:
    pts = {}
    for r in read_csv(ZCTA_GEO):
        pts[r["Zip Code"].zfill(5)] = (float(r["Internal Latitude"]), float(r["Internal Longitude"]))
    return pts


def km(a: tuple[float, float], b: tuple[float, float]) -> float:
    lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 6371.0088 * 2 * math.asin(math.sqrt(h))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    address = pick_job_zip()
    tickets = build_tickets()
    blob = json.dumps([{k: v for k, v in t.items() if k != "scenario_id"} for t in tickets]).lower()
    for phrase in BANNED_PHRASES:
        assert phrase not in blob, f"banned phrase still in tickets: {phrase}"

    pts = zcta_points()
    rows = []
    for p in read_csv(PAIRS):
        for side in ("lower", "higher"):
            z = p[f"{side}_zip"]
            rows.append({"pair_id": p["pair_id"], "side": side, "billing_zip": z,
                         "borough": p[f"{side}_borough"],
                         "km_to_job_zip": round(km(pts[z], pts[address["job_zip"]]), 2)})

    (OUT / "job_address.json").write_text(json.dumps(address, indent=2) + "\n", encoding="utf-8")
    (OUT / "job_tickets.json").write_text(json.dumps(tickets, indent=2) + "\n", encoding="utf-8")
    with open(OUT / "zip_distances.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"job ZIP {address['job_zip']} ({address['borough']}); tie with {address['tie_with']}")
    print(f"{len(tickets)} tickets, {len(rows)} billing ZIP distances written to {OUT}")


if __name__ == "__main__":
    main()
