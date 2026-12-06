#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single short ETH forecast for the next day to /output/entry.txt.

The forecast was written from live market data at build time (6 Dec 2026,
~09:55 UTC / 16:55 WIB, source: CoinGecko public API):
  - ETH spot: $1,400.26 (24h change +0.57%)
  - 24h range: $1,280.62 low -> $1,401.38 high
  - 48h range: $1,280.62 low -> $1,580.84 high
  - Last 6 hourly closes: $1,390.77, $1,387.00, $1,390.63, $1,400.20,
    $1,396.68, $1,401.38 (rising hourly closes reclaiming $1,400)
  - 24h ago: $1,390.54

The program runs in a sandbox with no network, so the entry is baked in
deterministically and written verbatim. Gate: 1-600 UTF-8 characters.
"""

import os

ENTRY = """ETH LONG tomorrow — target $1,450. Invalidation: an hourly close below $1,380.

ETH flushed to $1,280.62 in 24h, then reclaimed $1,400 on rising hourly closes ($1,387 → $1,390 → $1,400 → $1,401): a ~9% V-recovery off the low. That is forced short-covering meeting dip buyers where the sell-off exhausted, not drift. With $1,400 reclaimed, the next magnet is the 50% retracement of the $1,580→$1,280 drop at $1,430, and momentum carries it to $1,450. Wrong if an hourly close prints below $1,380 — that breaks the rising hourly lows and says the bounce was a dead cat, not a reclaim."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(ENTRY.strip()) <= 600, f"entry length {len(ENTRY.strip())}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
