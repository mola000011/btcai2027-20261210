"""One Line for 2027: Bitcoin and AI.

The prediction splits existence from adoption, and both halves use
observable proxies. Per-call Lightning payments suit autonomous
agents that need to pay for a single inference without opening an
account, so at least three named AI API providers will accept them
from agents in production by the end of 2027. But subscriptions,
prepaid credit balances, and ordinary card payments already cover
almost all agent spend, so no provider will report more than one
million dollars a month in Lightning volume. Provider count and
reported volume can both be checked against the public record when
the year closes; no unobservable share-of-spend denominator is
needed.
"""

import os

# The entry is a single line: a falsifiable claim with a deadline,
# a named technology, a production milestone counted in named
# providers, and a hard ceiling on publicly reported volume.
# Nothing else is printed, ever. Both proxies stay observable:
# named providers can be counted, reported volume can be checked.
LINE = (
    "By end of 2027, at least three named AI API providers will "
    "accept per-call Lightning payments from agents in production, "
    "yet none will report over $1M a month in Lightning volume."
)


def main() -> None:
    # Guard the contract locally: the line must stay exactly as
    # judged, so a stray edit fails loudly instead of silently
    # changing the entry.
    assert len(LINE) == 179, f"line drifted to {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
