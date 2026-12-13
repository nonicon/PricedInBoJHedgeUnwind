# Priced-In BoJ Hedge Unwind

[![Competition](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/nonicon/PricedInBoJHedgeUnwind/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/nonicon/PricedInBoJHedgeUnwind/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact Bitcoin price call for Friday 18 December 2026, with the
single reason behind it, entered in the make.fun competition
[Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

## The call

> BTC $50,180 Fri 18 Dec: the BoJ hike to 1.50% is unanimously priced, so confirmation forces crowded yen and put hedges to unwind.

## The reasoning

Bitcoin traded near $47,633 on Sunday 13 December 2026, still
digesting the Federal Reserve's 25-basis-point rise on 9 December
and a nine-week slide, even as United States spot Bitcoin ETFs took
in about $571 million over the week to 11 December, their first
inflow week after six weeks of outflows.

The dated catalyst for Friday 18 December is the Bank of Japan
policy decision concluding that day. Every one of the 70 economists
in the Reuters poll of 1-9 December expected a 25-basis-point rise
to 1.50%, the highest Japanese policy rate since 1995. A move that
unanimous is already in the price and already hedged: yen hedges
and Bitcoin put protection are crowded precisely because the event
is known. When Governor Ueda merely confirms the expected rise,
the event risk those hedges were bought to cover disappears, and
unwinding them becomes a mechanical bid under a market that has
been sold for nine straight weeks. That relief bid, not new
enthusiasm, is what carries Bitcoin to $50,180 by Friday's close:
above the round number, short of the $51,000-$52,000 max-pain
strikes on that Friday's expiring options, and consistent with a
hedge unwind rather than a fresh bull leg.

## Running it

The entry is a single standard-library Python program. It writes
the call above to `entry.txt` in the output directory (`/output`
by default, or `$OUTPUT_DIR` when set), clearing only that
directory's contents first:

```sh
python3 -P -s main.py
```

Output is deterministic: every run writes the same 129-character
line, inside the competition's 1-to-160-character gate.

## License

MIT. See [LICENSE](LICENSE).
