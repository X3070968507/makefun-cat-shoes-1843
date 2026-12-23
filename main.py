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


def check_line(text):
    """Guard the brief: one line, under 160 characters, nothing else."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse must be 1-159 characters")
    if "\n" in text or text.strip() != text:
        raise ValueError("excuse must be a single trimmed line")
    return text


def write_entry(path, text):
    """Write atomically and read back, so a truncated or re-encoded
    write fails loudly here instead of silently at the gate."""
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            raise ValueError("entry.txt readback mismatch")


def main():
    line = check_line(LINE)
    write_entry("/output/entry.txt", line)
    print(line)


if __name__ == "__main__":
    main()
