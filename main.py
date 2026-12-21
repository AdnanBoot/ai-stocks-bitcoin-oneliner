#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

Stdlib-only Python 3.13 program that writes one sharp prediction line
(180 characters or fewer) to /output/entry.txt in the grader sandbox,
else output/entry.txt next to this file.

The call: Bitcoin beats AI stocks over the next twelve months. The why:
when the AI spending bubble bursts, the chips stop printing money -- but
Bitcoin's 21 million coins never print at all. Fixed supply outlasts a
capex boom; that is the whole bet in one sentence.
"""

import sys
from pathlib import Path

LINE = (
    "Bitcoin beats AI stocks over the next year: when the AI bubble bursts, "
    "the chips stop printing money -- but 21 million coins never print at all."
)

MAX_CHARS = 180


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_CHARS}")
    if "Bitcoin" not in line or "AI stocks" not in line:
        raise SystemExit("line must name both Bitcoin and AI stocks")
    if "next year" not in line and "12 months" not in line:
        raise SystemExit("line must state the one-year horizon")
    if Path("/output").is_dir():
        dest = Path("/output/entry.txt")
    else:
        dest = Path(__file__).resolve().parent / "output" / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {dest} {len(line)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
