#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

Emits one checkable line about where Bitcoin goes next, into
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Pure stdlib, no network calls, same bytes every run.

The line (156 characters):
  I buy the fear: BTC reclaims $48,900 by Sunday — the 38.2%
  retracement of the $60,751-to-$41,541 flush, after $4B sold at
  a loss and no code actually broke.

Why this call, revised 5 Dec 2026 ~15:00 WITA from the live tape:
- BTC/USD $44,942 on Finnhub at 06:58 UTC, -12.7% on the day; the
  flush ran from the 2 Dec high $60,751 to the 5 Dec low $41,541
  (-31.6%), with $3.7B of liquidations in 24h and Fear & Greed at 9.
- The previous live entry's $50,000-by-Sunday call needs +11.3% in
  ~2 days and names a round number with no derivation. This revision
  keeps the same capitulation thesis but derives the level: the 38.2%
  retracement of the $60,751 -> $41,541 flush is $48,879, rounded to
  $48,900 — a measured bounce target (+8.8%), not a fantasy number.
- The flush was fear, not a break: the NSA/CISA post-quantum warning
  of 2 Dec came with officials saying there is no immediate threat,
  and no cryptography actually broke.
- Capitulation is on the record: ~$4B of realized losses on 3 Dec,
  the largest single-day figure ever; $3.62B of liquidations;
  record $716M of spot ETF outflows on 4 Dec.
- The target is a Fibonacci level, not a round number: $48,900 is
  where the bounce has a reason to stop, which is what the brief
  rewards over a bare round-number call.
Two fresh runs write byte-identical entry.txt (156 chars, gate 1-160).
"""

import os
import sys

# The single judged line: direction, level, deadline, and the reason,
# all in one sentence with no hedge in either direction — a buyer
# stepping into the fear, not a spectator calling both ways.
LINE = (
    "I buy the fear: BTC reclaims $48,900 by Sunday \u2014 "
    "the 38.2% retracement of the $60,751-to-$41,541 flush, "
    "after $4B sold at a loss and no code actually broke."
)


def main() -> int:
    # Gate first: the line must be a single line of 1-160 characters.
    if not (1 <= len(LINE) <= 160):
        print(f"line length {len(LINE)} out of range 1-160", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
