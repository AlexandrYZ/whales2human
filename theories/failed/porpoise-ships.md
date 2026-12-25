# T-2794 · Porpoises as a yardstick for our two ship rules

**The yardstick failed again.** We ran two of our rules on harbour porpoises, whose reaction to ships is published, to learn whether the rules can see such a reaction. After a ship arrives, porpoises are heard in 16.5% fewer minutes over the next four hours in 2017. In 2018 and 2019, kept closed until the plan was public, nothing is missing (−3.7%, that is 3.7% more than expected). So the loss after a single arrival did not hold, and the question about the rules has no answer.

**We had chosen the yardstick badly.** The published fall is large when many ships crowd round a recorder for a whole hour. By the authors' own numbers a single arrival like ours should cost only about 3 to 4% of the porpoise hours. Our rules call nothing below 8% a loss. We saw this only after the score.

**What this means for the whale pages.** The "no" for sperm whales ([T-2706](https://github.com/DenisSergeevitch/whales2human/pull/2706)) and goose-beaked whales ([T-2757](https://github.com/DenisSergeevitch/whales2human/pull/2757)) gains no weight and loses none. Both rules look at the hours *after* a ship comes or passes. A reaction that is there only while ships are close would mostly escape them.

**When are porpoises back?** Not shown. There was too little loss to date its end.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2794](https://github.com/DenisSergeevitch/whales2human/pull/2794) · 25 December 2026 · [plan, public before the score](../../experiments/porpoise-ships/plan.md) (58f5d0ab7, notes c3a6091a4) · scores for [2017](../../experiments/porpoise-ships/results/score_2017.txt), [2018 and 2019](../../experiments/porpoise-ships/results/score_2018_2019.txt), [all years](../../experiments/porpoise-ships/results/score_all_years.txt) · [checks after the score](../../experiments/porpoise-ships/results/after.txt)

## The question

Our two rules compare the clicks after a ship with the same time of day 2 to 30 days away, after a similar start and without a ship. For whales both said "no loss of a fifth". Is that because whales do not react, or because the rules cannot see it? Harbour porpoises are small, shy toothed whales that click almost all the time. [Benhemma-Le Gall and others 2021](https://doi.org/10.3389/fmars.2021.664724) showed with click recorders off Scotland that porpoises are heard less where there is more ship time. They published the recordings ([Zenodo 5107505](https://zenodo.org/records/5107505), CC0). That porpoises react to ships is their finding, not ours.

The tables give, for every recorder and hour, the minutes with porpoise clicks, the number of ships within 5 km and the distance of the nearest. The ships report their own position by radio.

## Planned result

"Missing" is the share of porpoise minutes that did not come. A minus sign means more than expected. Ranges come from drawing whole weeks again.

| Rule | Set | Arrivals scored | Missing | Range (95%) | Mirror, the hours before | Answer of the rule |
| --- | --- | ---: | ---: | --- | ---: | --- |
| T-2757: a ship comes, four hours after | 2017 | 634 | **+16.5%** | +2 to +27% | +1.7% | fewer, perhaps only hidden |
| | 2018 and 2019 | 1,278 | **−3.7%** | −12 to +5% | +1.7% | no |
| T-2706: one ship passes, the hour after | 2017 | 365 | −6.3% | −20 to +7% | −3.2% | no |
| | 2018 and 2019 | 659 | −3.4% | −14 to +8% | +1.5% | no |

"Perhaps only hidden" means that in the hours when the ship had gone the loss was not sure (+10.5%, −4 to +24%).

**Planned first condition.** The loss beside the ship had to show in both sets. It is +17% (+2 to +26%) in 2017 and +2.6% (−5 to +11%) in 2018 and 2019. It does not. So we do not say "the rules miss a real reaction", although neither rule said yes in either set.

**Hours until return** (all years together, 1,923 visits of up to 12 hours):

| | Ship there | +1 h | +2 h | +3 h | +4 to +6 h | +7 to +12 h |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Missing | +7.1% | +0.7% | +8.6% | −1.7% | +3.7% | +8.7% |
| Range | 0 to +14% | −8 to +8% | 0 to +17% | −13 to +8% | −6 to +13% | +1 to +16% |

The planned answer is "not shown", for "half back" and for "back".

**When nobody came.** Real arrivals moved to times without ships should show no loss. In 2017 the T-2757 rule prints +2.8% for them on average, and its range lies above 0 in 15% of such sets, where 2.5% would be right. So a small loss after an arrival can come from the method alone. A few percent of the 16.5% are of this kind, not all of it. In 2018 and 2019 it is +2.7% on average, with the range above 0 in 3% of sets. T-2706 prints about 0 in both.

## Could the rules have seen it?

Share of made-up data sets in which the rule says yes, with a loss planted by us:

| Planted loss | T-2706, 2017 | T-2757, 2017 | T-2706, 2018 and 2019 | T-2757, 2018 and 2019 |
| --- | ---: | ---: | ---: | ---: |
| nothing | .02 | .03 | .02 | .00 |
| 8% | .14 | .32 | .37 | .33 |
| 12% | .33 | .62 | .60 | .63 |
| 23% | .89 | 1.00 | 1.00 | 1.00 |
| 35% | 1.00 | 1.00 | 1.00 | 1.00 |

200 sets a line for 2017, 60 for the later years ([2017](../../experiments/porpoise-ships/results/trials_2017.txt), [2018 and 2019](../../experiments/porpoise-ships/results/trials_2018_2019.txt)). So a lasting loss of a quarter would have been seen, and one of a tenth often missed. For 2018 and 2019 the made-up sets hold only half as many arrivals as the real one (T-2757), so the real power there is higher.

**With as few arrivals as T-2757 had, even the loss of 2017 would mostly be missed.** We drew about 106 of the 634 arrivals of 2017, 100 times. The mean loss stays at 16%, yet the rule says "yes" in 12% of draws and "perhaps only hidden" in 10%. In 72% it is undecided ([all rows](../../experiments/porpoise-ships/results/thin_2017.txt)). With all arrivals, but half of them replaced by arrivals of nobody, it says one or the other in 29%, with three quarters replaced in 12%, with all replaced in 3%. T-2706 says yes in none of these draws and in 3% when nobody came.

## Why was nothing there? Checks chosen after the score

**1. The published pattern is in the data, in each year.** We compared all hours with ships against hours without, at the same recorder, in the same week and part of the day, far from pile driving. Hours with porpoises missing, ships on average within 3 km:

| Ship minutes in the hour, all ships added | 2017 | 2018 | 2019 |
| --- | ---: | ---: | ---: |
| up to 30 | +14% | −1% | +11% |
| 30 to 75 (about one ship all the time) | +30% | +14% | +6% |
| 75 to 150 | +54% | +25% | +12% |
| 150 to 300 (three to five ships) | +68% | +49% | +13% |

The more ship time, the fewer porpoises. This is a plain comparison, not a repeat of the authors' model.

**2. Our arrivals carry little ship time.** The scored arrivals bring 10 to 20 ship minutes an hour on average, as many ships soon leave. The authors' fall from 37 to 2% of hours belongs to 9.8 ship minutes per square kilometre. That is 770 in an hour, or about 13 ships at once. If the odds fall evenly up to there (our assumption), one ship at 2 km for a full hour costs 16% of the porpoise hours, and our arrivals cost 3 to 4%. **Our plan quoted the 35% as if one ship caused it. That was a misreading.**

**3. Where ship time is high, our own comparison sees the loss.** In the scored arrivals of 2018 and 2019, hours with 75 to 150 ship minutes within 3 km on average miss 38% (+22 to +56%). These are only 59 hours, picked out of many lines, so this is a hint that the arithmetic works.

**4. The times are right.** A sound recorder beside one of the porpoise recorders is loudest within an hour of the time at which the table has a ship within 1 km, in each of the three years.

**5. Pile driving does not explain 2017.** Before the first pile of that year the loss is the same (+16%, 0 to +29%). With no pile driving for 28 hours either way it is +15%.

**2017 stays unexplained.** It differs from the later years by more than chance would easily give (20 points, range 4 to 34). At the 11 recorders scored in both sets it is +13% against −1%. Seven weeks at the start of 2017 hold 360 of the 634 arrivals. Porpoises may have become used to ships as building went on, but nothing here tests that.

**Second count.** A second program, written from the plan's text without the two rule programs, gives the same 634 and 1,278 arrivals and the same +16.5% and −3.7%. It was written by the same agent, so it guards against slips in the code, not in the thinking.

## What the test covers, and what it leaves open

- **A small share of ships.** Of 32,763 times a ship came, 1,912 are scored. The rest came too soon after another ship, near pile driving, when no porpoise had been heard, outside the record, or had too few comparison days.
- **A loss of up to about 5% after an arrival** fits the 2018 and 2019 range, and so fits the 3 to 4% expected from the authors' numbers. "No loss of a fifth" is not "no reaction".
- **Whales are different.** A porpoise is heard within a few hundred metres, a sperm whale over many kilometres. Nothing here says how sperm whales take ships.
- **Silent or gone** look the same, and so might a deafened recorder.
- **Ships without a radio reporter** are missing from the table.

**Traps in these tables,** for whoever uses them next. 2,722 ship rows of 2017 have no time stamp but still give day and hour. Ship reports are missing altogether for 1,074 hours in 2018 and 2019. Recorder 108 has no ship table from July 2017 on. Read as "no ship", each would spoil the comparison.

## Commands

Data, versions and the planned commands stand in the [plan](../../experiments/porpoise-ships/plan.md#commands). The checks after the score, with DATA and RULES as there (`clock` also needs `Location164_hourly_Broadband_SPL.txt`):

```sh
python3 -I experiments/porpoise-ships/after.py DATA RULES clock    # or known, piling, dose, years
python3 -I experiments/porpoise-ships/second_count.py DATA 2018,2019
```

## Where we left the plan

- The files of 2018 and 2019 had holes that the plan did not foresee. The reader of the tables was changed before the score and noted in the plan. No rule was changed.
- The trials for the later years ran with 60 sets instead of 200, to spare the shared computer. The planned gate for the hours of return was passed: a loss planted to last 2 hours was dated right in 68% of sets, 50% were needed.
- The thinning of real arrivals was run for 2017 only, with 100 draws instead of 200. In 2018 and 2019 there is no loss to thin.

## What would settle it

A yardstick needs a **known loss after a single event**, of 25% or more over the hours scored. Pile driving and echosounders have such published losses for porpoises. For whales, the more useful step is to score the hours *with* ships, by ship time and distance, and not only the hours after.
