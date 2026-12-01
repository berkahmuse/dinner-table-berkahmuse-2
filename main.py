#!/usr/bin/env python3
"""The Dinner Table Argument Line - entry program.

Writes a single unpopular food opinion (180 characters or fewer) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no randomness, no network, no clock. The same line,
byte for byte, on every run.
"""

import os
import sys

LINE = "Soup is not a meal, it is a warm drink pretending to be dinner."


def main() -> int:
    # Gate: the entry must be UTF-8 text of 1 to 180 characters, not only
    # whitespace, and a single sentence on one line. Fail loudly instead
    # of writing an invalid entry.
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "entry fails the gate"
    assert "\n" not in LINE and LINE.count(".") == 1, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
