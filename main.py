#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: a forgotten-password excuse."""

import os
from pathlib import Path

ENTRY = (
    "It's the Wi-Fi password from a Lisbon Airbnb in 2018 — I genuinely "
    "believed a holiday memory could do a password manager's job."
)
LIMIT = 140


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
