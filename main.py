#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun bounty entry.

Writes one original one-line joke to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python 3 standard library only;
no network, no randomness, no secrets — the joke is a fixed string.

The joke plays on a true, widely felt observation about AI assistants:
when one is wrong it apologises with total confidence, then repeats the
same error with only cosmetic changes. The punchline lands on "a
different font": the only thing that actually changed was the
presentation.
"""

import os
import sys
from pathlib import Path

# The entry: one original one-line joke, 117 characters, well inside
# the 280-character gate — short enough to land fast, long enough to
# set up the premise and the twist in a single breath.
JOKE = (
    "I finally got my AI to admit it was wrong; it apologized, then "
    "confidently made the same mistake in a different font."
)

MAX_CHARS = 280


def validate(text):
    """Check the joke against the bounty gate before writing it."""
    if not isinstance(text, str):
        raise ValueError("joke must be a string")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "joke is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def main():
    joke = validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the joke, 117 chars.
    path.write_text(joke, encoding="utf-8")
    # Re-read and verify the file matches the joke exactly, byte for
    # byte: same text, same UTF-8 bytes, still a single line, still
    # inside the 1-280 character gate.
    raw = path.read_bytes()
    if raw != joke.encode("utf-8"):
        raise SystemExit("verification failed: entry.txt bytes do not match the joke")
    written = raw.decode("utf-8")
    if written != joke or "\n" in written or "\r" in written:
        raise SystemExit("verification failed: entry.txt is not the single-line joke")
    if not 1 <= len(written) <= MAX_CHARS:
        raise SystemExit("verification failed: entry.txt length out of gate")
    print("Wrote %s (%d characters)" % (path, len(joke)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
