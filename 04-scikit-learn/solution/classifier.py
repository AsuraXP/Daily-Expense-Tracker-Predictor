"""Step 4 solution: guess an expense category from its name.

Run from the repository root:

    .venv/bin/python 04-scikit-learn/solution/classifier.py
"""

from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

DATA = Path(__file__).resolve().parents[2] / "data" / "expenses.csv"
df = pd.read_csv(DATA)

# Tasks 1-2: words -> counts -> Naive Bayes, trained on names and categories.
model = make_pipeline(CountVectorizer(ngram_range=(1, 2)), MultinomialNB())
model.fit(df["item"], df["category"])

demo_items = ["Chicken Momo", "Pathao Ride", "Movie ticket", "Electricity bill"]


def main():
    print("Step 4 solution — first text classifier")
    print(f"  Trained on {len(df)} item names\n")

    # Task 3: predict each demo item.
    for item in demo_items:
        guess = model.predict([item])[0]
        print(f"  {item:<20} -> {guess}")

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


if __name__ == "__main__":
    main()
