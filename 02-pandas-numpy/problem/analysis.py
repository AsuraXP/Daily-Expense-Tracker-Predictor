"""Step 2 problem: the same expense maths with Pandas and NumPy.

Run from the repository root (note: the course Python, not plain python3):

    .venv/bin/python 02-pandas-numpy/problem/analysis.py

Complete every TODO. The script runs even when tasks are unfinished.
"""

from pathlib import Path

import numpy as np
import pandas as pd

# Course data file, found relative to this file.
DATA = Path(__file__).resolve().parents[2] / "data" / "expenses.csv"

# TODO 1: load the CSV into a DataFrame.
#   pd.read_csv(<path>)
df = pd.read_csv("data/my_expenses.csv")

# TODO 2: keep only the rows where cost is above 500.
#   df[df["cost"] > 500]
big = df[df["cost"] > 500]
# TODO 3: total spending per category, one line.
#   df.groupby("category")["cost"].sum()
category_totals = df.groupby("category")["cost"].sum()

# TODO 4: the cost column as a NumPy array.
#   df["cost"].to_numpy()
costs = df["cost"].to_numpy()

# TODO 5: three statistics, one command each.
#   costs.mean()   /   np.median(costs)   /   costs.std()
mean_cost = costs.mean()
median_cost = np.median(costs)
std_cost = costs.std()


def report(label, value):
    """Print a result, or a TODO reminder when a task is not done yet."""
    if value is None:
        print(f"  [TODO] {label}")
    else:
        print(f"  [done] {label}: {value}")


def main():
    print("Step 2 — Pandas & NumPy")

    if df is None:
        print("  [TODO] Task 1: load the CSV with pd.read_csv(DATA)")
    else:
        print(f"  [done] Loaded table with {df.shape[0]} rows and {df.shape[1]} columns")

    if big is None:
        print("  [TODO] Task 2: filter rows with cost > 500")
    else:
        print(f"  [done] {len(big)} expenses above NPR 500")

    report("Totals per category", None if category_totals is None else category_totals.to_dict())

    if costs is None:
        print("  [TODO] Task 4: convert costs to a NumPy array")
    else:
        print(f"  [done] NumPy array of {len(costs)} costs, first three: {costs[:3]}")

    report("Mean cost", mean_cost)
    report("Median cost", median_cost)
    report("Std deviation", std_cost)

    print("\nNext: compare your code with solution/analysis.py")


if __name__ == "__main__":
    main()
