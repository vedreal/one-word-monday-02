#!/usr/bin/env python3
"""One Word Monday (u-aldy998-one-word-monday-5ee29a92).

Writes the entry word to /output/entry.txt.

The word: "Unpaused". The weekend was on pause; Monday presses play again.
It names the exact feeling of a Monday in a single fresh word: not the
obvious "tired" or "ugh", but the moment life resumes after two paused days.
One word, eight characters, no explanation needed.
"""

import os
import sys

WORD = "Unpaused"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Gate: 1 to 16 UTF-8 characters, not only whitespace.
    text = WORD
    if not (1 <= len(text) <= 16):
        print(f"gate fail: length {len(text)} outside 1..16", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: blank entry", file=sys.stderr)
        return 1
    if any(c.isspace() for c in text):
        print("gate fail: entry must be a single word", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and confirm the bytes on disk match exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        print(f"verify fail: read back {back!r} != {text!r}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
