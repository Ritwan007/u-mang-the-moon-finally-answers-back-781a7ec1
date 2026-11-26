#!/usr/bin/env python3
"""One-line Moon comeback entry for make.fun's The Moon Finally Answers Back.

Writes exactly one line — the Moon's own reply to four billion years of
wishes, howls and late-night promises — to /output/entry.txt.
No trailing newline, so the file holds exactly the line itself
(110 chars, 112 bytes), inside the competition gate of 1-240 UTF-8
characters, not only whitespace.
"""

from pathlib import Path

LINE = "Four billion years of wishes, howls, and \"I promise I'll change on Monday\" \u2014 and Monday still hasn't shown up."
OUT = Path("/output/entry.txt")


def main() -> None:
    # Mirror the sealed gate before writing anything.
    assert 1 <= len(LINE) <= 240, "line outside the 1-240 char gate"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    encoded = LINE.encode("utf-8")
    assert len(encoded) == 112, "unexpected byte length"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(encoded)


if __name__ == "__main__":
    main()
