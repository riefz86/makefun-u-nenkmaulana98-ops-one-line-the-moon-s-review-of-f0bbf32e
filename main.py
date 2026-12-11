#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes one line to /output/entry.txt: the Moon reviewing Earth after
watching it for four billion years.

The sealed scorer's gate: /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. Validate before writing
so a bad line fails loudly here instead of silently scoring 0.
Run with --check to validate without writing.
"""

import os
import sys

LINE = (
    "I pulled your tides for four billion years; you thanked me "
    "with a flag, a footprint, and fifty years of silence."
)

# The gate from RULES.txt: 1 to 140 characters.
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line.strip() or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main(argv=None) -> None:
    entry = validate(LINE)
    if argv and "--check" in argv:
        print(f"OK: {len(entry)} characters, single line")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
