"""Step 2 solution: the same expense maths with Pandas and NumPy.

Run from the repository root:

    .venv/bin/python 02-pandas-numpy/solution/analysis.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data" / "expenses.csv"

# Task 1: one line to load a table.
df = pd.read_csv(DATA)

# Task 2: keep rows where the condition is True.
big = df[df["cost"] > 500]

# Task 3: split by category, keep cost, sum each group.
category_totals = df.groupby("category")["cost"].sum()

# Task 4: pandas Series -> NumPy array.
costs = df["cost"].to_numpy()

# Task 5: three statistics, one command each.
mean_cost = costs.mean()
median_cost = np.median(costs)
std_cost = costs.std()


def main():
    print("Step 2 solution — Pandas & NumPy")
    print(f"  Table: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"  First row: {df.iloc[0].to_dict()}")

    print(f"\n  Expenses above NPR 500: {len(big)}")
    print(big[["date", "item", "cost"]].to_string(index=False))

    print("\n  Total per category:")
    for cat, amount in category_totals.items():
        print(f"    {cat}: NPR {amount}")

    print(f"\n  Costs as NumPy array, length {len(costs)}")
    print(f"  Mean:   NPR {mean_cost:.2f}")
    print(f"  Median: NPR {median_cost:.2f}")
    print(f"  Std:    NPR {std_cost:.2f}")

    # Sanity checks: these values are fixed because the data file is fixed.
    assert len(df) == 34
    assert len(big) == 7
    assert int(category_totals.sum()) == int(costs.sum())
    print("\n  [OK] All checks passed.")


if __name__ == "__main__":
    main()
