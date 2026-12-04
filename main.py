#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to the output directory
(MAKEFUN_OUTPUT_DIR, default /output/entry.txt). Pure Python standard
library, fully deterministic: the same line on every run.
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
    # Grader runs with cwd=/ on a READ-ONLY filesystem: never write to the
    # working directory, only to the output dir (MAKEFUN_OUTPUT_DIR or /output).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
