# Step 1 — Pure Python (Days 1–3)

**Goal:** build your expense list, analyse it with functions, and save it to a CSV file. No extra libraries yet.

## Day 1 — the data

Your data is a **list of dictionaries**. Each dictionary is one expense:

```python
{"date": "2026-11-17", "item": "Momo plate", "cost": 250, "category": "Food"}
```

New vocabulary:

- **Dictionary** (dict): a set of `key: value` pairs. You read a value with `expense["cost"]`.
- **Key**: the name on the left of the colon. Keys are text.
- **List**: an ordered collection. You write items in `[ ]` and get one with `expenses[0]`.

Why a list of dicts and not three parallel lists? One expense keeps its fields together. When you move it or sort it, nothing gets mixed up.

## Day 2 — three functions

A **function** is a named block of code that takes input, does one job, and gives back a result with `return`.

You will write three functions. Each uses a loop in a different way:

**1. Total spending — accumulate.** Walk the list and add each cost to a running sum:

```python
def total_spending(expenses):
    total = 0
    for e in expenses:
        total += e["cost"]      # same as: total = total + e["cost"]
    return total
```

**2. Most expensive item — compare.** Keep the best one you have seen so far:

```python
def most_expensive(expenses):
    best = expenses[0]          # start with the first expense
    for e in expenses:
        if e["cost"] > best["cost"]:
            best = e            # a new champion
    return best
```

**3. Group by category — bucket.** Use a dictionary as a set of buckets. The key is the category, the value is the running total:

```python
def group_by_category(expenses):
    totals = {}
    for e in expenses:
        cat = e["category"]
        if cat in totals:
            totals[cat] += e["cost"]
        else:
            totals[cat] = e["cost"]
    return totals
```

These three patterns — **accumulate**, **compare**, **bucket** — solve most small list problems. Learn to recognise them.

## Day 3 — save and load with the `csv` module

A CSV file is a table stored as text. The first line holds column names (the header). Python can read and write CSV files without any library install, using the built-in `csv` module:

```python
import csv
```

**Save** a list of dicts. `DictWriter` maps each dict key to a column:

```python
with open("data/my_expenses.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["date", "item", "cost", "category"])
    writer.writeheader()
    writer.writerows(expenses)
```

**Load** the file back. `DictReader` gives you one dict per row — but every value is text at first, so convert `cost` to a number:

```python
with open("data/my_expenses.csv", newline="") as f:
    expenses = list(csv.DictReader(f))
for e in expenses:
    e["cost"] = int(e["cost"])   # "250" becomes 250
```

Two details that trip up beginners:

- `newline=""` in `open()` is the standard way to open a file for the `csv` module. Copy it exactly.
- `"250" + 1` fails (text plus number), but `int("250") + 1` works. CSV files store numbers as text, so convert after loading.

## One idiom to know

At the bottom of many Python files you will see:

```python
if __name__ == "__main__":
    main()
```

It means: "run this code only when the file is executed directly, not when another file imports it." Keep your tasks inside a `main()` function and call it from here.

## Your tasks

Open [`problem/expenses.py`](../problem/expenses.py). Complete every `TODO`. Then run:

```bash
python3 01-pure-python/problem/expenses.py
```

You know you are done when the output shows real numbers instead of "TODO" messages. Only then compare with [`solution/expenses.py`](../solution/expenses.py).
