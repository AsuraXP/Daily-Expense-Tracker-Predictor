# Step 2 — Solution

`analysis.py` answers all five tasks with one-liners — no loops anywhere.

What to check against your own code:

- `pd.read_csv(DATA)` loads the table (34 rows, 4 columns).
- `df[df["cost"] > 500]` filters with a boolean mask.
- `df.groupby("category")["cost"].sum()` splits → picks the column → sums.
- `df["cost"].to_numpy()` converts a pandas Series to a NumPy array.
- `costs.mean()`, `np.median(costs)`, `costs.std()` — one command each.

Run it to see the expected output:

```bash
.venv/bin/python 02-pandas-numpy/solution/analysis.py
```

**Then write these five lines again from memory.** The skill you are practising is turning a sentence ("total spending per category") into one command.
