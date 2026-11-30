"""Step 3 problem: spending charts with Matplotlib.

Run from the repository root:

    .venv/bin/python 03-matplotlib/problem/charts.py

Complete both TODO tasks. The PNG files appear in 03-matplotlib/output/.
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


# TODO Task 1: bar chart of total spending per category.
def bar_chart_by_category():
    category_totals = df.groupby("category")["cost"].sum()

    plt.figure(figsize=(8, 5))
    # --- your code here ---
    # plt.bar(category_totals.index, category_totals.values)
    # plt.title(...); plt.xlabel(...); plt.ylabel(...)
    # plt.tight_layout()
    # plt.savefig(OUTPUT_DIR / "category_spending.png")
    # plt.close()
    print("  [TODO] Task 1: bar chart not drawn yet")


# TODO Task 2: line chart of cumulative spending over the two weeks.
def line_chart_cumulative():
    daily = df.groupby("date")["cost"].sum()

    plt.figure(figsize=(10, 5))
    # --- your code here ---
    # cumulative = daily.cumsum()
    # plt.plot(cumulative.index, cumulative.values, marker="o")
    # plt.title(...); plt.xlabel(...); plt.ylabel(...)
    # plt.xticks(rotation=45)
    # plt.tight_layout()
    # plt.savefig(OUTPUT_DIR / "daily_cumulative.png")
    # plt.close()
    print("  [TODO] Task 2: line chart not drawn yet")


def main():
    print("Step 3 — Matplotlib charts")
    bar_chart_by_category()
    line_chart_cumulative()
    print(f"\n  Charts belong in: {OUTPUT_DIR}")
    print("  Next: compare your code with solution/charts.py")


if __name__ == "__main__":
    main()
