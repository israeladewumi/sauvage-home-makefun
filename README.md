# Sauvage at Home: One DIY Recipe

[![Bounty](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounties/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![Rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/israeladewumi/sauvage-home-makefun/rank.svg)](https://make.fun/bounties/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![Reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/israeladewumi/sauvage-home-makefun/reward.svg)](https://make.fun/bounties/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

## What

One short DIY recipe recreating the Dior Sauvage scent at home from its
public notes, written to `/output/entry.txt` (UTF-8, 1-1000 characters).
It is an original inspired-by formula, not the commercial formula.

## Why

- **Note architecture:** Calabrian bergamot FCF top (34 drops);
  lavender, Sichuan pepper and star anise heart (24+6+2=32 drops);
  ambroxan and vanillin base (26+8=34 drops). Balance 34/32/34.
- **Measurable proportions:** 100 drops of concentrate at
  20 drops ~ 1 ml gives ~5.0 ml; every material is in drops.
- **Dilution:** 5 ml concentrate + 25 ml perfumer's alcohol = 30 ml
  at 16.7% (parfum strength).
- **Process:** base, then heart, then top; 48h concentrate rest;
  3-week dark maceration with a shake schedule; optional chill/filter.
- **Safety first:** 24h patch test, flammable-alcohol handling,
  ventilation, bergamot FCF to avoid sun-sensitivity, dark/cool storage.

## Run

```bash
python3 main.py            # writes /output/entry.txt
ENTRY_OUT=/tmp/out.txt python3 main.py   # writes to a chosen path
```

The program asserts the drop arithmetic (34+32+34=100), the
20-drops-per-ml conversion, the 5+25=30 ml dilution at 16.7%,
the 1-1000 character gate, plain-ASCII output (so character and
byte counts agree), and the presence of every required note and
safety phrase, then writes the entry.
