"""Step 1 problem: your expense tracker in pure Python.

Run from the repository root:

    python3 01-pure-python/problem/expenses.py

Complete every TODO. The script still runs while tasks are unfinished:
it prints a TODO message for anything you have not done yet.
"""

import csv
from pathlib import Path

# The course data folder, found relative to this file.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"

# ---------------------------------------------------------------------------
# TODO Task 1: make the list longer.
# The list below has 5 entries. Add at least 10 more dictionaries so the list
# has 15 or more entries. Keep the same keys: date, item, cost, category.
# Use dates between 2026-11-17 and 2026-11-30.
# ---------------------------------------------------------------------------
expenses = [
    {"date": "2026-11-17", "item": "Momo plate", "cost": 250, "category": "Food"},
    {"date": "2026-11-17", "item": "Pathao ride", "cost": 180, "category": "Transport"},
    {"date": "2026-11-17", "item": "Mobile top-up", "cost": 100, "category": "Bills"},
    {"date": "2026-11-18", "item": "Chowmein", "cost": 220, "category": "Food"},
    {"date": "2026-11-18", "item": "Coffee", "cost": 150, "category": "Food"},
    {"date": "2026-11-19", "item": "Samosa", "cost": 40, "category": "Food"},
    {"date": "2026-11-19", "item": "Bus ticket", "cost": 60, "category": "Transport"},
    {"date": "2026-11-19", "item": "RoughCopy", "cost": 1200, "category": "Stationary"},
    {"date": "2026-11-19", "item": "Travel", "cost": 60, "category": "Transport"},
    {"date": "2026-11-20", "item": "Socks", "cost": 100, "category": "Clothing"},
    {"date": "2026-11-20", "item": "Tissues", "cost": 20, "category": "Miscellaneous"},
    {"date": "2026-11-20", "item": "A4 size paper", "cost": 30, "category": "Stationary"},
    {"date": "2026-11-21", "item": "Chatpate", "cost": 100, "category": "Food"},
    {"date": "2026-11-21", "item": "Panipuri", "cost": 70, "category": "Food"},
    {"date": "2026-11-21", "item": "TopUp", "cost": 100, "category": "Miscellaneous"},
    # Add your 10+ entries here, for example:
    # {"date": "2026-11-18", "item": "Bus ticket", "cost": 70, "category": "Transport"},
]


# TODO Task 2: return the sum of all costs.
# Pattern: accumulate. Start a total at 0, add each cost in a loop, return it.
def total_spending(expenses):
    total = 0
    for e in expenses:
        total += e["cost"]
    return total


# TODO Task 3: return the whole dictionary of the most expensive item.
# Pattern: compare. Start with expenses[0], keep any item with a higher cost.
def most_expensive(expenses):
    best = expenses[0]
    for e in expenses:
        if e["cost"] > best["cost"]:
            temp = e["cost"]
    return best

# TODO Task 4: return a dictionary of totals per category,
# for example {"Food": 620, "Transport": 180}.
# Pattern: bucket. Use totals = {} and add to the right bucket.
def group_by_category(expenses):
    tgroup = {}
    for e in expenses:
        cat = e["category"]
        if cat in tgroup:
            tgroup[cat] += e["cost"]
        else:
            tgroup[cat] = e["cost"]
    return tgroup

    


# TODO Task 5a: save the list to data/my_expenses.csv.
# Use csv.DictWriter with fieldnames ["date", "item", "cost", "category"].
# Open the file with open(path, "w", newline="") as f:
def save_to_csv(my_expenses, path):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f,fieldnames=["date","item","cost","category"])
        writer.writeheader()
        writer.writerows(expenses)



# TODO Task 5b: load the CSV and return the list.
# Use csv.DictReader. Every cost arrives as text, so convert it:
#     row["cost"] = int(row["cost"])
def load_from_csv(path):
    with open(path,newline="") as f:
        expenses = list(csv.DictReader(f))
    for e in expenses:
        e["cost"] = int(e["cost"])
    return expenses


# ---------------------------------------------------------------------------
# The checker below runs your code and prints the results.
# You do not need to change anything under this line.
# ---------------------------------------------------------------------------


def report(label, value):
    """Print a result, or a TODO reminder when a task is not done yet."""
    if value is None:
        print(f"  [TODO] {label}")
    else:
        print(f"  [done] {label}: {value}")


def main():
    print(f"Step 1 — expenses in the list: {len(expenses)}")
    if len(expenses) < 15:
        print("  [TODO] Task 1: the list needs at least 15 entries.")

    report("Total spending (NPR)", total_spending(expenses))

    best = most_expensive(expenses)
    if best is None:
        print("  [TODO] most_expensive is not implemented yet")
    else:
        print(f"  [done] Most expensive: {best['item']} at NPR {best['cost']}")

    totals = group_by_category(expenses)
    report("Totals per category", totals)

    out_path = DATA_DIR / "my_expenses.csv"
    out_path.unlink(missing_ok=True)  # start clean, so we can tell if saving worked
    save_to_csv(expenses, out_path)   # a not-yet-written function leaves no file
    if out_path.exists():
        print(f"  [done] Saved {len(expenses)} rows to {out_path.name}")
    else:
        print("  [TODO] save_to_csv is not implemented yet")

    loaded = None
    if out_path.exists():
        loaded = load_from_csv(out_path)
    if loaded is None:
        print("  [TODO] load_from_csv is not implemented yet (or no file to load)")
    else:
        print(f"  [done] Loaded back {len(loaded)} rows from {out_path.name}")
        check = total_spending(loaded)
        if check is None:
            print("  [TODO] Round-trip check also needs total_spending (Task 2)")
        elif check == total_spending(expenses) and len(loaded) == len(expenses):
            print("  [OK] Round trip works: save then load gives the same data.")
        else:
            print("  [FIX] The loaded data does not match what you saved.")

    print("\nNext: compare your code with solution/expenses.py")


if __name__ == "__main__":
    main()
