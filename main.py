#!/usr/bin/env python3
"""Invent a Word We Need — make.fun entry.

Writes one coined word and its one-line definition (at most 140
characters) to /output/entry.txt, where the sealed scorer reads it.

The word: updatigue (update + fatigue) — the weary sigh of tapping
"remind me later" on the same update for the ninth time.
"""

import os
import sys

ENTRY = "updatigue \u2014 the weary sigh of tapping 'remind me later' on the same update for the ninth time."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 limit", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    word, sep, definition = text.partition(" \u2014 ")
    if not sep or len(word.split()) != 1 or not definition.strip():
        print("entry must be one word, an em dash, then its definition", file=sys.stderr)
        return 1
    if not word.isalpha():
        print(f"coined word {word!r} must be letters only", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
