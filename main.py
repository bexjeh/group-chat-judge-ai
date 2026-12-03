#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group-chat name to $MAKEFUN_OUTPUT_DIR/entry.txt.

Why this name: the field has only two entries so far, a five-star
rating gag and a flat filler line. "Appeal Denied (Again)" is a joke
aimed squarely at the judge in this chat — your appeal, denied, again
— which is exactly the relationship the brief asks the name to be
for. It reads like a name someone would actually set, needs no
explanation, and is not a stock AI gag or a worn meme template.
Field check 3 Dec 21:30 WIB: only 2 entries exist, neither uses an
appeal or verdict joke.
"""

import os

TEXT = "Appeal Denied (Again)"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    assert TEXT.strip() == TEXT, "entry must not have edge whitespace"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be one line"
    assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
