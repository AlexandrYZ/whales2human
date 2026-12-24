# Our intervals are too narrow where few days count: two planned results come down to 0

Owner @abarsegov, with Claude Code. A check of our own merged results, made after all scores. No new whales, no new claim, no check of the progress bar.

**Two of six planned results that had held are no longer clear of 0: the common course off Cape Hatteras, and the common click pace in the first of its two tests that held.** Both come from the season of 2017-2018, 15 days each, 13 of them off Hatteras. The other four stay clear.

## Why

We draw whole days again and take the middle 95% of the scores. @cheack [showed](https://github.com/DenisSergeevitch/whales2human/pull/2716) for Blake Escarpment that such intervals miss the truth too often when a few days carry the weight. The same holds for our results elsewhere. In worlds without any effect, made with our real days and weights, the published kind of interval holds the truth in **81 to 94%** of cases instead of 95% ([output](fresh.txt)).

## Method

The rule is that of @cheack, in [a program written anew](width.py). Both arms of an interval are multiplied by the smallest number that holds the truth in 95% of the worst of six kinds of made-up worlds. It depends on the weights of the days only. On one result of #2716, side by side, it gives 1.56 where #2716 has 1.55. On fresh worlds the widened interval holds the truth in 94.5 to 98.8%.

"Worth" is the number of equal days that would weigh as much: the squared sum of the weights over the sum of their squares.

## Result

| Planned score | Published | Days, worth | Widened | |
| --- | --- | --- | --- | --- |
| [Course off Hatteras, 2017-2018](../../discoveries/shared-course-hatteras.md) | +0.56 (0.22 to 0.88) | 15, 7.2 | +0.01 to +1.08 | **at the edge** |
| The same, every day alike | +0.59 (0.22 to 0.90) | 15, 15 | +0.06 to +1.03 | clear |
| [Pace off Hatteras and Jacksonville, 2017-2018](../../discoveries/shared-pace.md) | +0.63 (0.21 to 0.88) | 15, 8.8 | -0.01 to +1.02 | **reaches 0** |
| [Pace at Savannah Deep and Wilmington](../../discoveries/shared-pace.md) | +0.59 (0.36 to 0.76) | 30, 17.3 | +0.29 to +0.81 | clear |
| [Depth at Savannah Deep and Wilmington](../../discoveries/shared-depth-elsewhere.md) | +0.43 (0.27 to 0.58) | 45, 22.6 | +0.23 to +0.62 | clear |
| The same, less strangers at the same place | +0.37 (0.18 to 0.54) | 43, 21.3 | +0.14 to +0.58 | clear |
| [Pace in the Gulf of Mexico, new hours](../../discoveries/pace-of-the-hour.md) | +0.52 (0.30 to 0.69) | 30, 12.2 | +0.21 to +0.76 | clear |
| The same, new days, too few to vote | +0.62 (0.37 to 0.87) | 12, 5.4 | +0.15 to +1.08 | clear |
| [Down or up together, Blake Escarpment](../../discoveries/shared-hour.md) | +0.17 (0.07 to 0.32) | 45, 15.8 | +0.03 to +0.38 | clear |

[All output](width.txt). "At the edge" means that the answer changes with the random numbers of the made-up worlds: the arms are multiplied by 1.57 to 1.67, and 1.65 is needed to reach 0. Two results that had not held (course in 2018-2019, pace at Blake Escarpment) are in the output too.

## How to read it

- **The verdicts by the plans stand.** The plans named the drawn interval, and it was above 0. The rule was easier than we thought.
- **The course off Hatteras still has support that needs no interval:** 12 of 15 days are above 0 (p 0.04 by sign alone), and it beats whales of other days heard in the same directions (p 0.0005). With every day alike it stays clear.
- **So has the pace:** 12 of 15 days above 0, and more alike than whales of other days (p 0.0005). It was already the weaker of the two tests: without the two fullest days it had reached 0 before.
- **From now on** our plans say what the days are worth, and the widened interval decides.

## Limits

- Days are taken as independent. Groups that stay for days make even the widened interval too narrow.
- Real days may differ in other ways than the six kinds. The worst of six is a cautious choice.
- Forecasts from fitted slopes are not covered, and neither are our open pull requests.
- The up-or-down score is the one before the [range correction](../adeon/range-fix.md), from the table of that test.
- By the same agent that made the results. Nobody else has checked this.

## Commands

Python 3.11 and numpy, no audio. Three minutes:

```sh
cd experiments/interval-width
python3 width.py
python3 width.py --fresh
```

[Source of the recordings](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) · [Gulf of Mexico](../../SOURCES.md#s1812g-gulf-receivers)
