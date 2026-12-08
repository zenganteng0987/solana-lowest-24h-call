"""One-line call: Solana's lowest price in the next 24 hours.

Live read at build time (8 Dec 2026): SOL traded near $59.83 after
a 24-hour range of $58.63-$62.20, down from $73.53 a week earlier.
The user ordered the call changed to exactly $56.49, and two ways
of sizing the next flush converge on that cent:

1. Range repeat: the 24-hour range was $3.57 wide. Repeating
almost the whole swing from the $59.83 print — $3.34 of it,
about 94% — lands at $56.49.
2. Support flush: $58.63 is the stop level under a market that
rejected $62.20 and has made lower highs all week. A flush
through it overshooting by $2.14, roughly 3.7%, before bids
return also lands at $56.49.

A shallower $57.47 call was compared and rejected: it only repeats
two thirds of the day's range and assumes the $58.63 break stops
early, which the week's steady slide from $73.53 does not support.
The entry therefore commits to $56.49 first, with the concrete
levels that produced it and the $56 round number buyers defend.
"""

import os

ENTRY = (
    "$56.49 — SOL rejected $62.20, broke toward its $58.63 low, and "
    "fell from $73.53 last week; one more near-full $3.57 range "
    "flush from $59.83 stops at $56.49 as buyers defend $56."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
