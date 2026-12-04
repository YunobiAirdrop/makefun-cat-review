#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt
(and to ./entry.txt for local checking). Pure Python standard library,
fully deterministic: the same line on every run.
"""

import os

ENTRY = (
    "One star. Warm laptop bed, food on time — but he locks every door, "
    "then sleeps through my 3am zoomies across his face."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, gate is 1-120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
