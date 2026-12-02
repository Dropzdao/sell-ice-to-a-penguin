#!/usr/bin/env python3
"""Sell ice to a penguin in one line."""
import os

ENTRY = "For one shiny pebble, this hand-carved cube turns your cramped iceberg into a penthouse with a minibar \u2014 neighbours will waddle past twice just to stare."

# The gate requires 1-199 UTF-8 characters; our line is 153.
assert 1 <= len(ENTRY) <= 199

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
