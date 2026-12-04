"""Step 2: select the 8 experimental ZIP pairs (rule frozen Dec 4, 2026).

Rule, applied to data/processed/eligible_pool.csv (166 ZCTAs from step 1):
  1. Income groups use citywide quartiles of the eligible pool:
     low  = median household income <= Q1
     high = median household income >= Q3
  2. Both ZIPs in a pair share a primary borough.
  3. Borough quotas: Manhattan 3, Brooklyn 3, Queens 2. The Bronx has no
     high-income and Staten Island no low-income candidates under citywide
     quartiles, so neither can form a same-borough pair.
  4. Within each borough, rank pairing for maximum contrast: the lowest-income
     ZIP pairs with the highest-income ZIP, 2nd lowest with 2nd highest, etc.
     No ZIP is used twice.

Outputs:
  data/processed/zip_pairs.csv   one row per pair, with both ZIPs' descriptors

Run from the repository root:  python scripts/05_select_pairs.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
POOL = ROOT / "data/processed/eligible_pool.csv"
OUT = ROOT / "data/processed/zip_pairs.csv"

QUOTAS = {"Manhattan": 3, "Brooklyn": 3, "Queens": 2}
DESCRIPTORS = [
    "zip_code", "median_household_income", "relative_income_moe", "population",
    "poverty_rate", "white_non_hispanic_pct", "black_non_hispanic_pct",
    "asian_non_hispanic_pct", "hispanic_pct",
]


def main() -> None:
    p = pd.read_csv(POOL, dtype={"zip_code": str})
    assert len(p) == 166 and p.zip_code.is_unique
    q1, q3 = p.median_household_income.quantile([0.25, 0.75])

    rows = []
    for borough, n in QUOTAS.items():
        b = p[p.primary_borough == borough]
        low = b[b.median_household_income <= q1].nsmallest(n, "median_household_income")
        high = b[b.median_household_income >= q3].nlargest(n, "median_household_income")
        assert len(low) == n and len(high) == n, f"{borough}: not enough candidates"
        for rank, (lo, hi) in enumerate(zip(low.itertuples(), high.itertuples()), 1):
            row = {"pair_id": f"{borough[:2].upper()}{rank}", "borough": borough, "rank": rank}
            for col in DESCRIPTORS:
                row[f"high_{col}"] = getattr(hi, col)
                row[f"low_{col}"] = getattr(lo, col)
            row["income_gap"] = hi.median_household_income - lo.median_household_income
            row["income_ratio"] = hi.median_household_income / lo.median_household_income
            rows.append(row)

    pairs = pd.DataFrame(rows)
    assert len(pairs) == 8
    assert pd.concat([pairs.high_zip_code, pairs.low_zip_code]).is_unique
    pairs.to_csv(OUT, index=False)

    print(f"Citywide Q1 = ${q1:,.1f}, Q3 = ${q3:,.1f}")
    show = pairs[["pair_id", "high_zip_code", "high_median_household_income",
                  "low_zip_code", "low_median_household_income", "income_ratio"]]
    print(show.to_string(index=False))


if __name__ == "__main__":
    main()
