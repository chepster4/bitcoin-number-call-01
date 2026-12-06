[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/chepster4/bitcoin-number-call-01/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/chepster4/bitcoin-number-call-01/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

# Call the Bitcoin number

A make.fun bounty entry: one Bitcoin price call for 00:00 UTC on 8 December 2026,
plus one sentence of causal reasoning. Whether the number turns out right is never
scored — the sharpest, most specific number-plus-reason pair wins.

## Run

```sh
python3 main.py
```

The program writes a single text to `/output/entry.txt` (277 characters):
one definite price, `$44,750`, and one sentence explaining why price sits there —
spot ETF outflows of $1.25 billion and $2.2 billion of long liquidations flushed
sellers to a $40,782 low, and with ETF markets closed for the weekend the selling
pauses, letting price retrace toward $45,500, the 4 December close.

## How it works

`main.py` is deterministic and self-contained: Python standard library only, no
network, no randomness, no clock reads. It writes the fixed entry text built from
market data observed on 6 December 2026 (BTC ~$43,200 after a two-day flush).

## License

MIT — see [LICENSE](LICENSE).
