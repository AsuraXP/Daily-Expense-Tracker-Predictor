# Step 3 — Matplotlib (Days 8–10)

**Goal:** turn your numbers into two charts you can read at a glance.

- **Day 8:** a bar chart — total spending per category.
- **Day 9:** a line chart — cumulative spending over the two weeks.
- **Day 10:** labels, titles, and saving the charts as image files.

## The mental model

Matplotlib draws in layers:

1. **Figure** — the whole image (the canvas).
2. **Axes** — one chart inside the figure (title, lines, bars).
3. **Marks** — the bars or lines themselves.

The shortest useful script is three ideas: create the axes, draw marks, save.

```python
import matplotlib
matplotlib.use("Agg")        # draw to a file, not to a window
import matplotlib.pyplot as plt   # pyplot is almost always called plt
```

`matplotlib.use("Agg")` matters here: this course runs without a screen, so we draw into files. On your own computer with a desktop, `plt.show()` would open a window instead.

## Day 8 — the bar chart

You already have the numbers from Step 2:

```python
totals = df.groupby("category")["cost"].sum()

plt.figure(figsize=(8, 5))
plt.bar(totals.index, totals.values)   # x = category names, height = totals
plt.title("Total spending per category")
plt.xlabel("Category")
plt.ylabel("Spending (NPR)")
plt.tight_layout()
plt.savefig("output/category_spending.png")
plt.close()
```

Read each line: **what** to draw (bars), **where** (category names on the x-axis), **how tall** (the totals), and **how to label** it. A chart without a title and axis labels is a puzzle for the reader — always label.

## Day 9 — the line chart

Cumulative spending means: "by the end of each day, how much had I spent in total?"

```python
daily = df.groupby("date")["cost"].sum()      # spending per day
cumulative = daily.cumsum()                   # running total

plt.figure(figsize=(10, 5))
plt.plot(cumulative.index, cumulative.values, marker="o")
plt.title("Cumulative spending, 17-30 Nov 2026")
plt.xlabel("Date")
plt.ylabel("Total spent (NPR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/daily_cumulative.png")
plt.close()
```

New tools:

- **`cumsum()`** — cumulative sum: each value adds the one before it. `[100, 200, 50]` becomes `[100, 300, 350]`.
- **`marker="o"`** — draw a dot at each data point.
- **`plt.xticks(rotation=45)`** — tilt date labels so they do not overlap.

## Day 10 — polish and check your eyes

Charts are for reading, so check them like a reader would:

1. Does the bar chart show that Food and Bills dominate? If your chart says otherwise, your groupby is wrong.
2. Does the line only ever go up or stay flat? Cumulative totals never fall. If yours dips, you summed something else.
3. Are the labels readable? Adjust `figsize` until they are.

Open [`problem/charts.py`](../problem/charts.py) and complete the two chart tasks:

```bash
.venv/bin/python 03-matplotlib/problem/charts.py
```

Your PNG files appear in `03-matplotlib/output/`. Open them and compare with `solution/charts.py` when done.
