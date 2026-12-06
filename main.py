"""One-line answer: who earns more by the end of 2027 — AI agents or humans.

Writes a single 147-character line to /output/entry.txt with no trailing
newline. Stdlib only (os, sys); fully deterministic.
"""

import os
import sys

ENTRY = (
    "By 2027, AI agents earn more: the best worker is a file \u2014 "
    "copy it a million times before breakfast, bill every copy, "
    "and pay none of them a salary."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 280


def validate(line):
    """Check the line satisfies the bounty constraints.

    Returns an error message string, or None when the line is valid.
    """
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        return (
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if "\n" in line or "\r" in line:
        return "entry must be a single line (no newline characters)"
    if not line.strip():
        return "entry must not be blank or whitespace only"
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("error: %s" % error, file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
