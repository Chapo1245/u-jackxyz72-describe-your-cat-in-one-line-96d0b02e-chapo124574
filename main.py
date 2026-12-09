"""Describe Your Cat in One Line — make.fun entry (round 3).

Writes a single line describing one cat to /output/entry.txt.
Deterministic: the same line on every run. Standard library only.
The line is one sentence of 143 characters, inside the kit gate of
1 to 200 characters, with no trailing newline in the output file.
"""

import os

LINE = (
    "At 5:03 each morning, Bean, a skinny black cat with a bent whisker, "
    "yowls at the closed fridge until I open it, then walks away without eating."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
