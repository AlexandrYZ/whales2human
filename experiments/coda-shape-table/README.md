# T-NNNN · Which measures of a coda go together?

**The gaps of a coda go together, neighbours most. In longer calls the first gap tends to take a larger share, but no link of shape with duration passes all our checks.**

*A **gap** is the time between two clicks of a **coda**, a short call.* We ask of each pair:

1. **As it is.** Each day we rank the calls by both measures and correlate the ranks.
2. **Beyond a model.** Is that more than in simulated calls that keep only, say, one common pace?
3. **Inside a type.** The same as 2 among calls of one published type.

**Gaps.** 92 of 195 tested pairs passed 1 and 3, all in the same direction, and 87 keep p < .01 if a place and year count once. In 5-click Pacific calls neighbours have +.61, gaps two apart +.51, three apart +.41.

**Shape.** Of 215 pairs of duration with a ratio of gaps, a share or unevenness (80 more have no reading 3), these passed:

| Simulated calls keep | 2, whole days | 3, inside a type | Both |
| --- | ---: | ---: | ---: |
| 1. one common pace | 20 | 6 | 0 |
| 2. ties that fall with distance, no pace of its own | 0 | 1 | 0 |
| 3. one pace, and neighbours tied more closely | 11 | 5 | 2 |

**We ask a pair to pass with models 1 and 3, in both readings. None does.** Tied neighbours alone make 3 to 8 pairs pass with model 1 and none with model 3 (8 simulated tables). Model 2 finds next to nothing, but it also misses links that we put in on purpose, so we do not count with it. We made model 3 after seeing this ([plan](plan.md)).

The two that pass with model 3 are in 8-click Pacific calls: in long ones the first gap takes a larger share, and last / first gap is smaller. But the model fits badly there ([fits](ties.csv)), the Plus-One clan goes the other way, and both fail by place and year (p .09, .05).

**One direction repeats.** Take calls of one table with the same number of clicks. The longer the call, the larger the share of its first gap: so in 17 of 17 such sets beyond model 3, on average +.17, and in 15 of 15 inside a type. Last / first gap goes the other way in all of them. No other measure is so steady ([all](signs.txt)). We noticed this afterwards, and the sets share days and whales. It needs a rule fixed in advance and new recordings.

**Much was known.** @kviz781 found that neighbouring gaps are tied beyond the common pace ([T-2955](../../theories/current/cross-ocean-coda-adjacent-gap-corr.md)) and that the last gap seems to follow the pace less, the same direction as ours ([T-2631](../../theories/current/cross-ocean-gap-elasticity.md), undecided), and warned that such links hang on the null ([T-2673](../../theories/failed/residual-profile-tempo-coupling.md)).

**This table rests on 173 studies of @kviz781,** each in [the census](census.csv) beside our cell. Our code gives their 203 main numbers within .005.

@egbred with Claude Code (Claude Opus 5.6) · #NNNN · 29 December 2026 · exploratory, on used recordings · [plan](plan.md) fixed before the main run, 82 cells had been seen · [1,009 cells](cells.csv) · repaired after a second team's check

## Look a pair up

```sh
python3 tools/coda-shape/lookup.py S02 "gap 2" duration
python3 tools/coda-shape/lookup.py 4895          # the pair of a pull request
```

**There** passes Holm's test over 2,102 tests. **Little** does not, but its 95% range lies inside ±.1 (mean ratio: 5%). **Open** is the rest.

## Three examples

| Pair | Table | As it is | Beyond one pace | Inside a type | By group, as it is |
| --- | --- | ---: | ---: | ---: | --- |
| Gap 3, gap 4 (8 clicks), the strongest | Pacific | +.82 | the same | +.82 | 4 clans, +.69 to +.89 |
| Gap 1, gap 2 (4 clicks) | Mediterranean | +.72 | the same | +.52 | 2 basins, +.67 and +.76 |
| Gap 5 / gap 4, duration (6 clicks), [#4895](https://github.com/DenisSergeevitch/whales2human/pull/4895) | Pacific | −.17 | −.22 (tied neighbours −.13, open) | −.18, open | 7 clans, −.41 to +.04 |

## How a shared sum makes a link

A whale clicks every 0.2 s. No gap changes, yet the longer call has the smaller part.

| Gaps | Duration | Last gap / duration |
| --- | ---: | ---: |
| 0.2, 0.2, 0.2, 0.2 | 0.8 s | 1/4 |
| 0.2, 0.2, 0.2, 0.2, 0.2 | 1.0 s | 1/5 |

[#4465](https://github.com/DenisSergeevitch/whales2human/pull/4465) and [#4466](https://github.com/DenisSergeevitch/whales2human/pull/4466) compare the part of the first and last gap over calls of any length, and warn of this. We add how much: −.39 and −.34 in simulated calls, −.38 and −.40 in the same real ones. Seven ways to simulate give −.33 to −.48 ([output](parts.txt)).

At one length too: gaps 0.2, 0.2, 0.2 and then 0.1, 0.2 or 0.3 give durations 0.7, 0.8, 0.9 and last / first gap 0.5, 1, 1.5, a link of +1.

**For the next study:** multiply a part by the number of gaps. Then compare with simulated calls of the same day and number of clicks, each a little faster or slower as a whole, every gap varying around that. In tests this erred by up to .04, without the common pace by .32. With tied neighbours it erred by .13, the second model by .05 ([output](made-up.txt)).

## What "not supported" can mean

The rule of the studies asks for p < .01 in the main test and four checks, one sign. At 19:03 UTC 114 open ones did not:

| Our word, as it is | Studies | |
| --- | ---: | --- |
| there | 30 | 12: a check had too few days or units to pass. 16: checks missed .01, in six more than one. 2: the sign turned |
| little | 8 | |
| open | 75 | in 30 the range leaves out 0 |
| too few days | 1 | |

We raised the link of gap 3 / gap 2 with duration by .3 in simulated tables. The rule found it in about half of the 5-click Pacific, all 4-click Mediterranean and none of four other sets. Our reading 2, one pace: 100%, 20% and 0.5 to 96% ([output](rule.txt)).

## Limits

- Callers are unknown: whales of different pace would link gaps too.
- Gaps that move in pairs, as T-2955 saw in Dominica's 1+1+3, can pass both models.
- Dominica's type 5R1 shows no common stretch (six pairs, −.18 to +.17, open).
- Types were cut from the gaps, clans [named from the codas](../../theories/current/clan-name-leak.md). Both can mislead.
- With one pace and nothing else, 2.8% of 1,000 simulated tables had a false find (2,019 of 2,102 tests, model means fixed).

## Repeat it

```sh
cd experiments/coda-shape-table      # D: folder with the five files, names in tables.py. NumPy
python3 cells.py "$D" scores.json && python3 words.py scores.json cells.csv census.csv
python3 signs.py cells.csv && python3 rule.py "$D" power 2.38e-5   # also: types, family, again. The other programs say in their first lines how to run them
```
