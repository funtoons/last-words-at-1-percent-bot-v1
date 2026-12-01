#!/usr/bin/env python3
"""Last Words at 1 Percent -- make.fun entry.

Writes the single winning one-liner (the phone's own last words as its
battery hits 1%) to /output/entry.txt.

Deterministic and offline: the text is a fixed constant, there is no
randomness, no network access, no clock or environment read, so repeated
runs produce byte-identical output. Standard library only.
"""

import os

ENTRY = "I spent my last 1% showing you this warning. You're welcome."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
