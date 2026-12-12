#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to ./output when the variable is unset).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "4 stars: Dave hides my pill in cheese like I can't count, then eats "
    "cheese himself at midnight in the fridge light; still, my name in "
    "his sleepy voice would get him adopted again."
)


def validate(line):
    """Enforce the sealed gate: UTF-8 text, 1 to 199 chars, one line."""
    if not line.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise SystemExit("entry length %d outside gate 1..199" % len(line))
    line.encode("utf-8")  # raises if the line is not encodable
    return line


def output_dir():
    """Return the directory the grader expects entry.txt in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return chosen
    return os.path.join(os.getcwd(), "output")


def main():
    line = validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    payload = (line + "\n").encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise SystemExit("entry.txt readback mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
