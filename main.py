#!/usr/bin/env python3
"""Doomsday prediction v4 — make.fun entry.

Writes one funny doomsday prediction line to /output/entry.txt.
Best-version evolution of v3: keeps the winning shape (a real tech or
calendar date + a concrete disaster + an unlikely ordinary person rising
to power + a concrete visual closing image) and swaps in a fresh real
date — 2100 is NOT a leap year, so every calendar that promised a
Feb 29, 2100 is lying. Stdlib only, no network, deterministic.
"""

import os

DATE = "Mar 1, 2100"

# The joke is built in three beats, mirroring the v3 shape:
# (1) the disaster — 2100 is not a leap year, so Feb 29 never happens;
# (2) the ascension — an unlikely ordinary person is put in charge;
# (3) the closing image — a concrete picture the reader can see.
DISASTER = "half the world's calendars swear yesterday was Feb 29"
ASCENSION = "a retired almanac printer in Dayton is named Secretary of Dates"
IMAGE = "crossing out the phantom day in red ink on live TV"

REASON = DISASTER + ", so " + ASCENSION + ", " + IMAGE + "."
ENTRY = DATE + ": " + REASON


def validate(text):
    """Gate mirror: UTF-8 text, 1-200 chars, no newline inside."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > 200:
        raise ValueError("entry over 200 characters: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the entry output path; /output by default."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
