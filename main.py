"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin outlook (615 chars) to /output/entry.txt.
Deterministic: the entry text is a constant string. No network, no clock,
no randomness, no file reads.
"""

import os

ENTRY_TEXT = (
    "Call: $53,600 on Dec 25, 2026, range $50,000-$57,000, 55% confidence. "
    "Bitcoin trades near $47,000 after falling from a Dec 4 high of $53,637 "
    "to a weekend low of $40,953, a $12,684 drop, then bouncing 15%. "
    "The drop was driven by record US spot ETF outflows: $6.2 billion in "
    "November and $1.375 billion in Dec 1-4, with about 40% from hedge funds "
    "unwinding basis trades, a finite unwind. Fear and Greed reads 6-9, "
    "extreme fear, and $2.17 billion of liquidations already cleared on "
    "Dec 3-4. A full retrace of the $12,684 fall returns BTC to $53,637. "
    "Wrong if the $40,953 low breaks or the Dec 9 Fed decision turns hawkish."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
