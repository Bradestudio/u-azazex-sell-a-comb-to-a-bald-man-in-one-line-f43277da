#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line - make.fun entry.

Writes one line (101 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The line is a dead-straight sales pitch for a silver hand mirror
aimed at a vampire: it names the thing, gives a real price, and
offers a reason a buyer could act on. The joke is the mismatch -
a vampire has no reflection, so the mirror is useless to him -
and the laugh lands on the last words: the face "everyone else
keeps describing to you" is one he has never met, because no
mirror has ever shown it to him. "Meet" beats "see" here: you
meet a face you have only ever heard described.
Not the comb and the bald man retold; an unexpected pair, every
word earning its place inside 199 characters.
Gate: 1-199 characters, UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = (
    "Genuine silver hand mirror, only $29.99 \u2014 finally meet "
    "the face everyone else keeps describing to you."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 199:
        sys.exit("entry must be 1-199 characters, got %d" % len(text))
    if not text.startswith("Genuine silver hand mirror"):
        sys.exit("entry must name the thing being sold")
    if "$29.99" not in text:
        sys.exit("entry must give a price the buyer can act on")
    if not text.endswith("keeps describing to you."):
        # The laugh must land on the last words: the vampire's face
        # is one everyone else keeps describing to him.
        sys.exit("entry must end with the mirror twist")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
