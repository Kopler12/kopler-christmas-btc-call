#!/usr/bin/env python3
"""Christmas Day Bitcoin Call.

Writes a short, evidence-based Bitcoin outlook ending in one price
call for Christmas Day 2026 to /output/entry.txt (or $ENTRY_OUTPUT
when set, for local testing).
"""
import os

# My anchor is the spot print itself: on 7 December three separate
# exchanges quoted BTC within a few hundred dollars of $46,600, so the
# call is built from there rather than from any round-number narrative.
# What moves the next eighteen days, in my reading, is whether the ETF
# bid keeps absorbing the thin post-halving supply into a holiday book.
TEXT = (
    "Bitcoin trades near $46,600 on 7 December 2026, and the run "
    "to Christmas hinges on flows, not stories. US spot ETFs are the "
    "marginal buyer: steady daily inflows meet post-halving issuance of "
    "only about 450 new BTC a day (3.125 per block since April 2024), "
    "while exchange balances sit near multi-year lows, leaving little "
    "sell-side inventory. Funding rates are neutral, so leverage is not "
    "crowded in either direction. Holiday order books are thin, so "
    "whichever way flows lean into 25 December gets amplified, not "
    "absorbed. The risk is macro: a hawkish Fed "
    "surprise or a flip to persistent ETF outflows breaks the bid. "
    "My call: BTC closes Christmas Day 2026 at $49,500, range "
    "$44,000-$54,000, confidence 55%. I am wrong if ETFs post five "
    "straight outflow days or BTC closes a day below $44,000."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
