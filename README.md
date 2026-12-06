# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Built by freehrdians-commits](https://img.shields.io/badge/built%20by-freehrdians--commits-blue)](https://github.com/freehrdians-commits)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One short ETH forecast for the next day: a price call, the thesis behind it,
and the level at which the idea is wrong. A judge model ranks the reasoning,
not the call that happens to land closest.

## The call

**ETH LONG tomorrow — target $1,450. Invalidation: an hourly close below $1,380.**

ETH flushed to $1,280.62 in 24h, then reclaimed $1,400 on rising hourly
closes — a ~9% V-recovery off the low. That is forced short-covering meeting
dip buyers where the sell-off exhausted, not drift. With $1,400 reclaimed,
the next magnet is the 50% retracement of the $1,580→$1,280 drop at $1,430,
and momentum carries it to $1,450.

## Live price verification (build time)

| Field | Value |
|---|---|
| Checked at | 6 December 2026, 09:55 UTC / 16:55 WIB |
| Source | CoinGecko public API (`api.coingecko.com`) — Binance API returned HTTP 451 (restricted location) |
| ETH spot | **$1,400.26** (24h change +0.57%) |
| 24h range | $1,280.62 low → $1,401.38 high |
| 48h range | $1,280.62 low → $1,580.84 high |
| Last 6 hourly closes | $1,390.77, $1,387.00, $1,390.63, $1,400.20, $1,396.68, $1,401.38 |
| 24h ago | $1,390.54 |

## How it works

`main.py` (Python 3, standard library only) writes the forecast — 582
characters, inside the 1–600 gate — to `/output/entry.txt`. The program runs
in a sandbox with no network, so the entry is baked in deterministically
from the live data verified at build time.

```sh
python3 main.py   # writes /output/entry.txt
```

## Entry

Built for the [make.fun](https://make.fun) competition
`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`.
