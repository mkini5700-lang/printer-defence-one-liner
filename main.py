#!/usr/bin/env python3
"""The Printer's Defence — entry program (program/v1).

Writes one text to /output/entry.txt: a single line, at most 200
characters, spoken by the office printer itself in the first person
after it jammed five minutes before the big deadline. Family-friendly,
plain English, no brands, no links.

The line is the winner of a 10-variant blind head-to-head tournament
(see TOURNAMENT.md), revised once for timing: it names the jam, keeps
the grievance only a printer can have — an empty yellow cartridge
blocking a black-and-white document — and lands the twist in its own
second sentence.
"""

import os
import sys

# The printer's own excuse. 124 characters, one line.
ENTRY = (
    "Your document was black and white, but I'm out of yellow, so I "
    "jammed. I don't make the rules; I just enforce them in paper."
)


def check(text: str) -> None:
    """Fail loudly if the entry ever breaks the brief's hard gates."""
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1..200"
    assert "\n" not in text, "entry must be a single line"
    assert "http" not in text.lower(), "no links allowed"
    assert text.strip() == text, "no leading/trailing whitespace"


def write_entry(text: str) -> str:
    """Write entry.txt (mode 0644) where the harness reads it.

    In the sandbox that is /output/entry.txt; on a developer machine
    without /output, fall back to ./output/entry.txt so the exact same
    bytes can be inspected locally.
    """
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> int:
    check(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters, 1 line -> {path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
