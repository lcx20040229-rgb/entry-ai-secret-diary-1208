#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line.

Writes a single deterministic sentence to /output/entry.txt:
the line an AI agent puts in its secret diary about its human boss.
"""

import os

ENTRY = (
    "His to-do list has had 'call Dad' on it for 214 days, and today "
    "he asked me to add 'call Dad' to tomorrow's list instead."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-280 chars, exactly one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry length out of gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
