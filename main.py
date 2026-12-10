"""The Robots Moved In entry.

Writes one single-line joke about robots quietly taking over everyday life
to /output/entry.txt. The line is fixed, so every run produces identical
output (deterministic, no clock, no randomness, no network).
"""

import os

LINE = (
    "The robots took over so quietly that my vacuum has a name, my fridge "
    "has rules, and I now knock before entering my own kitchen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
