# T-NNNN · Which measures of a coda go together?

**The gaps of a coda go together, neighbours most. Whether its shape goes with its duration depends on what we compare the calls with.**

*A **gap** is the time between two clicks of a **coda**, a short call.* We ask each pair of measures three things:

1. **As it is.** On each day we rank the calls by both measures and correlate the ranks. Every day counts once.
2. **Beyond a model.** Is it more than in simulated calls that keep only what the model allows, such as one common pace?
3. **Inside a type.** The same as 2, among calls of one published coda type.

**Gaps.** 92 of 195 tested pairs of gaps passed 1 and 3, all in the same direction. In 5-click Pacific calls neighbouring gaps have +.61, gaps two apart +.51, three apart +.41.

**Shape.** We tested 215 pairs of duration with a ratio of gaps, a share or unevenness. How many passed:

| Simulated calls keep | 2, whole days | 3, inside a type | Both |
| --- | ---: | ---: | ---: |
| one common pace | 20 | 6 | 0 |
| one pace, and neighbours tied more closely | 11 | 5 | 2 |

The two are in 8-click Pacific calls: in long ones the first gap takes a larger share (+.26, +.36) and last / first gap is smaller (−.22, −.30). We would not bet on them. The model fits worst there: gaps far apart are tied less (.28) than it allows (.46, [fits](ties.csv)). The Plus-One clan goes the other way, and if a place and year count once, they fail (p .09 and .05).

**Much of this was known.** @kviz781 found that neighbouring gaps are tied beyond the common pace ([T-2955](../../theories/current/cross-ocean-coda-adjacent-gap-corr.md)) and that the last gap seems to follow the pace less than the others ([T-2631](../../theories/current/cross-ocean-gap-elasticity.md), undecided), and warned that such links hang on the comparison ([T-2673](../../theories/failed/residual-profile-tempo-coupling.md)). All is exploratory, on used recordings.

**This table rests on 173 of the studies of @kviz781.** Each is in [the census](census.csv) beside our cell for the same pair. Our code gives their 203 main numbers within .005.

@egbred with Claude Code (Claude Opus 5.6) · #NNNN · 29 December 2026 · [plan](plan.md), fixed before the main run, when 82 cells had been seen · [1,009 cells](cells.csv) · a second team repeated 886 cells from the plan and found a fault, repaired here

## Look a pair up

```sh
python3 tools/coda-shape/lookup.py S02 "gap 2" duration
python3 tools/coda-shape/lookup.py 4895          # the pair of a pull request
```

**There**: passes Holm's test over 2,102 tests. **Little**: not there, and the 95% range lies within ±.1 (for a mean ratio 5%). **Open**: the rest.

## Five examples

| Pair | Table | As it is | Beyond one pace | Inside a type | By group, as it is |
| --- | --- | ---: | ---: | ---: | --- |
| Gap 3, gap 4 (8 clicks), the strongest | Pacific | +.82 | the same | +.82 | 4 clans, +.69 to +.89 |
| Gap 1, gap 2 (4 clicks) | Mediterranean | +.72 | the same | +.52 | 2 basins, +.67 and +.76 |
| Gap 2, gap 3 (5 clicks) | Dominica | +.57 | the same | +.29 | 6 units, +.30 to +.82 |
| Gap 2, duration (5 clicks) | Pacific | +.76 | +.37, against independent gaps | +.34 | 7 clans, +.58 to +.88 |
| Gap 5 / gap 4, duration (6 clicks), [#4895](https://github.com/DenisSergeevitch/whales2human/pull/4895) | Pacific | −.17 | −.22. With tied neighbours −.13, open | −.18, open | 7 clans, −.41 to +.04 |

## How a shared sum makes a link

A whale clicks like a metronome, every 0.2 s.

| Gaps | Duration | Last gap / duration |
| --- | ---: | ---: |
| 0.2, 0.2, 0.2, 0.2 | 0.8 s | 1/4 |
| 0.2, 0.2, 0.2, 0.2, 0.2 | 1.0 s | 1/5 |

The longer call has the smaller part, and no gap changed. [#4465](https://github.com/DenisSergeevitch/whales2human/pull/4465) and [#4466](https://github.com/DenisSergeevitch/whales2human/pull/4466) compare the part of the first and last gap over calls of any length, and both pages warn of this. We can say how much it is: the calls that we can simulate have −.38 and −.40, the simulated ones −.39 and −.34, and between −.33 and −.48 in seven ways to simulate them ([output](parts.txt)).

It also happens at one length. The first three gaps stay 0.2, 0.2, 0.2, the last is 0.1, 0.2 or 0.3. The duration is 0.7, 0.8 or 0.9 and last / first gap 0.5, 1 or 1.5: a link of +1.

**For the next study:** multiply a part by the number of gaps. Then compare with simulated calls. Take calls of one day and one number of clicks, make each a little faster or slower as a whole, and let every gap vary around that. Without the common pace such a control was off by up to .32 in calls we made up, with it by up to .04. If neighbours are tied, one pace is off by .13 and the second model by .05 ([test](made-up.txt)).

## What "not supported" can mean

The rule of the studies asks for p < .01 in the main test and four checks, all with the same sign. At 17:34 UTC, 114 open ones did not meet it:

| Our word, as it is | Studies | |
| --- | ---: | --- |
| there | 30 | 12: a check had too few days or whale units to pass. 16: a check missed .01, in six more than one. 2: the sign turned |
| little | 8 | |
| open | 75 | in 30 the range leaves out 0 |
| too few days | 1 | |

@@POWER@@

## Limits

- Callers are unknown. Different whales with different paces would link gaps too.
- No model fits all: gaps that move in two pairs, as in Dominica's 1+1+3 (T-2955), can pass both.
- We see no common stretch in Dominica's fast type 5R1 (six pairs of gaps, −.18 to +.17, all open).
- Types were cut from the gaps themselves, which can make or hide a link. Clans were [named from the same codas](../../theories/current/clan-name-leak.md).
- Of the 92 pairs of gaps, 87 keep p < .01 in both readings if a place and year count once.
- @@FALSE@@

## Repeat it

```sh
cd experiments/coda-shape-table      # D: folder with the five files, names in tables.py. NumPy
python3 cells.py "$D" scores.json && python3 words.py scores.json cells.csv census.csv
python3 rule.py "$D" power 2.38e-5   # also: types, family, again. The other programs say in their first lines how to run them
```
