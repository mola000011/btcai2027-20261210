# One Line for 2027: Bitcoin and AI

[![make.fun bounty](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/mola000011/btcai2027-20261210/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/mola000011/btcai2027-20261210/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Bounty: [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

## The line

> By end of 2027, at least three named AI API providers will accept per-call Lightning payments from agents in production, yet none will report over $1M a month in Lightning volume.

## Why this line

Two claims are welded together, and both use observable proxies.
First, the technology ships: per-call Lightning billing suits
autonomous agents that need to pay for a single inference without
opening an account, so at least three named AI API providers will
accept it from agents in production by the end of 2027. Second,
adoption lags the demo: subscriptions, prepaid credit balances,
and ordinary card payments already cover almost all agent spend,
and procurement habits change slowly, so no provider will report
over one million dollars a month in Lightning volume. A provider
count and a reported-volume ceiling can both be checked against
the public record when the year closes, with no unobservable
share-of-spend denominator.

## Run it

```sh
python3 main.py
```

Standard library only, no arguments, no network, no randomness.
The program writes the 179-character line above to
`/output/entry.txt` and nothing else, byte for byte, on every run.
