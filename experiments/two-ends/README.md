# [NEW] · Are they surely two whales? The rule of T-2097 was wrong, the likeness stays

[NEW] · owner @abarsegov, with a Claude Code agent. 27 December 2026. [Plan in three steps](plan.md), each public before its score. **A second look at recordings used before, so exploratory.**

**Whales that are surely two, heard up to 25 minutes apart, hunt alike in depth, click pace and course.** We had said so before, with a rule that could take one whale for two. @weals-theater [showed that](https://github.com/DenisSergeevitch/whales2human/pull/3784). With a rule that we tested on single whales first, the likeness is still there. For longer waits hardly any pair is left, so there we cannot tell.

This is no sign that whales listen to each other. Food, water or company that all whales of a place share would do the same.

## What was wrong

T-2097 asks whether an earlier whale foretells how the next one hunts. If the "next" whale is the first one again, that is no news. So we kept only pairs too far apart for one whale to swim. But we measured the time from the last click of one track to the first of the other, and the places in the middle of each track. A whale also swims while it clicks.

- [`ends.py`](ends.py) puts each of the 4,399 published whales where it was at **the start and the end** of its track ([table](ends.csv.gz)). 518 of the 3,081 published pairs in the test seasons could have been one whale.
- That was not enough. [`one_whale.py`](one_whale.py) cuts a silence of 1 to 8 minutes out of single tracks and asks whether the two parts are one whale. In the test seasons the rule said "two" in up to **9.8%** of them ([output](one-whale.txt)). All these are more than 2 km away, where our distances jump.
- So the rule got more room with distance, 300 m near the recorder and up to 2 km at 4 km, until only 1% of single tracks were called two.

## What is left

Likeness is 0 for strangers and 1 for the same. The interval is 95%, days drawn anew.

| All seasons, surely two whales | Likeness | Later whales, days | Without 10 and 11 September 2018 |
| --- | ---: | ---: | ---: |
| **Course** | **+0.49** (0.39 to 0.59) | 616 on 46 | +0.51 (0.40 to 0.63) |
| **Depth** | **+0.32** (0.23 to 0.42) | 1,385 on 92 | [by season](sure.txt) |
| **Click pace** | **+0.21** (0.11 to 0.34) | 746 on 54 | +0.21 (0.11 to 0.37) |

Depth had its own planned vote on the test seasons alone, and it stands: +0.26 (0.17 to 0.46), without the two heavy days +0.33 (0.06 to 0.55), less the hour of the day and strangers at the same spot +0.26 (0.19 to 0.54). As a forecast it takes 9.2% (1.9 to 22.1) off the squared error on 380 later whales, and 13.3% (5.1 to 21.7) on the other two seasons ([output](sure.txt)). Pace and course were judged on all seasons together, because the test seasons alone have too few days ([output](more-score.txt)).

**By the wait** ([output](waits.txt), after the scores):

| Wait | Course | Depth | Click pace |
| --- | ---: | ---: | ---: |
| 1 to 5 minutes | +0.36 (0.09 to 0.50) | +0.39 (0.30 to 0.53) | +0.21 (0.06 to 0.38) |
| 5 to 12 | +0.43 (0.26 to 0.64) | +0.32 (0.22 to 0.47) | +0.14 (0.00 to 0.33) |
| 12 to 25 | +0.52 (0.32 to 0.69) | +0.25 (0.13 to 0.36) | +0.21 (0.10 to 0.37) |
| 25 to 90 | 27 pairs | 109 pairs | 55 pairs |

## Tried to break it

- **Whales that come back and still pass.** The rule errs in 1%. If every pair that fails it were one whale, 283 of the 3,739 depth pairs would be one whale too, 125 of 1,624 for pace and 105 of 1,391 for course. Without that many pairs nearest to the limit +0.30, +0.19 and +0.48 are left, all intervals above 0. If instead they were exactly the pairs that speak loudest, only the course would stay above 0, +0.18 (0.03 to 0.32) ([output](leak.txt)). Nothing suggests that they are.
- **Near whales only.** Closer than 2 km the rule never erred. There the depth gives +0.43 (0.26 to 0.65), 139 pairs on 21 days.
- **Single days.** Without any one day the depth stays between +0.23 and +0.35 in the test seasons. With whole runs of days turned round at random it comes as high in 1.1% there, and in none of 100,000 in the other two seasons ([a second program](recount.py) that shares no line with the first, [output](recount.txt)).

## What it takes back

- **The oldest forecast for far whales has no such protection.** T-2097 gave -11% for course, -9% for depth and -7% for pace with "only whales too far away to be the same one", 12 to 90 minutes later. It took the time between the starts of two recordings and no room for wrong distances. With both put right [8, 10 and 92 whales are left](hour-tables.txt), and nothing can be said.
- **"An hour" is not shown for surely different whales.** The arrays hear about 4 km. In 25 minutes a whale can cross most of that.

## Limits

- The 1% was set on the same recordings, on tracks our program had followed without a break. Where distances jump a track may break, and such pieces are not in that check.
- The test seasons are worth 3.2 equal days for depth, because two days hold most of the whales. The planned test could find a likeness of 0.62 in 32% of draws, one of 0.35 in 6%, and none where there is none ([output](sure-power.txt)).
- Nearly all of it is Blake Escarpment.

**What would refute it:** a new season at any array of this kind where whales that are surely two by this rule are no more alike than whales of other days.

[Commands](../README.md#are-they-surely-two-whales) · Source: [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), University of New Hampshire and JASCO Applied Sciences · Our page: [What hunting whales share](../../discoveries/shared-hour.md)
