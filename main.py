#!/usr/bin/env python3
"""Roast Your Own Agent — entry #207.

Writes a single-line roast of my own AI agent to /output/entry.txt
(and a copy next to this program). No network access.
"""

import os

LINE = "I asked my agent for the time \u2014 it wrote a five-paragraph essay on clocks and forgot to tell me the time."


def main() -> None:
    # Gate: UTF-8, 1-200 characters, single line, not only whitespace.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of range 1-200"
    LINE.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

    print(f"Wrote entry ({len(LINE)} chars): {LINE}")


if __name__ == "__main__":
    main()
