#!/usr/bin/env python3
"""The 2 A.M. Sock: one line from a washing machine woken for a single sock.

The owner woke the machine at 2 a.m. to wash exactly one sock. The machine
did precisely what it was asked -- a wash -- at the full volume a spin cycle
allows. The joke is the machine following the order to the letter: a wash
was requested, silence was never part of the deal.

Stdlib only. No network, no randomness, no clock: the same line every run.
"""

import os
import sys

LINE = "You woke me at 2 a.m. for one sock, so I gave you the loudest spin I own \u2014 you asked for a wash, not a whisper."

# The bounty gate: one line, 1 to 280 characters, nothing attached.
MAX_CHARS = 280


def gate(line):
    """Refuse anything the sealed scorer would refuse."""
    if not line:
        raise ValueError("line must not be empty")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line.strip() != line:
        raise ValueError("line must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("line must be at most %d characters" % MAX_CHARS)
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(c) < 32 or ord(c) == 127 for c in line):
        raise ValueError("line must not contain control characters")
    return line


def main():
    line = gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line:
            raise RuntimeError("entry.txt does not hold the line we wrote")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
