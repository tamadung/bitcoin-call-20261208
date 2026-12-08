#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight English Bitcoin outlook ending with a concrete price call
for Christmas Day 2026 to /output/entry.txt (fallback: out/entry.txt
next to this file). Gate: UTF-8 text, 1-800 characters, not only
whitespace.
"""

import os
import sys

ENTRY = (
    "Bitcoin closed 7 Dec at $46,429, down 22.6% this week, its worst since "
    "May 2021, after a $40,833 low on 5 Dec, the lowest since Jan 2024. "
    "The trigger: a 2 Dec NSA/CISA/White House statement urging an urgent "
    "shift to post-quantum algorithms, which never mentioned Bitcoin. Yet "
    "$7B liquidated in 2 days. Spot ETF flows (Farside): about -$1.8B for "
    "the week, 86% from BlackRock IBIT, after a record -$6.2B in November; "
    "cumulative inflows since Jan 2024: ~$49.5B. The 21M cap and Apr 2024 "
    "halving cut still apply. Call: $52,000 on Christmas Day 2026, range "
    "$44,000\u2013$58,000, confidence 55%. Assumes quantum fear fades, "
    "outflows exhaust near $41k\u2013$43k, and no new macro shock before "
    "25 Dec. Wrong if BTC breaks $41,000 with outflows above $500M/day, a "
    "quantum break of ECDSA, or the Fed surprises hawkish."
)


def validate(text):
    """Check the entry against the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 800:
        raise ValueError("entry length %d outside 1-800 characters" % len(text))
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if "$52,000 on Christmas Day 2026" not in text:
        raise ValueError("entry lacks the headline Christmas Day price call")
    return True


def main():
    validate(ENTRY)
    try:
        out_path = "/output/entry.txt"
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "out", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch: file differs from ENTRY"
    assert len(written) == 798, "unexpected entry length %d" % len(written)
    print("Wrote %s (%d characters)" % (out_path, len(written)))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
