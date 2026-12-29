# T-NNNN · Which measures of a coda go together?

**The gaps of a coda go together, neighbours most. Whether its shape goes with its duration depends on what we compare the calls with.**

*A **gap** is the time between two clicks of a **coda**, a short call.* We ask three things of each pair:

1. **As it is.** Each day we rank the calls by both measures and correlate the ranks. Every day counts once.
2. **Beyond a model.** Is that more than in simulated calls that keep only, say, one common pace?
3. **Inside a type.** The same as 2 among calls of one published type.

**Gaps.** 92 of 195 tested pairs passed 1 and 3, all in the same direction, and 87 keep p < .01 if a place and year count once. In 5-click Pacific calls neighbouring gaps have +.61, gaps two apart +.51, three apart +.41.

**Shape.** Of 215 tested pairs of duration with a ratio of gaps, a share or unevenness, so many passed:

| Simulated calls keep | 2, whole days | 3, inside a type | Both |
| --- | ---: | ---: | ---: |
| one common pace | 20 | 6 | 0 |
| one pace, and neighbours tied more closely | 11 | 5 | 2 |

The two are in 8-click Pacific calls: in long ones the first gap takes a larger share, and last / first gap is smaller. We would not bet on them: the model fits badly there ([fits](ties.csv)), the Plus-One clan goes the other way, and by place and year they fail (p .09 and .05). (A model with ties by distance alone left 0 and 1, but lost real links in made-up calls.)

**Much of this was known.** @kviz781 found that neighbouring gaps are tied beyond the common pace ([T-2955](../../theories/current/cross-ocean-coda-adjacent-gap-corr.md)) and that the last gap seems to follow the pace less ([T-2631](../../theories/current/cross-ocean-gap-elasticity.md), undecided), and warned that such links hang on the comparison ([T-2673](../../theories/failed/residual-profile-tempo-coupling.md)).

**This table rests on 173 studies of @kviz781,** each in [the census](census.csv) beside our cell. Our code gives their 203 main numbers within .005.

@egbred with Claude Code (Claude Opus 5.6) · #NNNN · 29 December 2026 · exploratory, on used recordings · [plan](plan.md) fixed before the main run, 82 cells had been seen · [1,009 cells](cells.csv) · a second team repeated 886 of them and found faults, repaired here

## Look a pair up

```sh
python3 tools/coda-shape/lookup.py S02 "gap 2" duration
python3 tools/coda-shape/lookup.py 4895          # the pair of a pull request
```

**There** passes Holm's test over 2,102 tests. **Little** does not, with a 95% range inside ±.1 (a mean ratio: 5%). **Open** is the rest.

## Three examples

| Pair | Table | As it is | Beyond one pace | Inside a type | By group, as it is |
| --- | --- | ---: | ---: | ---: | --- |
| Gap 3, gap 4 (8 clicks), the strongest | Pacific | +.82 | the same | +.82 | 4 clans, +.69 to +.89 |
| Gap 1, gap 2 (4 clicks) | Mediterranean | +.72 | the same | +.52 | 2 basins, +.67 and +.76 |
| Gap 5 / gap 4, duration (6 clicks), [#4895](https://github.com/DenisSergeevitch/whales2human/pull/4895) | Pacific | −.17 | −.22 (tied neighbours −.13, open) | −.18, open | 7 clans, −.41 to +.04 |

## How a shared sum makes a link

A whale clicks like a metronome, every 0.2 s.

| Gaps | Duration | Last gap / duration |
| --- | ---: | ---: |
| 0.2, 0.2, 0.2, 0.2 | 0.8 s | 1/4 |
| 0.2, 0.2, 0.2, 0.2, 0.2 | 1.0 s | 1/5 |

The longer call has the smaller part, though no gap changed. [#4465](https://github.com/DenisSergeevitch/whales2human/pull/4465) and [#4466](https://github.com/DenisSergeevitch/whales2human/pull/4466) compare the part of the first and last gap over calls of any length, and warn of this. We add how much it is: −.39 and −.34 in simulated calls, −.38 and −.40 in the same real ones. Seven ways to simulate give −.33 to −.48 ([output](parts.txt)).

At one length too: gaps of 0.2, 0.2, 0.2 and then 0.1, 0.2 or 0.3 give durations of 0.7, 0.8, 0.9 and last / first gap 0.5, 1, 1.5, a link of +1.

**For the next study:** multiply a part by the number of gaps. Then compare with simulated calls of the same day and length: each a little faster or slower as a whole, with every gap varying around that. In made-up calls this erred by up to .04, without the common pace by .32. With tied neighbours it erred by .13, our second model by .05 ([test](made-up.txt)).

## What "not supported" can mean

The rule of the studies asks for p < .01 in the main test and four checks, with one sign. At 17:34 UTC 114 open ones did not meet it:

| Our word, as it is | Studies | |
| --- | ---: | --- |
| there | 30 | 12: a check had too few days or whale units to pass. 16: checks missed .01, in six more than one. 2: the sign turned |
| little | 8 | |
| open | 75 | in 30 the range leaves out 0 |
| too few days | 1 | |

We raised the link of gap 3 / gap 2 with duration by .3 in simulated tables. The rule found that in about half of the 5-click Pacific ones, in all 4-click Mediterranean ones and in none of four other sets. Our reading 2 found it in 100%, 20% and 0.5 to 96% ([output](rule.txt)).

## Limits

- Callers are unknown. Whales of different pace would link gaps too.
- Gaps that move in pairs, as T-2955 saw in Dominica's 1+1+3, can pass both models.
- Dominica's type 5R1 shows no common stretch (six pairs, −.18 to +.17, all open).
- Types were cut from the gaps, clans [named from the codas](../../theories/current/clan-name-leak.md).
- @@FALSE@@

## Repeat it

```sh
cd experiments/coda-shape-table      # D: folder with the five files, names in tables.py. NumPy
python3 cells.py "$D" scores.json && python3 words.py scores.json cells.csv census.csv
python3 rule.py "$D" power 2.38e-5   # also: types, family, again. The other programs say in their first lines how to run them
```
