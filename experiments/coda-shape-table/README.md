# T-NNNN · Which measures of a coda go together?

**Many gaps go together, close neighbours most. No link between the shape of a coda and its duration passes our rule.**

*A **gap** is the time between two clicks of a **coda**, a short call. Its shape is how the gaps compare: a ratio of two, the share of one, how uneven they are.* We read every pair of measures in up to three ways:

1. **As it is.** Each day we rank the calls by both measures and correlate the ranks. Every day counts once.
2. **Beyond a model.** From that we subtract the average correlation in simulated calls.
3. **Inside a type.** The same as 2, among calls of one published type.

**Gaps.** 92 of 195 pairs passed 1 and 3, all in the same direction. 87 keep p < .01 if a place and year count once. In 5-click Pacific calls neighbours have +.61, gaps two apart +.51, three apart +.41.

**Shape.** 215 pairs of duration with a measure of shape have all readings. (80 more have none inside a type.) These passed:

| Simulated calls keep | 2, whole days | 3, inside a type | Both |
| --- | ---: | ---: | ---: |
| **A.** one common pace | 20 | 6 | 0 |
| **B.** ties that fall with distance, no pace of its own | 0 | 1 | 0 |
| **C.** one pace, and neighbours tied more closely | 11 | 5 | 2 |

(A, B and C are the first, second and third model in the plan and the files.)

**Our rule:** readings 2 and 3, against A and against C, all in one direction. **None of the 215 pairs passes.**

- Why two models: in 8 simulated tables with one pace and tied neighbours and nothing else, 3 to 8 pairs passed reading 2 against A, none against C ([output](rule.txt)).
- We added C, and wrote this rule, after we had seen the results of A and B. B often missed changes that we had put into simulated calls, and sometimes showed a link where there was none ([output](made-up.txt)). It stands here for comparison.
- Two pairs pass against C alone, both in 8-click Pacific calls: in long ones the first gap takes a larger share, and last / first gap is smaller. But C fits badly there ([fits](ties.csv)), the Plus-One clan goes the other way, and neither keeps p < .01 if a place and year count once.

**A lead, not a result.** At one number of clicks, longer calls give a larger share to the first gap than C expects: in 17 of 17 sets of one table and one number of clicks, on average +.17 ([all measures](signs.txt)). We noticed this afterwards, and the count is weaker than it looks. The sets share days and whales. Two whales with a pace and rhythm of their own already make +.10 in simulated calls, and types cut from the gaps +.12 inside a type. As it is, the direction is missing in Pacific calls of 4 and 5 clicks. It needs a rule fixed in advance, named whales and new recordings.

**Much was known.** @kviz781 found that neighbouring gaps are tied beyond the common pace ([T-2955](../../theories/current/cross-ocean-coda-adjacent-gap-corr.md)), asked whether the last gap follows the pace less ([T-2631](../../theories/current/cross-ocean-gap-elasticity.md), undecided), and warned that such links hang on the null ([T-2673](../../theories/failed/residual-profile-tempo-coupling.md)).

**This table rests on 173 studies of @kviz781,** each in [the census](census.csv) beside our cell. Our code gives their 203 main numbers within .005.

@egbred with Claude Code (Claude Opus 5.6) · #NNNN · 29 December 2026 · exploratory, on used recordings · [plan](plan.md) fixed after a first run of 82 cells and before the main run, later changes are dated · [1,009 cells](cells.csv) · a second agent of ours built it again from the plan with its own programs

## Look a pair up

```sh
python3 tools/coda-shape/lookup.py S02 "gap 2" duration
python3 tools/coda-shape/lookup.py 4895          # the pair of a pull request
```

- **There:** passes a correction for 2,102 tests (Holm). Beyond a model it must also be more than .05 away from 0.
- **Little:** does not, and the whole 95% range lies inside ±.1 (for the mean of a ratio: 5%).
- **Open:** the rest. It does not mean that there is nothing.

| Example | Table | As it is | Beyond A | Inside a type | By group, as it is |
| --- | --- | ---: | ---: | ---: | --- |
| Gap 3, gap 4 (8 clicks), the strongest in both readings | Pacific | +.82 | the same | +.82 | 4 clans, +.69 to +.89 |
| Gap 1, gap 2 (4 clicks) | Mediterranean | +.72 | the same | +.52 | 2 basins, +.67 and +.76 |
| Gap 5 / gap 4, duration (6 clicks), [#4895](https://github.com/DenisSergeevitch/whales2human/pull/4895) | Pacific | −.17 | −.22 (against C: −.13, open) | −.18, open | 7 clans, −.41 to +.04 |

## A shared sum makes a link by itself

A whale clicks every 0.2 s. With four gaps the call lasts 0.8 s and the last gap is 1/4 of it. With five gaps it lasts 1.0 s, and the last gap is 1/5. No gap changed, yet the longer call has the smaller part.

[#4465](https://github.com/DenisSergeevitch/whales2human/pull/4465) and [#4466](https://github.com/DenisSergeevitch/whales2human/pull/4466) compare the part of the first and last gap over calls of any length, and warn of this. We add how much: −.39 and −.34 in simulated calls, −.38 and −.40 in the same real ones. Seven ways to simulate give −.33 to −.48 ([output](parts.txt)).

**For the next study:**

- Divide a gap by the mean gap of its call. 1 is then an average gap, whatever the number of clicks.
- Compare with simulated calls of the same day and number of clicks that share one pace. Without a pace the comparison erred by up to .32, with it by .04.
- Look at the ties between the gaps first. With tied neighbours A erred by .13 and C by .05. With gaps that move in two pairs, A and C together still showed a link that was not there in 43 of 100 draws ([output](made-up.txt)).

## What "not supported" can mean

The rule of the studies asks for p < .01 in the main test and in four checks, one sign. Of 114 open studies that did not meet it at 19:03 UTC, 30 are *there* in our table as it is, 8 *little*, 75 *open*, and one has too few days. Of the 30, 12 had a check with too few days or units to pass, 16 a check that missed .01, and in 2 the sign turned.

We raised the link of gap 3 / gap 2 with duration by .3 in simulated tables. The rule found it in about half of the 5-click Pacific tables, in all 4-click Mediterranean ones and in none of four other sets. Our reading 2 against A found it in 100%, 20% and 0.5 to 96% ([output](rule.txt)). The two ask different things: a rise from −.22 to +.08, as in Dominica's 5-click calls, leaves little for the first to see.

## Limits

- Callers are unknown. Whales of different pace link gaps too.
- Types were cut from the gaps, clans [named from the codas](../../theories/current/clan-name-leak.md). In simulated calls without any rule, such types alone made links of up to .15 inside a type.
- For Dominica's type 5R1 all six pairs of gaps are open (−.18 to +.17).
- False finds: with one pace and nothing else, 2.8% of 1,000 simulated tables had one (2,019 of the 2,102 tests, one fixed cut-off, model means fixed). For the rule with two models this was not measured.

## Repeat it

```sh
cd experiments/coda-shape-table      # D: folder with the five files, names in tables.py. NumPy
python3 cells.py "$D" scores.json && python3 words.py scores.json cells.csv census.csv
python3 signs.py cells.csv && python3 rule.py "$D" power 2.38e-5   # also: types, family, again. The other programs say in their first lines how to run them
```
