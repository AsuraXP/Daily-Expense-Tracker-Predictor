"""Step 1 solution: expense tracker in pure Python.

Run from the repository root:

    python3 01-pure-python/solution/expenses.py
"""

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

# Task 1: a list of dictionaries. Each dict is one expense.
expenses = [
    {"date": "2026-11-17", "item": "Momo plate", "cost": 250, "category": "Food"},
    {"date": "2026-11-17", "item": "Pathao ride", "cost": 180, "category": "Transport"},
    {"date": "2026-11-17", "item": "Mobile top-up", "cost": 100, "category": "Bills"},
    {"date": "2026-11-18", "item": "Chowmein", "cost": 220, "category": "Food"},
    {"date": "2026-11-18", "item": "Coffee", "cost": 150, "category": "Food"},
    {"date": "2026-11-18", "item": "Bus ticket", "cost": 70, "category": "Transport"},
    {"date": "2026-11-19", "item": "Movie ticket", "cost": 450, "category": "Entertainment"},
    {"date": "2026-11-19", "item": "Dal bhat", "cost": 300, "category": "Food"},
    {"date": "2026-11-20", "item": "Notebook set", "cost": 320, "category": "Shopping"},
    {"date": "2026-11-21", "item": "Pizza", "cost": 750, "category": "Food"},
    {"date": "2026-11-21", "item": "Netflix subscription", "cost": 500, "category": "Bills"},
    {"date": "2026-11-22", "item": "Taxi to mall", "cost": 400, "category": "Transport"},
    {"date": "2026-11-23", "item": "Pathao ride", "cost": 150, "category": "Transport"},
    {"date": "2026-11-24", "item": "Electricity bill", "cost": 1250, "category": "Bills"},
    {"date": "2026-11-25", "item": "Concert ticket", "cost": 1500, "category": "Entertainment"},
    {"date": "2026-11-26", "item": "Bus pass", "cost": 500, "category": "Transport"},
]


# Task 2: accumulate — walk the list and add each cost.
def total_spending(expenses):
    total = 0
    for e in expenses:
        total += e["cost"]
    return total


# Task 3: compare — keep the best item seen so far.
def most_expensive(expenses):
    best = expenses[0]
    for e in expenses:
        if e["cost"] > best["cost"]:
            best = e
    return best


# Task 4: bucket — one key per category, one running total per key.
def group_by_category(expenses):
    totals = {}
    for e in expenses:
        cat = e["category"]
        if cat in totals:
            totals[cat] += e["cost"]
        else:
            totals[cat] = e["cost"]
    return totals


# Task 5a: save. DictWriter maps each dict key to a column.
def save_to_csv(expenses, path):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "item", "cost", "category"])
        writer.writeheader()
        writer.writerows(expenses)


# Task 5b: load. Values arrive as text, so convert cost back to int.
def load_from_csv(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["cost"] = int(row["cost"])
    return rows


def main():
    print(f"Step 1 solution — {len(expenses)} expenses")
    print(f"  Total spending: NPR {total_spending(expenses)}")

    best = most_expensive(expenses)
    print(f"  Most expensive: {best['item']} at NPR {best['cost']}")

    print("  Totals per category:")
    for cat, amount in group_by_category(expenses).items():
        print(f"    {cat}: NPR {amount}")

    out_path = DATA_DIR / "my_expenses.csv"
    save_to_csv(expenses, out_path)
    loaded = load_from_csv(out_path)
    assert loaded == expenses, "round trip failed"
    print(f"  Saved and re-loaded {len(loaded)} rows from {out_path.name} — round trip OK")


if __name__ == "__main__":
    main()
