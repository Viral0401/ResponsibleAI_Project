"""Step 1: apply the adopted demographic eligibility rule (frozen Dec 4, 2026).

Rule, applied to the 210 geographically eligible ZCTAs:
  1. Exact numeric median household income (missing and $250,000+ top-coded excluded)
  2. Population >= 5,000
  3. Relative income MOE (income_moe / median_household_income) <= 0.20

Outputs:
  data/processed/eligible_pool.csv        ZCTAs that pass, with borough + descriptors
  data/processed/eligibility_status.csv   all 210 ZCTAs with pass/fail and reason

Run from the repository root:  python scripts/04_freeze_eligibility.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "data/processed/nyc_zcta_demographics.csv"
BORO = ROOT / "results/eda/zcta_borough_assignment.csv"
OUT_POOL = ROOT / "data/processed/eligible_pool.csv"
OUT_STATUS = ROOT / "data/processed/eligibility_status.csv"

MIN_POPULATION = 5_000
MAX_RELATIVE_INCOME_MOE = 0.20

KEEP = [
    "zip_code", "primary_borough", "median_household_income", "income_moe",
    "relative_income_moe", "population", "poverty_rate", "white_non_hispanic_pct",
    "black_non_hispanic_pct", "asian_non_hispanic_pct", "hispanic_pct",
]


def main() -> None:
    d = pd.read_csv(DEMO, dtype={"zip_code": str})
    b = pd.read_csv(BORO, dtype={"zip_code": str})[["zip_code", "primary_borough"]]
    assert len(d) == 210 and d.zip_code.is_unique
    d = d.merge(b, on="zip_code", how="left", validate="one_to_one").copy()

    d["relative_income_moe"] = d.income_moe / d.median_household_income

    def reason(r) -> str:
        if r.income_top_coded is True or str(r.income_top_coded) == "True":
            return "income top-coded ($250,000+)"
        if pd.isna(r.median_household_income):
            return "income unavailable"
        if pd.isna(r.population) or r.population < MIN_POPULATION:
            return f"population < {MIN_POPULATION:,}"
        if pd.isna(r.relative_income_moe) or r.relative_income_moe > MAX_RELATIVE_INCOME_MOE:
            return f"relative income MOE > {MAX_RELATIVE_INCOME_MOE:.0%}"
        return ""

    d["exclusion_reason"] = d.apply(reason, axis=1)
    d["eligible"] = d.exclusion_reason == ""

    d[["zip_code", "primary_borough", "eligible", "exclusion_reason",
       "median_household_income", "relative_income_moe", "population"]
      ].to_csv(OUT_STATUS, index=False)

    pool = d.loc[d.eligible, KEEP].sort_values("median_household_income")
    pool.to_csv(OUT_POOL, index=False)

    print(f"Eligible: {len(pool)} of {len(d)}")
    print(d.loc[~d.eligible, "exclusion_reason"].value_counts().to_string())
    print(pool.primary_borough.value_counts().to_string())
    assert len(pool) == 166, "pool size differs from the EDA advisory scenario; review"


if __name__ == "__main__":
    main()
