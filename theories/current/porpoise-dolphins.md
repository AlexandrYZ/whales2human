# T-2822 · Our visitor rules do see porpoises give way to dolphins

**Yes, all four rules see it.** Off northeast Scotland bottlenose dolphins kill harbour porpoises, and porpoises are known to give way to them. We ran four rules of this project on that sea, rules that had mostly said "no" or "cannot tell" for whales. Each printed a loss: 35 to 56% fewer porpoises after dolphins than at like times without them.

**But only a loss this large.** When half of the visits are swapped for visits of nobody, the rules still find the loss in only 24 to 32 of 100 draws. Mostly they then say "undecided". A wrong "no" is rare (at most 1 in 100).

**Does our mirror in time throw a true reaction away? Open.** We feared that porpoises hear dolphins hours before our recorder does and are gone too early for our rules. Over the three hours before the first dolphin click 16% are missing, and the range includes zero (10% more to 37% fewer). By the plan this is "no early loss shown", so this sea does not test the question. Made-up tables do: a reaction that starts three hours early is nearly invisible to three of the four rules.

**This says nothing about sperm whales themselves.** It shows that the arithmetic can catch a strong reaction between two toothed whales.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2822](https://github.com/DenisSergeevitch/whales2human/pull/2822) · 25 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/f7851d3db/experiments/porpoise-dolphins/plan.md) (f7851d3db) · [score](../../experiments/porpoise-dolphins/results/score.txt) · [made-up tables](../../experiments/porpoise-dolphins/results/trials.txt) · [checks after the score](../../experiments/porpoise-dolphins/results/after.txt) · [second count](../../experiments/porpoise-dolphins/results/check.txt)

## Whose finding is what

**That porpoises give way is not our finding.** [Williamson and others (2022)](https://doi.org/10.1111/mms.12839) showed it in the same firth, in the summers of 2009 to 2011: fewer porpoises from two to three hours before dolphins are heard, fewest one hour after, back after two to three hours. The recordings used here are from 2013 and 2014, by [Graham and others (2017)](https://doi.org/10.1002/ecs2.1793), [free to use](https://zenodo.org/records/5005647) (CC0). They studied pile driving.

Ours is the test of the rules. [T-2797](https://github.com/DenisSergeevitch/whales2human/pull/2797) (open) did the same with narwhals near a ship: one of four rules saw a known loss. It found first that these rules miss animals that stop early. [T-2794](https://github.com/DenisSergeevitch/whales2human/pull/2794) (open) tried porpoises and ships and had no usable reaction.

## The data

29 click recorders on the sea floor, 233 dates, July to October, 06:00 to 18:00 only. A table lists when each species was heard. We cut time into pieces of 5 minutes and score only time without dolphin clicks, so their noise cannot hide porpoises.

## Question 1: do the rules see it?

"Missing" is the share of porpoises that did not come, against the same recorder and time of day on other days with a similar start. "Mirror" is the same count with time turned round. A minus means more than expected.

| Rule | Visits scored | Missing after | Range (95%) | Mirror | Answer of the rule |
| --- | ---: | ---: | --- | ---: | --- |
| [T-2752](https://github.com/DenisSergeevitch/whales2human/pull/2752), 15 to 135 min after | 89 | **47%** | 18 to 63% | −19% | fewer |
| [T-2769](https://github.com/DenisSergeevitch/whales2human/pull/2769), 15 to 75 min after | 246 | **56%** | 37 to 72% | −8% | fewer |
| [T-2672](../failed/killer-whale-visits.md), three hours without dolphins | 252 | **44%** | 28 to 57% | +12% | yes |
| [T-2757](https://github.com/DenisSergeevitch/whales2human/pull/2757), two hours after | 97 | **35%** | 10 to 57% | −40% | fewer, perhaps only hidden |

The plan asked for two of four. T-2752 and T-2769 ran with their constants as they are (T-2769 without its second visitor). In T-2672 the pause that ends a visit went from 12 to 3 hours, in T-2757 the window from 4 to 2 hours, because a day here has only 12 recorded hours.

**Few visits meet the rules' conditions.** T-2752 scores 89 of the 2,707 visits that last at least two pieces. Of the others, 1,467 lie too near the start or end of the recorded day, 1,075 had no porpoise in the two hours before, and 76 had too few days to compare with.

**One answer hangs on a choice.** We left out the 13 days with loud pile driving. With all days, or without all 64 days with any pile driving, T-2672 turns to "undecided": its loss (34 and 39%) is then no longer surely larger than its mirror (12 and 15%). T-2757 also turns in the second case. Then three and two of the four rules still see the loss.

### How small a loss would they see?

Real visits mixed with visits of nobody, same number scored, 200 draws ([output](../../experiments/porpoise-dolphins/results/mix.txt)). Share of draws with the answer "loss" / with "no":

| Share of real visits | T-2752 | T-2769 | T-2672 | T-2757 |
| --- | --- | --- | --- | --- |
| Three quarters | .63 / 0 | .74 / 0 | .55 / 0 | .50 / 0 |
| Half | .32 / 0 | .29 / 0 | .28 / .01 | .24 / .01 |
| A quarter | .10 / 0 | .05 / 0 | .07 / .04 | .07 / .05 |
| None | .04 / 0 | 0 / .01 | .01 / .35 | .03 / .08 |

"Seen" was to mean 80%. No rule reaches that even with three quarters. **So with 90 to 250 visits these rules catch a loss of about half, not a loss of a quarter.** Our whale pages scored 85 to 752 visits, but whales come in other patterns, so these shares cannot be carried over.

**This table was made after the score.** The [planned mixing](../../experiments/porpoise-dolphins/results/thin.txt) was faulty for three rules. It moved each visit twice, and the extra visits used up the comparison days of the real ones. It gave .03, .40, .07 and .07 at one half.

## Question 2: is a true reaction thrown away?

Here we count every arrival, 2,206 on 225 dates, whether porpoises were there before or not. The comparison has the same hour **and the same state of the tide**, since the two species may like different tides.

| Time | Missing | Range (95%) |
| --- | ---: | --- |
| 3 to 2 h before the first dolphin click | 8% | −26 to 34% |
| 2 to 1 h before | 8% | −19 to 30% |
| 1 h before | **30%** | 4 to 50% |
| 1st hour after the last click | **61%** | 49 to 72% |
| 2nd hour | **40%** | 21 to 57% |
| 3rd hour | 27% | −6 to 53% |
| **Planned: 3 h before** | 16% | −10 to 37% |
| Planned: the same hours a day earlier and later | 9% | −17 to 32% |
| **Planned: difference of the two** | 7% | −6 to 18% |
| **Planned: 2 h after** | **51%** | 38 to 63% |

- **The reaction is there.** That was the condition for question 1.
- **An early loss is not shown.** It needed a range above zero in the three hours before and more missing than a day away. Neither holds. A loss of a third is not ruled out, so this does not contradict Williamson and others. These ranges are wide, because porpoises come in bursts of days.
- **Neither safety check did harm here.** The mirror alone stopped none of the four rules. And the visits they choose show about the same loss (47, 56, 44%) as all arrivals (51%).

**Where dolphins were heard 1 to 5 km away but not here**, nothing clear is missing: −11% in the three hours before (−43 to +18%), 6% in the two hours after (−24 to +35%).

### Seen only after the score: the loss begins in the last half hour

In steps of 10 minutes, the share missing in the last hour before the first dolphin click is 20, 14, 16, 26, 37 and **63%**. In the first 10 minutes after the last click it is 83%. In the last hour, 20 points more are missing than a day away (7 to 33). So porpoises may well leave before our recorder hears dolphins, but by minutes, not hours. We picked this window after seeing the table. It needs new recordings.

### What made-up tables say

From before the score, 60 tables a row. Dolphin visits were moved to times without dolphins, and then all porpoises were taken away at half of them.

| Porpoises gone from | "Loss" printed by T-2752, T-2769, T-2672, T-2757 | Stopped by the mirror alone |
| --- | --- | --- |
| the first click | .43, .67, .53, .25 | .23, .23, .22, .23 |
| 1 h before | .18, .13, .28, .18 | .17, .23, .42, .13 |
| 3 h before | **.02, .02, .03, .18** | .08, 0, .15, .07 |
| never (nothing planted) | .03, .05, .03, .02 | .05, .02, .03, .05 |

**The main cause is not the mirror but the choice of visits.** The rules use only visits with porpoises heard just before. If porpoises had left early, those visits are never looked at. The mirror costs something too: it is a rough number and stops about a fifth of tables even when the reaction starts on time. It also earns its place. When the two species only like different tides, it stops 10 to 20% of tables that would otherwise be false alarms.

## Attempts to break it

| Suspicion | Check | Result |
| --- | --- | --- |
| Dolphin clicks taken for porpoises just before a visit | porpoise pieces within 15 min of dolphins struck out | all four still see it: 45, 55, 44, 36% |
| Different tides | tide matched or not | 51% and 46% missing after |
| Pile driving | without all such days in 2014 | 47% |
| One summer | 2013, 2014 | 40% (17 to 58), 62% (48 to 77) |
| One recorder or week | each left out | 44 to 53%, 50 to 56% |
| A slip in the program | [second program](../../experiments/porpoise-dolphins/check.py) from the plan text, same author | same counts, same losses to a tenth of a point, for the own curve, T-2752 and T-2769. Not done for T-2672 and T-2757 |

**What stays open:** something that changes within hours, such as fish, and suits one species and not the other. These recordings cannot tell that from fear. For question 1 it does not matter: the loss is in the table, and the rules find it.

## Predictions

| | Predicted | Came out |
| --- | --- | --- |
| 2 h after | 45% (30 to 60) | 51% |
| 3 h before | 25%, more than a day away | 16%, not shown to be more |
| Rules that see it | one of four | **four** |
| Stopped by the mirror alone | none or one | none |
| Loss in the chosen visits | under half of the full loss | **about the same** |
| Dolphins 1 to 5 km away | range includes 0 | yes |

## What follows for our pages

- **A "no" gains a little weight, against strong reactions only.** On a table like this one a loss of half would not have been called "no".
- **An "undecided" is not a hint of calm.** It is the usual answer when half of the visits matter.
- **A suggestion:** pages that use only visits with whales before should also show *all* visits, and the last hour before the visit in short steps. No page was changed. T-2672 gets no note, because the plan tied one to a clear answer to question 2.

## Limits

- Porpoises click almost always, flee fast and are heard within a few hundred metres. Sperm whales are heard over kilometres and dive for an hour.
- Missing can mean silent or gone.
- No nights. Encounters already under way at 06:00 are not in the table.
- How pauses were joined into one encounter is not in the main text of the paper. A later paper of the group uses 10 minutes.
- No person has checked plan, programs or page.

**Next test:** the same 10-minute steps on click recorders with nights, with the last half hour fixed in advance. If the loss begins only at the first click there, the early start is refuted.

## Replay

Inputs and the first commands are in the [plan](../../experiments/porpoise-dolphins/plan.md#commands). After the score:

```sh
python3 -I after.py DATA RULES
python3 -I mix.py DATA RULES 30 200 5
```
