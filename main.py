#!/usr/bin/env python3
"""Describe Your Cat in One Line -- round 2 entry.

Writes a single line (125 characters) describing Simba to
/output/entry.txt. Standard library only. Deterministic: the exact
same bytes on every run, with no trailing newline.
"""

import os

LINE = (
    "Every Tuesday, Simba, a one-eyed tabby, steals the neighbour's "
    "doormat and drags it home like a trophy he refuses to explain."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts characters, and the
        # entry is exactly one line, so write the line bare.
        handle.write(LINE)


if __name__ == "__main__":
    main()
