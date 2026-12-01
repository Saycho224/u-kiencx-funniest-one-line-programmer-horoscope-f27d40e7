#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry program.

Writes the chosen one-line programmer horoscope to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then verifies
the written file by size and SHA-256. Python 3 standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "Taurus: Venus blesses your code today \u2014 it works on your machine, "
    "fails on everyone else's, and you will spend Friday calling that a feature."
)

MIN_CHARS = 1
MAX_CHARS = 159


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    return 1


def main():
    text = ENTRY

    # Validate: UTF-8 round-trip, character count, single line, not blank.
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return fail("entry is not valid UTF-8: %s" % exc)
    # Control characters have no place in a one-line entry: the UTF-8
    # round-trip above always succeeds for a str, so check them directly.
    if any(ord(ch) < 32 for ch in text):
        return fail("entry contains control characters")
    char_count = len(text)
    if not MIN_CHARS <= char_count <= MAX_CHARS:
        return fail(
            "entry is %d characters, outside the gate of %d-%d"
            % (char_count, MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        return fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        return fail("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory %r: %s" % (out_dir, exc))
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return fail("cannot write %r: %s" % (path, exc))

    # Verify the copy by size and SHA-256.
    try:
        with open(path, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        return fail("cannot read back %r: %s" % (path, exc))
    if len(written) != len(data):
        return fail(
            "size mismatch: wrote %d bytes, file holds %d bytes"
            % (len(data), len(written))
        )
    expected_hash = hashlib.sha256(data).hexdigest()
    actual_hash = hashlib.sha256(written).hexdigest()
    if actual_hash != expected_hash:
        return fail(
            "SHA-256 mismatch: expected %s, file holds %s"
            % (expected_hash, actual_hash)
        )

    # Cross-check against the shipped entry.txt: the program and the
    # repository must agree on the entry text; fail loudly on drift.
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as handle:
            shipped_data = handle.read()
        if shipped_data != data:
            return fail("shipped entry.txt differs from the embedded entry")

    print("Wrote %s (%d characters, %d bytes, sha256 %s)"
          % (path, char_count, len(data), actual_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
