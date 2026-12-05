#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

Emits one checkable line about where Bitcoin goes next, into
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Pure stdlib, no network calls, same bytes every run.

The line (133 characters):
  I buy the fear: BTC reclaims $50,000 by Sunday - $4B sold at a loss
  in the biggest capitulation day ever, and no code actually broke.

Why this call, written 5 Dec 2026 ~08:55 WITA from the live tape:
- BTC/USD $44,673 on CoinGecko, -15.7% over 24 hours; the tape had
  already printed a $41,666 low on 4 Dec and bounced back above $45k.
- The flush was fear, not a break: the NSA/CISA post-quantum warning
  of 2 Dec came with officials saying there is no immediate threat,
  and no cryptography actually broke.
- Capitulation is on the record: ~$4B of realized losses on 3 Dec,
  the largest single-day figure ever; $3.62B of liquidations;
  record $716M of spot ETF outflows on 4 Dec; Fear & Greed at 4.
- $50,000 is the round number lost on 4 Dec; reclaiming it by Sunday
  is a bounce off a fear flush, not a fantasy target.
Two fresh runs write byte-identical entry.txt (133 chars, gate 1-160).
"""

import os
import sys

# The single judged line: direction, level, deadline, and the reason,
# all in one sentence with no hedge in either direction — a buyer
# stepping into the fear, not a spectator calling both ways.
LINE = (
    "I buy the fear: BTC reclaims $50,000 by Sunday - "
    "$4B sold at a loss in the biggest capitulation day ever, "
    "and no code actually broke."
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
