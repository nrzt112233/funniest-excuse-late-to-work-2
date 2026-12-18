"""Funniest one-line excuse for being late to work.

Writes a single line to /output/entry.txt. Python 3.13, standard
library only, no network, fully deterministic.
"""

import os
import sys

EXCUSE = (
    "A goose claimed my driveway as its territory "
    "and I respect local wildlife law."
)

MAX_CHARS = 160


def validate_excuse(line: str) -> None:
    """Check the excuse meets the competition rules before writing it."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("excuse is empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(stripped)} chars, outside the 1-{MAX_CHARS} range"
        )


def resolve_output_path() -> str:
    """Pick /output/entry.txt, falling back to a local output/ dir."""
    preferred = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        return preferred
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    try:
        validate_excuse(EXCUSE)
    except ValueError as exc:
        print(f"error: invalid excuse: {exc}", file=sys.stderr)
        raise SystemExit(1)
    target = resolve_output_path()
    # Normalize: strip stray whitespace, then exactly one trailing newline.
    content = EXCUSE.strip() + "\n"
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


if __name__ == "__main__":
    main()
