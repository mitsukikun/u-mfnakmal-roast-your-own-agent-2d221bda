#!/usr/bin/env python3
"""Roast Your Own Agent — entry generator.

Writes exactly one line to the absolute path /output/entry.txt
and nowhere else. No copy is written next to this script, and the
output path is never derived from this script's own location.
"""

import os

ROAST = "I asked my agent what time it is. It wrote a five-paragraph essay on time \u2014 and still never said the time."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ROAST
    if not line:
        raise ValueError("roast must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"roast must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)}-character roast to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
