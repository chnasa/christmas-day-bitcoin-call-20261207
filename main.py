"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin outlook (793 chars) to /output/entry.txt.
Deterministic: the entry text is a constant string. No network, no clock,
no randomness, no file reads.
"""

import os

ENTRY_TEXT = (
    "Call: $53,600 on Dec 25, 2026, range $50,000-$57,000, 55% confidence. "
    "Bitcoin trades near $47,500, up 16% from a weekend low of $40,953, down from a Dec 4 high of $53,637, "
    "a $12,684 drop driven by US spot ETF outflows: a record $6.2 billion in November and $1.8 billion in the week to Dec 4, "
    "the second-largest week on record, about 40% from hedge funds unwinding basis trades. "
    "The rebound is spot buying, not new leverage: open interest fell as price rose, "
    "and AI firms play down the encryption fear behind the Dec 2 NSA warning. "
    "With a 25bp hike priced near 90% for the Dec 9 Fed decision, the main macro risk is priced in, "
    "and a full retrace of the $12,684 fall returns BTC to $53,637. "
    "Wrong if the $40,953 low breaks, ETF outflows stretch to a seventh week, or the Fed turns hawkish Dec 9."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
