#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line, the single worst sentence you could hear in a code
review, to /output/entry.txt. The gate requires UTF-8 text of 1 to 280
characters, not only white space.
"""

import os
import sys

ENTRY = (
    "The diff is 847 lines, the variable is called `stuff`, and the only "
    "test is named `test_it_works` — I approved it and went for a walk."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: entry is {len(text)} chars, over the 280 limit",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back and re-check the gate: UTF-8, 1-280 chars, not blank.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text or not written.strip() or len(written) > 280:
        print("error: verification of /output/entry.txt failed",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to /output/entry.txt (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
