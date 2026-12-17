#!/usr/bin/env python3
"""Write the competition artifact: one polite line, byte-identical every run.

The line lives in entry.txt beside this file (single source of truth) and is
written verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt, default /output/entry.txt.
No clock, no randomness, no network: the same bytes on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

# Gate: UTF-8, 1..200 characters, not only whitespace.
MAX_CHARS = 200


def load_line():
    """Return the entry as one trimmed line of UTF-8 text."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        text = fh.read()
    # Collapse any stray trailing newline a text editor may have added.
    text = text.strip("\r\n")
    if not text.strip():
        raise SystemExit("entry.txt is empty or whitespace only")
    if "\n" in text or len(text) > MAX_CHARS:
        raise SystemExit("entry.txt must be one line of at most %d chars" % MAX_CHARS)
    return text


def main():
    text = load_line()
    payload = text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(payload)

    sys.stderr.write("wrote %d chars / %d bytes\n" % (len(text), len(payload)))


if __name__ == "__main__":
    main()
