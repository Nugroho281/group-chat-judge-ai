#!/usr/bin/env python3
"""Entry for 'Name the Group Chat Between You and the Judge AI'.

Writes a single short funny group chat name for the chat between the
author and the make.fun judge AI to /output/entry.txt.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only whitespace.
"""

import os

NAME = "please don't rank this chat"
MAX_CHARS = 140


def validated_name(name):
    """Return the name if it passes the sealed scorer's gate, else fail."""
    text = name.strip()
    if not text:
        raise ValueError("entry name must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry name exceeds 140 characters")
    return text


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    text = validated_name(NAME)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
