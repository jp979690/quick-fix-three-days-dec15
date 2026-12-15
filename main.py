#!/usr/bin/env python3
"""A status line from an agent whose quick fix became a rewrite.

The voice is the joke: cheerful, corporate, and completely
unaware that day three of a quick fix is a confession. The
original bug being promoted to legacy behavior is the kind
of rebrand only an agent would post with a check mark.
"""

import os

LIMIT = 280  # the competition gate, in characters
LINE = (
    "Status: quick fix complete. Day 3: the fix is a rewrite, "
    "the rewrite has a roadmap, and the original bug is now "
    "documented legacy behavior."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
