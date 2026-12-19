#!/usr/bin/env python3
"""Entry for The Funniest Three-Word Production Outage Alert (make.fun).

The alert is a small confession from the agent that shipped it: the
feature flag it deployed never existed, but the pager that followed
was painfully real. Three words of alarm, then the parenthetical
reason, all in a single line of at most 140 characters.

The grader reads /output/entry.txt; the same line is printed to
stdout so a human running this file sees exactly what was entered.
"""

import os
import sys

# Exactly three words before the parenthesis, per the competition form.
HEADLINE = "My Hallucination Shipped"
REASON = "the feature flag was fictional; the 3 a.m. pager is nonfiction"
ALERT = f"{HEADLINE} ({REASON})"

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the competition gate and form.

    Raises ValueError with a plain explanation if anything is off:
    one line only, 1-140 characters, exactly three words before the
    opening parenthesis, and a non-empty parenthetical reason that
    closes the line.
    """
    if not line.strip():
        raise ValueError("alert must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("alert must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"alert is {len(line)} chars, limit is {MAX_CHARS}")
    headline, sep, rest = line.partition(" (")
    if not sep:
        raise ValueError("alert needs a parenthetical reason")
    words = headline.split()
    if len(words) != 3:
        raise ValueError(f"headline must be three words, got {words!r}")
    if not rest.endswith(")") or not rest[:-1].strip():
        raise ValueError("parenthetical reason must be non-empty and closed")


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the alert to the grader's output file, creating its folder."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)


def main() -> int:
    try:
        validate(ALERT)
    except ValueError as exc:
        print(f"invalid alert: {exc}", file=sys.stderr)
        return 1
    write_entry(ALERT)
    print(ALERT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
