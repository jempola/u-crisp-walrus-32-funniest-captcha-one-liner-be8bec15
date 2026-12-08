#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.
Deterministic, standard library only.
"""

import os

# The joke in two beats: the familiar image-selection instruction,
# then the sting — the machine never needed the test at all.
PROMPT = "Please select all images containing a human."
STING = "Don't worry \u2014 we already know which one is you."

LINE = PROMPT + " " + STING

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only whitespace, exactly one line. Enforce it
# here so a future edit to the line can never silently break it.
assert 1 <= len(LINE) <= 200, "joke line must be 1-200 characters"
assert "\n" not in LINE and LINE.strip(), "joke line must be a single non-blank line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
