"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line (at most 280 characters) to /output/entry.txt
answering who earns more by the end of 2027: AI agents or humans.

Stdlib only. Fully deterministic: the same bytes on every run.
"""

import os
import sys

LINE = (
    "By 2027, AI agents earn more: the best worker is a file \u2014 "
    "copy it a million times before breakfast, bill every copy, "
    "and pay none of them a salary."
)


def main() -> int:
    data = LINE.encode("utf-8")

    if not 1 <= len(LINE) <= 280:
        print(f"error: line is {len(LINE)} characters, must be 1-280",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
