#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single-sentence, shameless apology from a housecat after
knocking a full cup of coffee onto a keyboard, to /output/entry.txt.
Stdlib only; paths resolved from this file, never from the cwd.
"""
import os

# The joke's beats: a grudging "I'm sorry" that immediately blames the
# coffee's placement, a concrete feline detail (cats hunt warm keyboards),
# and the punch lands in the last four words — the cat declines sainthood
# rather than responsibility. One sentence, one breath, no repair offered.
LINE = (
    "I'm sorry I knocked your coffee onto the keyboard \u2014 "
    "it was sitting beside the warmest keys in the house, "
    "and I am a cat, not a saint."
)


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
