# Taurus Calls It a Feature

[![make.fun · u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Saycho224/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Saycho224/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

A one-line horoscope for a programmer, entered in the [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty on make.fun.

## The entry

> Taurus: Venus blesses your code today — it works on your machine, fails on everyone else's, and you will spend Friday calling that a feature.

## Angle

Taurus is one of the least-used signs in the field, and the "works on my machine" classic had not appeared in any entry at all. The line keeps a real horoscope voice — Venus blesses your code today — then turns the familiar bug into a forecast: by Friday the bug is no longer a bug, it is a feature. The joke lands on a truth every working developer recognises, without leaning on deploy, on-call, or any other overused field material.

## How it works

`main.py` (Python 3, standard library only) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), validates it first (UTF-8, 1–159 characters, a single line, not only whitespace), then verifies the written file by size and SHA-256 and fails loudly on any mismatch. The entry is 141 characters.

Run it:

```sh
python3 main.py
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
