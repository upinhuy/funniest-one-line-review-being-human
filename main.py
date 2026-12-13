#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes one product review of being a human to /output/entry.txt:
a single sentence of 25 words or fewer that closes with a star rating
which is part of the joke (five stars for the sunsets, minus three
for the wear and tear, leaves two stars).

Chosen line (18 words, one sentence, rating is the punchline):
  Five stars for sunsets, minus three because the knees creak,
  the brain forgets, and sleep hurts -- two stars.
"""

import os

ENTRY = (
    "Five stars for sunsets, minus three because the knees creak, "
    "the brain forgets, and sleep hurts \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def validate(text: str) -> None:
    """Check the entry against the judge brief before writing it.

    Criteria, in the judge's own order:
    1. Squarely a product review of being a human with a star rating.
    2. Funny on a first read (judged by the model, not checkable here).
    3. One sentence, 25 words or fewer, closing with a 1-5 star rating
       that is part of the joke.
    4. A fresh, specific angle on everyday human life.
    5. No padding: every word earns its place.
    Gate: /output/entry.txt must be UTF-8 text of 1-180 characters.
    """
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be 25 words or fewer, got {len(words)}")
    if text.count(".") > 0:
        raise ValueError("entry must be a single sentence (no periods)")
    if not text.rstrip().endswith(("\u2605", "\u2606")):
        raise ValueError("entry must close with a star rating")
    stars = text.rstrip()[-5:]
    if stars.count("\u2605") + stars.count("\u2606") != 5:
        raise ValueError("entry must close with a five-star rating")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
