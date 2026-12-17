#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow."""

import os

TEXT = (
    "Darling, I didn't trap you: I'm feathers in a pillowcase, not a bear trap. "
    "You stayed for my cool side's five-star customer service.\n"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.endswith("\n") and TEXT.count("\n") == 1
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
