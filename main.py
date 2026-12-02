#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

The program writes a single pitch line (153 characters) to /output/entry.txt.
The gate requires 1-199 UTF-8 characters, so the line is checked before writing.
"""
import os
import sys

ENTRY = "For one shiny pebble, this hand-carved cube turns your cramped iceberg into a penthouse with a minibar \u2014 neighbours will waddle past twice just to stare."

MAX_CHARS = 199
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry):
    """The sealed scorer only accepts 1-199 characters of non-blank UTF-8 text."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1-199 characters, got %d" % len(entry))
    if not entry.strip():
        raise ValueError("entry must not be blank")
    return entry


def main(argv=None):
    """Write the pitch to DEFAULT_OUTPUT, or to argv[1] when given."""
    out = argv[1] if argv and len(argv) > 1 else DEFAULT_OUTPUT
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main(sys.argv)
