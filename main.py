#!/usr/bin/env python3
"""The Easiest Bounty in the World — entry: one word.

Writes exactly one word, ``petrichor``, to ``entry.txt`` in the
make.fun output directory.
"""

import os

WORD = "petrichor"


def resolve_out_dir():
    """Return the output directory: $MAKEFUN_OUTPUT_DIR, else /output, else ./out."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./out"


def main():
    word = WORD
    # Gate: exactly one word, no whitespace, 1-280 characters, UTF-8.
    assert word == word.strip(), "word must not have surrounding whitespace"
    assert len(word.split()) == 1, "entry must be exactly one word"
    assert " " not in word and "\t" not in word and "\n" not in word
    assert 1 <= len(word) <= 280, "word must be 1-280 characters"
    word.encode("utf-8")
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)
    print(f"wrote {path}: {word}")


if __name__ == "__main__":
    main()
