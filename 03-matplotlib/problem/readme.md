# Step 3 — Problem

**Run your code:**

```bash
.venv/bin/python 03-matplotlib/problem/charts.py
```

Complete the two `TODO` chart tasks in `charts.py`. Both charts read `data/expenses.csv`.

**Task 1 — bar chart.** Draw total spending per category:

- `plt.bar(x, height)` with `category_totals.index` and `category_totals.values`
- add `plt.title(...)`, `plt.xlabel(...)`, `plt.ylabel(...)`
- `plt.tight_layout()` then `plt.savefig(OUTPUT_DIR / "category_spending.png")`
- `plt.close()` so the next chart starts clean

**Task 2 — line chart.** Draw cumulative daily spending:

- `daily = df.groupby("date")["cost"].sum()`, then `cumulative = daily.cumsum()`
- `plt.plot(cumulative.index, cumulative.values, marker="o")`
- title, axis labels, `plt.xticks(rotation=45)`
- save to `daily_cumulative.png`

**Check your understanding:**

- Why does the script call `plt.close()` between charts? (Hint: what would happen if you drew two charts on one axes?)
- Look at your line chart. Where does the steepest climb fall, and which expenses in the CSV that day explain it?
- Which chart would you show a friend to say "Food is my biggest expense"? Why that one?
