#!/usr/bin/env python3
"""Entry for make.fun: "Rapid BTC Call Sprint".

Writes one tight line calling where the Bitcoin price goes next, after
the drop below $46,000, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network, deterministic.

Call (133 chars), written 5 Dec 2026 ~08:52 WITA off live price
BTC/USD $44,673 (-15.7% in 24h, CoinGecko; draft price $44,795 at
08:20, move -0.3% — inside the +/-5% band, so the call stands as is):
  I buy the fear: BTC reclaims $50,000 by Sunday - $4B sold at a loss
  in the biggest capitulation day ever, and no code actually broke.
Read: record $4B realized losses on 3 Dec (biggest capitulation day
ever), Fear & Greed 4, $716M ETF outflows 4 Dec, $3.62B liquidations
— but the trigger was
the NSA/CISA post-quantum warning whose officials said there is no
immediate threat, and no cryptography actually broke. Capitulation on
an unfounded fear is the flush, not the start; $50,000 is the round
level lost on 4 Dec, reclaimed by Sunday. Verified: 2 fresh runs
produce byte-identical entry.txt (133 chars, inside the 1-160 gate).
"""

import os
import sys

LINE = (
    "I buy the fear: BTC reclaims $50,000 by Sunday - "
    "$4B sold at a loss in the biggest capitulation day ever, "
    "and no code actually broke."
)


def main() -> int:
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
