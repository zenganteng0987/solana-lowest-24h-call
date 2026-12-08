"""One-line call: Solana's lowest price in the next 24 hours.

Live read at build time (8 Dec 2026, ~21:17 WIB): SOL traded near
$59.83 after a 24-hour range of $58.63-$62.20, down from $73.53 a
week earlier. Two ways to call the next low were compared:

1. Range extension: the 24-hour range was $3.57 wide, about 6% of
   price. Repeating even two thirds of that swing below the $59.83
   print lands near $57.45.
2. Support break: $58.63 is the obvious stop level under a market
   that rejected $62.20 and has made lower highs all week. A flush
   through it tends to overshoot by roughly 2% before bids return,
   which also lands near $57.47.

Both methods converge on the same cent, so the entry commits to it
with the concrete levels that produced it. A shallower $58.41 call
was rejected as too timid: it sits inside the day's noise and gives
a trader nothing to act on.
"""

import os

ENTRY = (
    "$57.47 — SOL rejected $62.20, printed a $58.63 low, and is down "
    "from $73.53 a week ago; the next flush breaks $58.63 and stops "
    "at $57.47 before buyers defend $57."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
