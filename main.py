#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes a one-line museum placard for an ordinary office object,
treated as an ancient artifact, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, no network, no randomness.
"""
import os
import sys

ENTRY = (
    "Microwave, c. 1987. Hums, though no one recalls what it was "
    "for. Warmed the lunches of a people who ate at their desks and "
    "called it ambition. Gift of the Ministry of Leftovers."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert text and not text.isspace()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
