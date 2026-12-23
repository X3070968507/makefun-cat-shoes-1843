#!/usr/bin/env python3
"""Write one late excuse: the cat sat on the shoes and would not move.

Standard library only. The program writes a single line (under 160
characters) to /output/entry.txt, where the grader reads it.
"""

import os

# First draft: plain and clear, but the joke can land harder.
LINE = (
    "Sorry I'm late, my cat sat on my shoes and refused to move, "
    "so I had to wait until she decided I could leave."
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
