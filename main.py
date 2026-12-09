"""Describe Your Cat in One Line — make.fun entry.

Writes one line (<=200 characters) describing a single, unmistakable cat
to /output/entry.txt. Standard library only, fully deterministic: the same
bytes on every run.
"""

import os

ENTRY = (
    "Every morning at 4:12, Milo, a one-eyed tabby with a torn left ear, "
    "headbutts my door until I open it, then drinks from the dripping "
    "bathroom tap."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
# MAKEFUN_OUTPUT exists only so the entry can be verified locally; the
# grader runs without it, so the entry always lands at /output/entry.txt.


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
