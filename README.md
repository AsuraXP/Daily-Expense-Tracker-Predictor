# Daily Expense Tracker Predictor

A 14-day beginner Python course that ends with charts and a small prediction model. You build one project: track daily expenses, then add better tools layer by layer.

| Days | Step | What you learn | Folder |
|------|------|----------------|--------|
| 1–3 | Step 1 | Lists, dictionaries, loops, functions, and the `csv` module | `01-pure-python/` |
| 4–7 | Step 2 | **Pandas** and **NumPy** — fast table maths | `02-pandas-numpy/` |
| 8–10 | Step 3 | **Matplotlib** — charts | `03-matplotlib/` |
| 11–14 | Step 4 | **scikit-learn** — your first ML model | `04-scikit-learn/` |

Each folder has three parts:

- `explainer/` — the lesson. Read this first.
- `problem/` — your exercises, with `TODO` markers and a checker script.
- `solution/` — the answers. Open only after you try.

## Setup (once)

```bash
git clone https://github.com/AsuraXP/Daily-Expense-Tracker-Predictor.git
cd Daily-Expense-Tracker-Predictor
python3 -m venv .venv
.venv/bin/pip install numpy pandas matplotlib scikit-learn
```

On Windows, use `.venv\Scripts\pip` and `.venv\Scripts\python` instead.

A `.venv` is a private toolbox for this project. You install once; afterwards you never install anything again.

## Run (every day)

Run these from the repository root:

```bash
# Step 1 — plain Python is enough:
python3 01-pure-python/problem/expenses.py

# Steps 2–4 — use the course Python:
.venv/bin/python 02-pandas-numpy/problem/analysis.py
.venv/bin/python 03-matplotlib/problem/charts.py
.venv/bin/python 04-scikit-learn/problem/classifier.py
```

## The learning loop

1. Read `explainer/readme.md`.
2. Do the `TODO` tasks in `problem/`.
3. Run the file. Fix errors until it runs.
4. Compare with `solution/`.
5. Close the solution and do it again from memory.

Do not open the solution first. Try for 10–15 minutes — that struggle is where learning happens.

## Your data

`data/expenses.csv` holds 34 expenses over 14 days (17–30 Nov 2026) in Kathmandu, NPR. Every step reads this same file, so your work carries forward day to day.

## What you finish with

1. A CSV of your spending (Step 1).
2. Category totals, plus mean, median, and standard deviation (Step 2).
3. Two charts in `03-matplotlib/output/` (Step 3).
4. A model that guesses the category of a new item name, like "Chicken Momo" → Food (Step 4).
