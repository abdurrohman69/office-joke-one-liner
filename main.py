#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes the entry line to /output/entry.txt.
"""

import os

JOKE = "The office thermostat only has two settings, Arctic and sauna, so HR added 'dressing in layers' to our list of core competencies."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
