# Step 2 — Pandas & NumPy (Days 4–7)

**Goal:** redo Step 1's calculations with library one-liners, on the same data file. You will feel the difference between "loops I write" and "tools others wrote".

## Day 4 — load a table in one line

**Pandas** is a library for tables. Its main tool is the **DataFrame**: a table with named columns, like a spreadsheet inside Python.

```python
import pandas as pd          # pandas is almost always called pd

df = pd.read_csv("data/expenses.csv")
```

`pd.read_csv()` reads your CSV file and guesses each column's type. `cost` becomes numbers; `date` and `item` stay text.

Look at your data before you compute anything:

```python
df.head()        # first 5 rows
df.shape         # (rows, columns) — you have (34, 4)
df["cost"]       # one column as a Series (a column is a list with extra powers)
```

Habit to keep: **look first, compute second.** `df.head()` before any calculation saves you from silent mistakes.

## Day 5 — filter rows and group totals

**Filter** — keep rows where a condition is true:

```python
big = df[df["cost"] > 500]
```

Read it as: "make a boolean mask `df['cost'] > 500`, then give me the rows where it is True."

**Group** — the plan's `groupby()`:

```python
category_totals = df.groupby("category")["cost"].sum()
```

Read it left to right: *split* the table by category → *keep* the cost column → *sum* each group. This one line replaces the whole bucket function from Day 2.

## Day 6 — NumPy: fast numbers

**NumPy** gives you the `array`: a list of numbers that math can run on at C speed. Pandas columns are built on it.

```python
import numpy as np

costs = df["cost"].to_numpy()   # or: np.array(df["cost"])

costs.mean()      # average
np.median(costs)  # middle value
costs.std()       # spread (how much costs vary)
```

Vocabulary:

- **Mean** — the average: sum divided by count.
- **Median** — the middle value when sorted. One very expensive day moves the mean a lot but barely moves the median.
- **Standard deviation** — typical distance from the mean. Small = costs are similar; large = jagged spending.

## Day 7 — review day: one script, four jobs

Open [`problem/analysis.py`](../problem/analysis.py). It has five TODOs that mirror what you did with loops in Step 1:

1. Load the CSV.
2. Filter costs above 500.
3. Category totals with `groupby()`.
4. Convert costs to a NumPy array.
5. Mean, median, and standard deviation — one command each.

Run it:

```bash
.venv/bin/python 02-pandas-numpy/problem/analysis.py
```

`.venv/bin/python` is the course Python — it has Pandas and NumPy installed. Plain `python3` does not, and will say `ModuleNotFoundError`. That error means "library not found", not "your code is wrong".

You are done when every line prints `[done]`. Then compare with `solution/analysis.py`.
