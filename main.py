#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun entry.

Writes the single champion word to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), then reads it back to
verify the bytes match exactly.

The word: Cinderella — the Wi-Fi that turns into a pumpkin at
midnight. Every night, right on schedule, the signal dies and
the household is back to staring at a dead router.
"""

import os
import sys

WORD = "Cinderella"


def validate(word: str) -> bytes:
    """Enforce the competition gate before anything is written.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 20 characters, not only white space, and the brief requires
    exactly one word with no context needed.
    """
    if not word or word != word.strip():
        raise ValueError("word must not be empty or padded with whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word, no spaces")
    data = word.encode("utf-8")
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1 to 20 characters")
    return data


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)

    data = validate(WORD)
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        if f.read() != data:
            print("verification failed: entry.txt bytes differ",
                  file=sys.stderr)
            return 1

    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
