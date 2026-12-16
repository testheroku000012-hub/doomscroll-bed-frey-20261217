#!/usr/bin/env python3
"""Bed Excuse: the bed refuses release after a 2:47 doomscroll."""

import os

ENTRY = (
    "I watched you doomscroll until 2:47 under my blanket, so at 6:30 "
    "I'm not releasing you just so you can blame me for a bedtime you "
    "treated as a rumor."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
