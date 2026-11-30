# Step 1 — Problem

**Run your code:**

```bash
python3 01-pure-python/problem/expenses.py
```

Complete the five `TODO` tasks in `expenses.py`:

1. **Build the data.** The file starts with 5 expense dictionaries. Add at least 10 more so the list has **15 or more** entries. Copy the pattern. Use real items and prices from your own life if you like.
2. **`total_spending(expenses)`** — return the sum of all costs. Pattern: *accumulate*.
3. **`most_expensive(expenses)`** — return the dictionary of the highest-cost item. Pattern: *compare*.
4. **`group_by_category(expenses)`** — return a dictionary like `{"Food": 1450, "Transport": 800}`. Pattern: *bucket*.
5. **`save_to_csv` and `load_from_csv`** — write the list to `data/my_expenses.csv`, then read it back and return it. Use the `csv` module. Remember to convert `cost` back to `int` after loading.

You are finished when the script prints real numbers for all five checks. Then — and only then — look at `../solution/expenses.py`.

**Check your understanding (answer before you peek):**

- Why does `load_from_csv` need `int(row["cost"])`?
- What would happen if you forgot `newline=""` in `open()`?
- Which of the three loop patterns does `group_by_category` use, and why is a dictionary the right tool?
