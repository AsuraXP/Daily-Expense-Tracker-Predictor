# Step 4 — Problem

**Run your code:**

```bash
.venv/bin/python 04-scikit-learn/problem/classifier.py
```

Complete the `TODO` tasks in `classifier.py`:

1. **Build** the pipeline: `make_pipeline(CountVectorizer(ngram_range=(1, 2)), MultinomialNB())`.
2. **Train**: `model.fit(df["item"], df["category"])`.
3. **Predict** the four demo items and print each guess.
4. **Optional:** the interactive loop is already written — once `model` exists, run the file and type your own item names ("Chicken Momo", "Pathao ride", "Dal bhat"...). Type `q` to stop.

**Check your understanding:**

- Why can the model not train directly on text? What converts words to numbers?
- `fit` gets two arguments: `df["item"]` and `df["category"]`. Which one is `X` (the input) and which is `y` (the answer)?
- The model has never seen the exact string "Chicken Momo". Why can it still guess "Food"?
- Make it fail on purpose: predict `"Dragon fruit spaceship"`. What happens, and why is that honest behaviour?
