#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack.

Deterministic, no network. Writes a single-line entry (<= 180 chars)
to /output/entry.txt, falling back to output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "5-min protein bowl: 200g Greek yogurt, 1 can tuna (drained), "
    "diced cucumber+tomato, lemon juice, chili flakes, salt; stir, "
    "top with a boiled egg and pumpkin seeds. ~45g protein."
)

MAX_CHARS = 180


def validate(entry: str) -> str:
    """Return the entry if it is one line of at most 180 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return entry


def write_entry(entry: str) -> Path:
    """Write to /output/entry.txt, falling back to output/entry.txt."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output or output/")


def main() -> None:
    entry = validate(ENTRY)
    path = write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars, written to {path})")


if __name__ == "__main__":
    main()
