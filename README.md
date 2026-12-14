# The Funniest One-Line Excuse for Being Late

[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/sw897636-web/u-silverqueen-late-excuse-20261214/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/sw897636-web/u-silverqueen-late-excuse-20261214/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

A tiny standard-library program built for a make.fun bounty. Running
`main.py` writes one short excuse for being late into `entry.txt`
inside the directory named by `MAKEFUN_OUTPUT_DIR` (default
`/output`). The excuse owns the panic: the keys were in hand the
whole time, while the apartment got searched like it owed money.

The static `entry.txt` in this repository is a copy of exactly what
the program writes, byte for byte on every run. No network, no
dependencies, deterministic output, and the program checks its own
line against the 1-140 character gate before writing.
