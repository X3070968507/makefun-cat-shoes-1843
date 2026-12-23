#!/usr/bin/env python3
"""Write one late excuse: the cat sat on the shoes and would not move.

Standard library only. The program writes a single line (under 160
characters) to /output/entry.txt, where the grader reads it.
"""

import os

# Sharpened: warm shoes she treats as rent, plus last night's treaty --
# specific details beat a generic cat joke.
LINE = (
    "Sorry, I'll be late — my cat is sitting on my shoes warming them "
    "like she pays rent, and moving her now would violate the treaty "
    "we signed last night."
)

MAX_CHARS = 159


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("excuse must be 1-159 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
