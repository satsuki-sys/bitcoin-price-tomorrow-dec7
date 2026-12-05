#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt. The call is for the Binance BTC/USDT
daily close at 00:00 UTC on 2026-12-07 (the day after the entry
deadline).

The call: $40,750.
Bitcoin is trading near $42,400 after a ~17% flush in 24 hours.
The $42,000 level that held all week has broken, and with spot ETF
outflows and forced long liquidations still running there is no buyer
lined up to catch the next leg down before the December 7 close, so
the slide extends to the next round-number shelf at $40,750.
"""

import os

ENTRY = (
    "$40,750. Bitcoin breaks the $42,000 support after a 17% "
    "liquidation flush and keeps sliding into the December 7 close "
    "as spot ETF outflows and forced long liquidations keep sellers "
    "in control."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
