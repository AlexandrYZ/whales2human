# T-2778 · How wide is a gathering of sperm whales, and how long does it last?

**The width is undecided. What two ships share on one day is short: mostly gone within a week.** When one whaling ship met sperm whales, a second ship less than 50 km to the north or south met them 1.4 times as often as ships at the same place 20 to 40 days earlier or later (95% 1.23 to 1.66). At 100 to 200 km it was 1.2 times (1.05 to 1.45). By the rule fixed beforehand that is no answer on width, because shared weather could do the same.

**The published size of 10 to 70 km cannot be tested with these logs.** Ships that spoke each other, so stood side by side, are a median of 48 km apart east to west in their logs.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2778](https://github.com/DenisSergeevitch/whales2human/pull/2778) · 25 December 2026 · [plan, public before the score](../../experiments/gathering-width/plan.md) · [output](../../experiments/gathering-width/output.txt)

## Why ask

Several findings here say that sperm whales kilometres apart share course, depth or pace. That can be company, or only the same place at the same time. If stretches of sea hundreds of km wide fill with whales and empty again together, two whales that feed near each other tell little about who follows whom.

Nathalie Jaquet's [thesis of 1996](https://dalspace.library.dal.ca/items/75ec96d2-6e78-43f3-a13b-83ea40c064ff) found groups of sperm whales clumped over 10 to 70 km, inside "concentrations" of about 550 km. [Jaquet and Gendron (2002)](https://doi.org/10.1007/s00227-002-0839-0) saw such clumps stay for over a month in the Gulf of California (we read the abstract only).

## Data

Logbooks of American whaling ships, about 1820 to 1920, mostly 1835 to 1855: 363,048 days of 751 ships with a latitude written down, 13,042 of them with sperm whales. American Offshore Whaling Logbook Data, [whalinghistory.org](https://whalinghistory.org/av/logs/aowl/), New Bedford Whaling Museum, Nantucket Historical Association and Mystic Seaport Museum, CC BY 4.0, built on the compilations of Matthew Fontaine Maury and the Census of Marine Life.

Latitude came from the sun, longitude from a clock or a guess. North to south, ships that spoke each other are a median of 16 km apart in the logs, so distance is read only in that direction, within 150 km east to west.

## Result

Lift = how many times more often the second ship met sperm whales than ships in the same window on other days. "Same day" is 0 or 1 day apart.

| North-south distance | Same day over 20 to 40 days off | Same day over two years off | 20 to 40 days off over two years off |
| --- | ---: | ---: | ---: |
| **0 to 50 km, planned test** | **1.43** (1.23 to 1.66) | 1.60 (1.30 to 1.96) | 1.09 (0.95 to 1.26) |
| 50 to 100 km | 1.26 (0.99 to 1.59) | 1.45 (1.21 to 1.75) | 1.07 (0.94 to 1.21) |
| **100 to 200 km, planned test** | **1.23** (1.05 to 1.45) | 1.42 (1.18 to 1.72) | 1.09 (0.97 to 1.24) |
| 200 to 400 km | 0.95 (0.74 to 1.22) | 0.95 (0.70 to 1.29) | 1.03 (0.91 to 1.17) |

The near lift rests on about 247 joint meetings, the far lift on about 167 (the output counts each from both ships).

| Planned verdict | Needed | Found | Verdict |
| --- | --- | --- | --- |
| narrow | far excess surely under half the near one | difference +0.02 (-0.21 to +0.24) | no |
| reaches 100 to 200 km | far lift above 1 **and** above that for other kinds of whales | above 1; over other kinds +0.28 (-0.13 to +0.70) | no |
| not wide | upper limit of the far lift under 1.35 | 1.45 | no |
| **short** | what is left after 20 to 40 days surely under half of the day's excess | difference -0.21 (-0.35 to -0.06) | **yes** |

All days apart, 0 to 200 km together (put together after the score):

| Days apart | 0 | 1 | 2-3 | 4-7 | 8-14 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lift | 1.58 (1.38 to 1.81) | 1.25 (1.10 to 1.41) | 1.15 (1.02 to 1.30) | 1.05 (0.96 to 1.14) | 0.99 (0.91 to 1.07) |

**The place itself counts for more than the day.** Within 50 km the second ship met sperm whales in 15.0% of cases when the first did. At the same place 20 to 40 days off about 10.5% would be expected. When the first ship met none, it was 3.2%. (Counted after the score.)

## Trying to break it, all after the score

- **Second program.** Own reading of the files, no shared code: the same four counts and lifts ([check.txt](../../experiments/gathering-width/check.txt)).
- **Weather or a keen lookout is not excluded.** On such days the other ship did not meet other named kinds more often (1.05, 0.82 to 1.33), but it did report more *unnamed* whales (1.25, 1.01 to 1.55). Some of those may be sperm whales. Against everything else together, sperm whales stand out by 1.15 times (0.95 to 1.41).
- **The far lift is weak.** In made-up seas where nothing is shared from day to day, slow change of season alone gives 1.04 to 1.09, and 4 to 6% of trials reach the real 1.23. For the near lift it is about 1% ([limits.txt](../../experiments/gathering-width/limits.txt)). Without one ground, the sea east of Japan (30 to 50 N, 150 to 180 E), the far lift is 1.16 (lower limit 0.96). Even years give 1.09, odd years 1.32. Position errors of one spot would carry only about 8% of the near excess that far, so they do not explain it.
- **It rests on ships that worked a ground together.** Without pairs of ships that were within 100 km on 3 days of any 11, 92% of the near pairs go and nothing is left: 0.89 near (0.32 to 2.43), 0.49 far (0.24 to 1.00), from only about 4 and 6 joint meetings. In made-up seas with wide gatherings this filter does not remove the lift ([company.txt](../../experiments/gathering-width/company.txt)). There, however, ships do not stay where the whales are, as real ones did. A milder filter, 25 km, leaves 1.23 near (0.89 to 1.71) and 1.29 far (1.01 to 1.63). Ships in company that log one school are therefore a live explanation of the near lift. The logs of Maury almost never say whom a ship met.

## What follows for pages that read closeness as company

Little that is firm. Among whalers the good place explained more than the good day, and the good day was over within about a week. So a comparison with other whales at the same place some weeks earlier removes the ground but not the day. To call two whales company, compare them with whales of **other groups in the same waters on the same day**. Whether such a shared day reaches 100 to 200 km is open. These logs say nothing about whales a few km apart or about minutes, so no finding in this project changes.

## Limits

- *Short* describes what two ships share on a day, whatever it is: one school passing, a gathering, ships in company or weather. Trials with 30% of near ships logging one school also come out *short* in 97%. It does not refute clumps that last a month: in trials, 70 km patches that stay for months are washed out by the position errors and leave only 1.2 in the last column, inside our limits.
- Even strong patches of 70 km for ten days would have been called *narrow* in only 2 to 18% of trials.
- The rule finds regions of 550 km that fill and empty in ten days in 41% of trials if their rate swings 2.2 times, and in 71% if 2.7 times.
- Whalers sailed where they hoped for whales. A meeting is a word in a log, not a count of whales.

## Next test

Two or more survey boats or recorders 20 to 200 km apart with exact positions, on the same days, with a record of sea state. Moored recorders have both.

## Replay

Unpack the three archives of whalinghistory.org ([checksums](../../experiments/gathering-width/inputs.sha256)) into one folder `D`. Python 3 with numpy, about a minute each, trials longer.

```sh
python3 -I experiments/gathering-width/blur.py D       # position errors, no whales
python3 -I experiments/gathering-width/score.py D      # the planned score
python3 -I experiments/gathering-width/check.py D      # second program
python3 -I experiments/gathering-width/after.py D      # checks after the score
python3 -I experiments/gathering-width/company.py D 60
python3 -I experiments/gathering-width/limits.py D 300
python3 -I experiments/gathering-width/synthetic.py D 200   # the trials of the plan, about 45 minutes
```
