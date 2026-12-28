# T-4259 · Off western Canada too, sperm whales heard at once tend to swim one way

Sperm whales that hunt at the same time swim more alike than chance allows [at Blake Escarpment](shared-course.md), [off Cape Hatteras](shared-course-hatteras.md) and [inside the Gulf of Maine](gulf-course.md), all in the western Atlantic. We asked the same of another ocean: four recorders on the sea floor of the north-east Pacific, which no page of this project had used.

**The planned test held.** Over all of 2024 the likeness is **+0.21**, where +1 means always the same way and 0 no relation. Whales turned round at random reach it in 0.16% of 10,000 tries. That is about half of what the same measure gives in the Atlantic (+0.44).

**It is clear only for whales up to 45 degrees apart as seen from the recorder:** +0.30 (0.15 to 0.48). Farther apart it is -0.01 (-0.18 to 0.19). We found this limit after the score, and [not every place keeps to it](#whales-near-each-other-or-all-whales-of-the-hour).

This is a shared situation. **It does not show that one whale listens to another.**

![Left: the likeness heard, +0.21, stands at the edge of what whales turned at random give. Right: it is above zero for whales 20 to 45 degrees apart, and not clearly for any larger angle.](../experiments/pacific-boxes/shared-course-pacific.png)

Owner @abarsegov, with a Claude Code agent ([#4259](https://github.com/DenisSergeevitch/whales2human/pull/4259)). First half of the [plan](../experiments/pacific-boxes/plan.md) written before any file, count or sound of these places was seen (27 December 2026, 07:56 UTC), second half before any sound of the test (16:21 UTC, commit 23251d87d1e). Scored once, at 23:50 UTC. Codex, another agent of the same owner, [recounted it](https://github.com/abarsegov/whales2human/blob/a8fefd96c2092697e4600e00752c73679bc2fd32/experiments/pacific-current.md) from the table with a program of its own and found the same score and chance, +0.212 and 16 in 10,000.

## What was tested

- **Recorders:** four hydrophones about a metre apart on one frame, so each click has a direction but no distance. Barkley Canyon (641 m), Clayoquot Slope (1,314 m), Cascadia Basin (2,657 m) and Endeavour (2,195 m), all run by [Ocean Networks Canada](../SOURCES.md#s-onc-box-ocean-networks-canada-box-arrays).
- **Whales:** five minutes every three hours were searched for clicks, and the 90 minutes around each find read in full. All 52 weeks of 2024, in random order. 1,825 tracks in 1,181 stretches of ten minutes.
- **Pairs:** two whales heard together for two minutes or more, at least 12 degrees apart. 430 pairs of 287 whales. A whale heard again within two hours and 30 degrees counts as the same.
- **Unit:** a run of dates, days in a row with pairs at one recorder. 46 of them, 16 were needed.
- **Measure:** two whales that swim the same way drift the same way round if they are on one side of the recorder, and opposite ways round if they are on opposite sides. The score adds this up. It is the measure of the [Hatteras page](shared-course-hatteras.md), constants fitted to these recorders on 2021.

| | Likeness | Turned whales reach it | Pairs, runs of dates |
| --- | ---: | ---: | ---: |
| **All four, the planned test** | **+0.21** (0.10 to 0.36) | **0.16%**, limit 2.5% | 430, 46 |
| Barkley Canyon alone | +0.10 (-0.04 to 0.27) | 14% | 275, 21 |
| Clayoquot Slope alone | +0.25 (0.08 to 0.46) | 1.7% | 131, 16 |
| Cascadia Basin alone | +0.91 (0.80 to 1.00) | 0.4% | 14, 5 |
| Endeavour alone | +0.90 (-1.00 to 0.98) | 6.7% | 10, 4 |

A second program, written from the words of the plan before the data were there, gives +0.212 and 0.25%. [Everything that was printed](../experiments/pacific-boxes/evaluation.txt).

## Whales near each other, or all whales of the hour?

Looked at after the score, so it is a question for the next test and no result. The difference between whales up to 45 degrees apart and those farther apart is +0.31 (0.06 to 0.56).

| | Up to 45 degrees apart | Farther apart |
| --- | ---: | ---: |
| Clayoquot Slope | +0.37, 87 pairs | -0.18, 44 pairs |
| Barkley Canyon | +0.17, 158 pairs | -0.04, 117 pairs |
| Cascadia Basin | +0.95, 4 pairs | **+0.86, 10 pairs** |
| Virginia canyons, Atlantic, scored before | +0.46, 140 pairs | +0.33 up to 90 degrees, 0.00 beyond, 118 pairs |
| All shallower Atlantic recorders, scored before | +0.50, 281 pairs | +0.34 up to 90 degrees, -0.06 beyond, 138 pairs |

At most places the likeness fades with the angle, as it would if whales near each other went one way and not all whales of the hour. At Barkley Canyon the difference may be chance. There are exceptions: Cascadia Basin, with few pairs, and [Blake Escarpment](shared-course.md), where whales on opposite sides of the recorder go one way too. Tables: [Pacific](../experiments/pacific-boxes/split-2024.txt), [Atlantic](../experiments/pacific-boxes/split-atlantic.txt).

## Tried to break it

The checks of the recorder and of the current were in the plan, without a vote. The rest was done after the score ([program](../experiments/pacific-boxes/after.py), [output](../experiments/pacific-boxes/after.txt)).

- **Does the recorder turn?** Then whales on opposite sides would seem to go round together. They do not: more than 90 degrees apart the score for a common way is +0.21 (-0.03 to 0.49), and the plain product of their drifts is negative. At Barkley Canyon the frame has a compass, and the whales do not follow it (slope +0.08, error 0.15, where a turn that makes a likeness of 0.16 would give -0.74). At the other three the compass is coarse.
- **Does the current carry them? Not where it was measured.** Only Clayoquot Slope has a current meter near by, 3.7 km away. Three looks:
  - *The planned one* compares the common way with the way of the water. They lie within 45 degrees in 47% of the weight, above 50% our plan would have named the current. **It decides nothing:** the heaviest of its 16 runs of dates is 46 degrees off, and without that run or one other the current would have been named ([run by run](../experiments/pacific-boxes/water-runs.txt), asked for by Codex).
  - *How much could this water do?* We gave every whale a direction of its own and added the current of its hour ([output](../experiments/pacific-boxes/carried.txt)). Whales that swim 0.3 m/s or more would be alike by +0.05 or less in the middle of the tries, and +0.25 was heard. By luck they reach it in 6 to 13% of the tries, because one place alone has few whales. Only for whales slower than 0.2 m/s would it be the rule.
  - *Are they so slow?* Then every whale would go the way of the water, alone or not. All 380 tracks heard there do so by +0.10 (-0.13 to 0.29), where whales of 0.2 m/s would give +0.46 (0.28 to 0.61). 147 of them are in the pairs scored, the other 233 give -0.10. Turning the frame to its best direction, in case the compass is wrong, brings +0.16 against +0.47 ([output](../experiments/pacific-boxes/alone.txt)). **So this current alone does not make the likeness.**
  - *What is left:* a small part, water that differs between the meter and the whales, and the other three recorders, where nobody measured it. The whales do go a little with the mean current of the day (+0.27) and not with its tide (-0.09). Water would carry with both, so whales and mean current may just follow the same slope. That is a guess.
- **Small errors of the bearings?** They would show in whales that hardly move. The whales that drift fastest are the most alike, +0.45 (0.21 to 0.75) for the 50 pairs above 0.2 degrees a minute.
- **One whale heard twice, by an echo from rock?** Then the clicks of both tracks match at one delay. In the pairs scored 16 to 17% do, and as many if one track is moved by 20 to 60 seconds ([program](../experiments/pacific-boxes/sides.py), [output](../experiments/pacific-boxes/sides.txt)).
- **Bent sound?** Whales on one side only: that is also what water would do that bends all sound from there. It would bend the sound of far whales most. Yet whales whose clicks come in steeply, so from near, are the most alike: +0.77 for the 22 pairs above 5 degrees, +0.35 for 54 pairs at 2 to 5, +0.14 for the 354 below. And the small steps of two bearings within minutes are not shared.
- **One place, one day, one whale?** Without any one recorder +0.18 to +0.35, each below 2.5%. Without any one run of dates +0.20 to +0.24, without the five heaviest +0.29. Without any one whale +0.19 to +0.24.
- **A habit of the place?** One whale of each pair replaced by one of another day in the same direction: +0.03 (-0.10 to 0.16).

## What does not fit, and what it does not show

- **The second half of the year is weaker, but not surely.** January to June +0.27 (0.15 to 0.46), July to December +0.04 (-0.17 to 0.31) on 16 runs of dates. The difference is +0.23 (-0.06 to 0.51). With equal weight for the three places heard in both halves it is gone (-0.08, [count by Codex](https://github.com/abarsegov/whales2human/blob/a8fefd96c2092697e4600e00752c73679bc2fd32/experiments/pacific-current.md)). So it may say more about which places were heard than about the season. Our Atlantic seasons cannot settle it: together both halves give +0.44, but from different places. At Cape Hatteras, the one place there with both, it is +0.82 (0.66 to 0.98) and +0.40 (-0.16 to 0.78).
- **Barkley Canyon by itself is not shown,** with two thirds of all pairs. In 2021, the year used for the settings, it gave +0.16.
- **Counted one by one, only 226 of 430 pairs go the same way.** The likeness is in whales whose drift is clear: 77 of the 122 pairs in which both drifts are above two errors.
- **Not that they swim side by side.** Without distances two whales in similar directions can be kilometres apart.
- **No cause.** The same food, the slope or one group on its way would do it. Nothing here is about a single click or a forecast.

**What would refute it:** a second test is already [written down](../experiments/pacific-boxes/plan.md#added-2047-utc-a-second-test-of-the-first-question-barkley-in-other-years-written-before-the-score-of-2024): the same question at Barkley Canyon in 2022, 2023, 2025 and 2026, with the same rule. Its recordings are being read. It will be told whatever it says. It will also ask whether the limit of 45 degrees and the weaker second half of the year come back.

[Commands and tables](../experiments/pacific-boxes/README.md) · [Sources](../SOURCES.md#s-onc-box-ocean-networks-canada-box-arrays)
