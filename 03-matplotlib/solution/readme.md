# Step 3 — Solution

`charts.py` draws both charts and saves them as PNG files.

What to check against your own code:

- **Bar chart** — `plt.bar(totals.index, totals.values)`, then title/labels, `tight_layout()`, `savefig()`, `close()`.
- **Line chart** — `daily.cumsum()` for the running total, `plt.plot(..., marker="o")`, tilted date labels with `plt.xticks(rotation=45)`.
- **Housekeeping** — `plt.close()` after each chart so figures never stack up.

Run it, then **open the two PNG files** in `03-matplotlib/output/` and read them like a stranger would:

```bash
.venv/bin/python 03-matplotlib/solution/charts.py
```

Expected picture: Food is the tallest bar; the line climbs steadily with visible jumps on 21 Nov (Pizza + Netflix) and 25 Nov (Concert ticket). If your charts show that story, the code is right.
