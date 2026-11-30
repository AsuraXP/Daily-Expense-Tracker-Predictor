# Step 4 — Your first ML model (Days 11–14)

**Goal:** train a text classifier. You type a new item name — "Chicken Momo" — and the model answers "Food".

## What a classifier does

A **classifier** is a function with two phases:

1. **Train (`fit`)**: show it examples that already have answers. Here: item names with their known categories.
2. **Predict**: give it something new, and it guesses the answer.

Machine learning in one sentence: *find patterns in labelled examples, then apply those patterns to new cases.*

## The problem: words are not numbers

Models count things, so text must become numbers first. **`CountVectorizer`** does that with a word tally:

```
"Chicken Momo"  ->  {chicken: 1, momo: 1}
"Momo plate"    ->  {momo: 1, plate: 1}
```

Each unique word gets a column; each sentence becomes a row of counts. Words that often appear together help too (`ngram_range=(1, 2)` counts pairs like "chicken momo").

## The model: Naive Bayes

**`MultinomialNB`** (Naive Bayes) learns simple word-to-category statistics from the training data:

- "momo" appeared 3 times, always with Food → a new "momo" is probably Food.
- "ride" appeared 3 times, always with Transport → probably Transport.

It is called *naive* because it treats words as independent, which is not true in real language — but for short labels it works well with little data.

## Put them together: a pipeline

A **pipeline** chains steps so every input flows through the same path:

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

model = make_pipeline(CountVectorizer(ngram_range=(1, 2)), MultinomialNB())
model.fit(df["item"], df["category"])          # train: X = names, y = categories

model.predict(["Chicken Momo"])                # -> array(['Food'], dtype=object)
```

Vocabulary:

- **Feature** — a number the model uses as input. Here: word counts.
- **Label** — the answer the model learns to produce (`category`).
- **`fit(X, y)`** — train on inputs `X` and answers `y`.
- **`predict(X)`** — guess answers for new inputs.

## Be honest about the limits

Your training data has 34 items. That is a toy dataset:

- The model will do well on words it has seen ("Momo", "Pathao", "bill").
- It will guess on brand-new words — sometimes right, sometimes wrong.
- Real models need hundreds to millions of examples, and their accuracy must be tested on data the model never saw during training.

Knowing a model's limits is part of using it. A confident wrong guess is worse than "I don't know".

## Your tasks

Open [`problem/classifier.py`](../problem/classifier.py):

1. Build the pipeline.
2. `fit` it on `df["item"]` and `df["category"]`.
3. Predict the demo items and print each guess.
4. Optional: add the interactive loop — type an item, get a guess, type `q` to quit.

```bash
.venv/bin/python 04-scikit-learn/problem/classifier.py
```

Expected demo guesses: Chicken Momo → Food, Pathao Ride → Transport, Movie ticket → Entertainment, Electricity bill → Bills. Then compare with `solution/classifier.py`.
