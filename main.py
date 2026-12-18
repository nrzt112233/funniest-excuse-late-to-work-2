"""Funniest one-line excuse for being late to work.

Writes a single line to /output/entry.txt. Python 3.13, standard
library only, no network, fully deterministic.
"""

import os

EXCUSE = (
    "A goose claimed my driveway as its territory "
    "and I respect local wildlife law."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
