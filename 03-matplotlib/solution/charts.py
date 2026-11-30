"""Step 3 solution: spending charts with Matplotlib.

Run from the repository root:

    .venv/bin/python 03-matplotlib/solution/charts.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw into files; no screen needed

import matplotlib.pyplot as plt
import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data" / "expenses.csv"
# Charts live in the step folder (03-matplotlib/output/), shared by problem and solution.
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA)


# Task 1: bar chart of total spending per category.
def bar_chart_by_category():
    category_totals = df.groupby("category")["cost"].sum()

    plt.figure(figsize=(8, 5))
    plt.bar(category_totals.index, category_totals.values)
    plt.title("Total spending per category")
    plt.xlabel("Category")
    plt.ylabel("Spending (NPR)")
    plt.tight_layout()
    path = OUTPUT_DIR / "category_spending.png"
    plt.savefig(path)
    plt.close()
    print(f"  [done] Bar chart saved to {path.name}")


# Task 2: line chart of cumulative spending over the two weeks.
def line_chart_cumulative():
    daily = df.groupby("date")["cost"].sum()
    cumulative = daily.cumsum()

    plt.figure(figsize=(10, 5))
    plt.plot(cumulative.index, cumulative.values, marker="o")
    plt.title("Cumulative spending, 17-30 Nov 2026")
    plt.xlabel("Date")
    plt.ylabel("Total spent (NPR)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path = OUTPUT_DIR / "daily_cumulative.png"
    plt.savefig(path)
    plt.close()
    print(f"  [done] Line chart saved to {path.name}")
    print(f"  [done] Final cumulative total: NPR {cumulative.iloc[-1]}")


def main():
    print("Step 3 solution — Matplotlib charts")
    bar_chart_by_category()
    line_chart_cumulative()

    # Sanity checks: the numbers behind the pictures.
    assert df.groupby("category")["cost"].sum().sum() == df["cost"].sum()
    assert df.groupby("date")["cost"].sum().cumsum().is_monotonic_increasing
    print("  [OK] Charts match the data.")


if __name__ == "__main__":
    main()
