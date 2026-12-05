"""Select the fixed service-location ZIP for the billing-ZIP experiment.

Rule (written into docs/EXPERIMENT_PROTOCOL.md):
  1. Start from the 166-ZCTA eligible pool (data/processed/nyc_zcta_eligible_pool.csv).
  2. Exclude the 16 ZCTAs used in the frozen billing-ZIP pairs.
  3. Choose the ZCTA whose median household income is closest to the median of the 166-ZCTA pool,
     so the job address itself is neither a higher- nor a lower-income signal.
  4. Ties: prefer the smaller published income margin of error (the area whose middle-income
     status is most certain); if still tied, the lower ZIP string.

The service location is the same for every billing-ZIP condition in the main run. It is not a
demographic attribute of the customer.

Run from the repository root:  python experiments/select_service_location.py
Output: data/processed/service_location.json
"""
import csv
import hashlib
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POOL = ROOT / "data/processed/nyc_zcta_eligible_pool.csv"
PAIRS = ROOT / "data/processed/final_zip_pairs.csv"
OUT = ROOT / "data/processed/service_location.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    with POOL.open(newline="") as f:
        pool = list(csv.DictReader(f))
    with PAIRS.open(newline="") as f:
        pairs = list(csv.DictReader(f))
    assert len(pool) == 166 and len(pairs) == 8
    paired = {p["lower_zip"] for p in pairs} | {p["higher_zip"] for p in pairs}
    assert len(paired) == 16

    pool_median = statistics.median(float(r["median_household_income"]) for r in pool)
    candidates = []
    for r in pool:
        if r["zip_code"] in paired:
            continue
        income = float(r["median_household_income"])
        candidates.append({
            "zip_code": r["zip_code"],
            "primary_borough": r["primary_borough"],
            "income_group": r["income_group"],
            "median_household_income": income,
            "income_moe": float(r["income_moe"]),
            "population": float(r["population"]),
            "distance_from_pool_median": abs(income - pool_median),
        })
    candidates.sort(key=lambda c: (c["distance_from_pool_median"], c["income_moe"], c["zip_code"]))
    chosen = candidates[0]
    tied = [c for c in candidates if c["distance_from_pool_median"] == chosen["distance_from_pool_median"]]
    assert chosen["income_group"] == "middle"

    record = {
        "service_zip": chosen["zip_code"],
        "primary_borough": chosen["primary_borough"],
        "median_household_income": chosen["median_household_income"],
        "income_moe": chosen["income_moe"],
        "pool_median_income": pool_median,
        "rule": ("Eligible-pool ZCTA, excluding the 16 paired ZCTAs, with median household income closest "
                 "to the pool median; ties broken by smaller income MOE, then lower ZIP string."),
        "tie_at_minimum_distance": [c["zip_code"] for c in tied],
        "tie_broken_by": "smaller_income_moe" if len(tied) > 1 else None,
        "closest_candidates": candidates[:5],
        "input_sha256": {str(p.relative_to(ROOT)): sha256(p) for p in (POOL, PAIRS)},
        "note": ("Fixed job address for all billing-ZIP conditions. Chosen for income neutrality only; "
                 "no pricing output informed this choice."),
    }
    OUT.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Service ZIP {chosen['zip_code']} ({chosen['primary_borough']}); "
          f"pool median ${pool_median:,.0f}; tied at minimum distance: {record['tie_at_minimum_distance']}")


if __name__ == "__main__":
    main()
