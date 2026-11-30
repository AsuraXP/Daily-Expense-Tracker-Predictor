"""Step 4 problem: guess an expense category from its name.

Run from the repository root:

    .venv/bin/python 04-scikit-learn/problem/classifier.py

Complete every TODO. Once the model exists, the interactive loop lets you
type item names yourself (type q to quit).
"""

from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

DATA = Path(__file__).resolve().parents[2] / "data" / "expenses.csv"
df = pd.read_csv(DATA)

# TODO Task 1: build the pipeline.
#   make_pipeline(CountVectorizer(ngram_range=(1, 2)), MultinomialNB())
model = None

# TODO Task 2: train the model.
#   model.fit(df["item"], df["category"])
# (nothing to write here if you train right after building the pipeline;
#  the training line belongs just below Task 1)

demo_items = ["Chicken Momo", "Pathao Ride", "Movie ticket", "Electricity bill"]


def report(label, value):
    if value is None:
        print(f"  [TODO] {label}")
    else:
        print(f"  [done] {label}: {value}")


def main():
    print("Step 4 — first text classifier")

    report("Model built and trained", None if model is None else type(model).__name__)

    if model is None:
        print("  [TODO] Tasks 1-2: build the pipeline and fit it on item/category")
    else:
        # Task 3: predict each demo item and print the guess.
        #   guess = model.predict([item])[0]
        for item in demo_items:
            print(f"  [TODO] Task 3: predict {item!r}")

        print("\nTry it yourself: type an item name, or q to quit.")
        try:
            while True:
                text = input("> ").strip()
                if text.lower() in {"q", "quit", ""}:
                    break
                guess = model.predict([text])[0]
                print(f"  -> {guess}")
        except (EOFError, KeyboardInterrupt):
            print()

    print("\nNext: compare your code with solution/classifier.py")


if __name__ == "__main__":
    main()
