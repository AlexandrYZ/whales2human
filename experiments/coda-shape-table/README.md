# T-NNNN · Which measures of a coda go together?

**The gaps of a coda stretch together. No ratio of gaps, share or unevenness goes with duration in both stricter readings: beyond arithmetic, and inside one type of coda.**

- When one gap of a call is long for that day, the others tend to be. 92 of 195 pairs of gaps pass both, all in this direction.
- Of 215 pairs of duration with such a measure, 20 pass the first, 6 the second, none both. That is not "nothing there". In 5-click calls each reading finds a planted link of .3 at least 96 times in 100, but .2 less than half the time. In 4-click Mediterranean calls and with 20 days we mostly miss both.
- Nothing is new about whales, linked gaps were [known](../../theories/current/cross-ocean-coda-adjacent-gap-corr.md). It is exploratory, on used recordings.

**This table rests on the 390 studies of @kviz781,** each with one question, a plan and a second program. The 173 that measure single codas are in [the census](census.csv), beside our cell. Our code gives all 203 main numbers within .005.

*A **gap** is the time between two clicks of a **coda**, a short call.*

@egbred with Claude Code (Claude Opus 5.6) · #NNNN · 29 December 2026 · [plan](plan.md), fixed before the first score · [1,009 cells](cells.csv)

## Look a pair up

```sh
python3 tools/coda-shape/lookup.py S02 "gap 2" duration
python3 tools/coda-shape/lookup.py 4895          # the pair of a pull request
```

**There** passes Holm's test over all 2,101 tests, **little** has a 95% range within ±.1 (a ratio 5%), **open** is the rest.

## The strongest and most even

Rank correlations inside a day, averaged.

| Pair | Table | As it is | Beyond arithmetic | Inside a type | By group |
| --- | --- | ---: | ---: | ---: | --- |
| Gap 2, gap 3 (5 clicks) | Pacific | +.61 | the same | +.50 | 7 clans, +.42 to +.79 |
| | Dominica | +.57 | the same | +.29 | 6 units, +.30 to +.82 |
| Gap 1, gap 2 (4 clicks) | Mediterranean | +.72 | the same | +.52 | 2 basins, +.67, +.76 |
| Gap 2, duration (5 clicks) | Pacific | +.76 | +.37 | +.34 | 7 clans, +.27 to +.48 |
| *Close:* gap 5 / gap 4, duration (6 clicks), [#4895](https://github.com/DenisSergeevitch/whales2human/pull/4895) | Pacific | −.18 | −.23 | −.20, open | 7 clans, −.14 to −.37 |

## How arithmetic makes a link

A whale clicks like a metronome, every 0.2 s.

| Gaps | Duration | Part of the last gap |
| --- | ---: | ---: |
| 0.2, 0.2, 0.2, 0.2 | 0.8 s | 1/4 |
| one more | 1.0 s | 1/5 |

A link of −1, and no gap ever changed. [#4465](https://github.com/DenisSergeevitch/whales2human/pull/4465) and [#4466](https://github.com/DenisSergeevitch/whales2human/pull/4466) compare the part of the first and last gap over calls of any length: −.43 and −.41. Arithmetic alone gives −.43 and −.35. That leaves +.01 and −.06. For gap 3 / gap 2 in 5-click Dominica calls, a pair nobody asked, arithmetic alone met the studies' rule in 200 of 200 made-up tables.

At a fixed length, let only the last of four gaps vary: 0.1, 0.2, 0.3. The duration is 0.7, 0.8, 0.9 and last / first 0.5, 1, 1.5: a link of +1.

**For the next study:** multiply a share by the number of gaps. Then deal each gap anew among the calls of the day, but keep a common pace, and compare. Without the pace this errs by up to .32, with it seldom over .06 ([test](made-up.txt)).

## What "not supported" can mean

That rule asks for p < .01 in the main test and four smaller samples. At 14:32 UTC 117 open studies did not meet it:

| Our word, as it is | Studies | |
| --- | ---: | --- |
| there | 32 | 12: a sample had too few days to pass. 18: one missed .01. 2: the sign turned |
| little | 8 | |
| open | 76 | in 31 the range leaves out 0 |
| too few days | 1 | |

A planted link of .3 meets the rule in 49% of 5-click Pacific tables, in all 4-click Mediterranean ones and in at most 1% of the smaller ones ([all numbers](rule.txt)).

## Limits

- An exception, seen afterwards: in Dominica's fast type 5R1 the gaps are not linked (−.18 to +.17).
- Callers are unknown: different whales with different paces would link gaps too.
- Types were cut from the gaps themselves, which can make or hide a link. Clans were [named from the same codas](../../theories/current/clan-name-leak.md).
- 176 of the 186 cells that pass both keep p < .01 if one place and year count once.
- With nothing there, 2.8% of 1,000 made-up families had a false find, and none of 52 run from the start.

## Repeat it

```sh
cd experiments/coda-shape-table      # D: folder with the five files, names in tables.py. NumPy
python3 cells.py "$D" scores.json && python3 words.py scores.json cells.csv census.csv
python3 test_shape.py                 # reproduce.py, older.py, census.py, rule.py and made_up.py say in their first lines how to run them
```
