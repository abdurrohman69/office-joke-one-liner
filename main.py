#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes the entry line to /output/entry.txt.
"""

import os

JOKE = "I labelled my lunch with my name and a fake HR case number, and by 12:40 the thief had eaten it, washed the box, and left a note saying 'great seasoning.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
