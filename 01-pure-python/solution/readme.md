# Step 1 — Solution

`expenses.py` is a complete answer to the five tasks in the problem.

What to check against your own code:

- **Task 1** — 16 expense dictionaries, all with the same four keys.
- **Task 2** — the accumulate pattern: `total = 0` … `total += e["cost"]` … `return total`.
- **Task 3** — the compare pattern: keep a `best` item and replace it when you find a higher cost.
- **Task 4** — the bucket pattern: `totals = {}`, then add to the right key.
- **Task 5** — `csv.DictWriter` to save, `csv.DictReader` to load, `int(row["cost"])` to convert the numbers back.

Run it to see the expected output:

```bash
python3 01-pure-python/solution/expenses.py
```

**Then close this readme and write the functions again from memory.** That second attempt is the real practice.
