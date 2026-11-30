# Step 2 — Problem

**Run your code:**

```bash
.venv/bin/python 02-pandas-numpy/problem/analysis.py
```

Complete the five `TODO` tasks in `analysis.py`. Use the course data file `data/expenses.csv` (34 rows).

1. **Load** — `df = pd.read_csv(...)`. The path is already computed for you as `DATA`.
2. **Filter** — keep rows where `cost > 500`. Store the result in `big`. (Answer: 7 rows — exactly 500 does not count, only above it.)
3. **Group** — `df.groupby("category")["cost"].sum()` into `category_totals`.
4. **Array** — turn the cost column into a NumPy array with `.to_numpy()`.
5. **Statistics** — mean, median, standard deviation of `costs`, one NumPy/pandas command each.

**Check your understanding:**

- `big` has 7 rows. Why is `df[df["cost"] > 500]` safe when no row matches (it returns an empty table, not an error)?
- `category_totals` is a Series, not a DataFrame. What does its *index* hold?
- The mean of costs is about 388 and the median is 250. Why is the mean so much higher? Look at the largest costs in the file.
