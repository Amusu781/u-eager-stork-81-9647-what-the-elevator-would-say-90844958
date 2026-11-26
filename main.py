#!/usr/bin/env python3
"""What the Elevator Would Say.

Writes the funniest one line a talking elevator could say, 120 characters
at most, spoken in the elevator's own voice, to /output/entry.txt.
"""

import os
import shutil

MAX_CHARS = 120

LINE = "I have carried 4,000 people today and not one of them held the door for me. Doors closing."

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "line must be 1-120 non-blank chars"

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def clear_output():
    os.makedirs(OUT, exist_ok=True)
    for entry in os.scandir(OUT):
        if entry.is_dir():
            shutil.rmtree(entry.path)
        else:
            os.unlink(entry.path)


def main():
    clear_output()
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
