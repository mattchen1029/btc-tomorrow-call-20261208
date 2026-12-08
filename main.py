#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

A small deterministic program whose output is tomorrow's BTC call:
one committed direction, one price path, one key catalyst, and one
exact invalidation level. It reads nothing from the network, the
environment, or the filesystem beyond its own constants, so every
run produces the same text.

Thesis (written 2026-12-08, BTC ~$47,100 after a violent round trip):
BTC crashed from ~$59,000 on Dec 2 to a $40,800 capitulation low on
Dec 5, then snapped back to ~$48,700 by Dec 7. That V-shape is a
short squeeze, not a bottom: leveraged longs were flushed, shorts
piled in on the way down, and the rebound is forcing them to cover.
With the FOMC meeting opening tomorrow (decision due Dec 10),
positioning squeezes hardest in the 24 hours before the event, not
after it. So the sharp call is continuation up, not a fade: momentum
plus forced covering carries BTC through the round $50,000 level
before the Fed speaks. The call dies if the market gives back the
whole rebound and closes an hour below $45,800, the Dec 7 swing low.
"""

import os
import sys

# The call, as two sentences. Direction, target, catalyst and
# invalidation are all stated; nothing is hedged.
CALL = (
    "Tomorrow BTC breaks $50,000 as short-covering from the $40,800 "
    "capitulation low accelerates into the FOMC meeting, with dip buyers "
    "defending every pullback toward $46,000. "
    "The call is dead on an hourly close below $45,800."
)

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 400 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 400


def build_call() -> str:
    """Return the entry text, enforcing the gate before writing."""
    text = " ".join(CALL.split())
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry text is %d chars, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry text is blank")
    return text


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = build_call()
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("wrote %d chars to %s" % (len(text), out_path))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
