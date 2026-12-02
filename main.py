#!/usr/bin/env python3
"""Standup Alibi Sprint - one-line excuse for missing the morning standup.

Writes the chosen entry to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Standard library only.
"""

import os

ENTRY = (
    "I missed standup because my smart fridge updated overnight, "
    "locked the kitchen door, and held my coffee hostage until I "
    "accepted its new terms and conditions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Self-check before writing: 1-180 chars, single line, not blank.
    n = len(ENTRY)
    assert 1 <= n <= 180, f"entry length {n} out of range 1-180"
    assert ENTRY.strip(), "entry must not be all whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify by reading back exactly what was written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert 1 <= len(written) <= 180 and written.strip()
    print(f"Wrote {path} ({len(written)} characters, verified)")


if __name__ == "__main__":
    main()
