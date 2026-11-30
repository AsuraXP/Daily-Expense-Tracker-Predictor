# Step 4 — Solution

`classifier.py` builds the pipeline, trains it, predicts the demo items, and opens an interactive prompt.

What to check against your own code:

- `make_pipeline(CountVectorizer(ngram_range=(1, 2)), MultinomialNB())` — words and word-pairs become counts; Naive Bayes learns the stats.
- `model.fit(df["item"], df["category"])` — inputs are names, answers are categories.
- `model.predict([text])[0]` — predict takes a *list* of texts and returns an array, so index `[0]` pulls out the first guess.

Run it and play with the prompt:

```bash
.venv/bin/python 04-scikit-learn/solution/classifier.py
```

Try these, and think about *why* each guess happens:

| You type | Expected | Why |
|----------|----------|-----|
| Chicken Momo | Food | "momo" always appears with Food in training |
| Pathao Ride | Transport | "pathao" and "ride" always appear with Transport |
| Electricity bill | Bills | "bill"/"electricity" point to Bills |
| Dragon fruit spaceship | some guess | no useful words — the model still answers, which is its weakness |

**Honesty check:** your model saw 34 examples. Its guesses on new words are luck as much as learning. Real classifiers are tested on data they never trained on — you will learn that proper testing if you continue to a data-science course.
