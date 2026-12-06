#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes a single Bitcoin price call for 00:00 UTC on 8 December 2026,
plus one sentence of causal reasoning, to /output/entry.txt.

Deterministic: no network, no randomness, no clock reads. The entry text
is fixed at build time from market data observed on 6 December 2026
(BTC ~$43,200 after a two-day flush: $1.25B of spot ETF outflows and
$2.2B of long liquidations, intraday low $40,782 on 5 December).
"""

import os

ENTRY = (
    "Bitcoin: $44,750 at 00:00 UTC on 8 December 2026. "
    "Spot ETF outflows of $1.25 billion and $2.2 billion of long "
    "liquidations flushed sellers to a $40,782 low, and with ETF markets "
    "closed for the weekend, selling pauses, letting price retrace toward "
    "$45,500, the 4 December close."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
