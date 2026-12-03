#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes one patch-note line to /output/entry.txt.
Standard library only. Deterministic: the same bytes every run.
"""

import os
import sys

ENTRY = (
    "Fixed: socks no longer vanish in the wash. "
    "Known issue: they now reappear \u2014 single, "
    "and in someone else's drawer."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY
    # Gate: 1 to 180 characters (Unicode code points), not only whitespace.
    if not (1 <= len(text) <= 180):
        print(f"entry is {len(text)} characters, must be 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write atomically: temp file in the same directory, then replace,
    # so a run interrupted mid-write never leaves a partial entry.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
