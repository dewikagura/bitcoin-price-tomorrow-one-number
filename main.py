#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on 7 December 2026, plus one sentence of reasoning, to
/output/entry.txt.

Stdlib only, no network: the call was fixed at build time from live data
fetched on 6 December 2026 ~06:00 WIB (Binance BTC/USDT $43,091.70,
24h -6.26%, 24h range $40,832.87-$46,147.92; daily closes Dec 3 $52,853.16,
Dec 4 $45,500.00, Dec 5 $43,057.19) and that morning's news (NSA quantum
warning, $715.6M ETF outflows on Dec 3, record $4B capitulation on Dec 4,
$4.17B of leveraged liquidations, $42,000 printed twice as the Friday low
and defended, next Glassnode cost-basis cluster near $40,000).
"""

import os

ENTRY = (
    "$43,187.42 \u2014 Bitcoin holds above the $42,000 low defended on Friday "
    "after $4.17 billion of leveraged longs were wiped out, and with US ETF "
    "flows paused over the weekend no institutional flow is left to break it."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
