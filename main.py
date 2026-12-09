"""A Dog's One-Line Yelp Review - a dog rates ordinary life, stars and all.

Writes entry.txt: one single-line Yelp review in one dog's voice, with dog
logic (smells, snacks, doorbells) driving the verdict. Stdlib only.
"""

import os
import sys

ENTRY = """Dropped Cheese - 5 stars - A whole cube of cheddar fell from the sky onto MY floor and the human tried to invoke the "five-second rule" like I don't know the law, but I cited precedent (the Great Grape Escape, 2024) and won. Salty, crunchy, gone in 0.4 seconds - would inhale again before the vacuum gets its cut."""

def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")

def main():
    text = ENTRY.strip() + "\n"
    body = text.strip()
    if "\n" in body:
        raise SystemExit("the review must be a single line")
    if "5 stars" not in body or "vacuum" not in body:
        raise SystemExit("the review lost its stars or its last line")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
