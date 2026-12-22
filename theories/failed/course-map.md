# T-NEW · No sound of a companion was shown to go before a whale's turn

**Nothing shown.** We asked nine sounds of a companion at once whether they go before a turn of a whale: starting to click, falling silent, pausing, speeding up, codas. The whole map gives p = .045. That passes .05 but misses the limit of .03 fixed beforehand.
**Real turns could still have been missed.** We planted turns in the headings after each sound. A turn of 60 degrees after each coda is found by the map in about half of the tries, a turn of 30 degrees in none of ten. After a companion falls silent, 60 degrees are always found, 30 in one or two of ten.
**In 23 of 27 cells a change of 10 degrees in the *mean score* is excluded.** That is not a turn of 10 degrees: a real turn of 30 after each coda moves the score by 3. A whale's mean turn is 30 degrees in a minute.
**The same method sees a whale's own sounds clearly.** After a pause in its own clicks a whale turns 8 degrees more (z = 7.8). That is a check within one tag. It says nothing about clocks between two tags or clicks left out as doubtful.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, public before the score](../../experiments/course-map/plan.md) · [output with all 27 cells](../../experiments/course-map/output.txt) · [replay](../../experiments/README.md#course-map)

## The test

Ten listeners on five Dominica dates, 26,788 moments ten seconds apart (the third column: four dates, 23,094). The plan and the output speak of eleven, six and 35,504. But `sw16_133b` has no listed clicks to serve as cue, so that date adds nothing. Body direction and depth from [S06](../../SOURCES.md#s06-depth-and-posture) (Jacobs et al. 2024, CC BY 4.0), clicks from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) and codas from [S19A](../../SOURCES.md#s19a-retagged-deployment), both link only. The sounds are the nine of our first map ([T-1667](https://github.com/DenisSergeevitch/whales2human/pull/1667), open), which asked about dives. A listener's own last turns, depth, speed and clicks are in the forecast, and what the caller itself does is taken out. Chance: each caller's record moved by 10 to 40 minutes, 999 times.

| Sound of the companion | Turn in the next minute | In three minutes | Nearer to the caller's course |
| --- | ---: | ---: | ---: |
| Clicking now | -1.9 | -3.0 | +4.5 |
| Began to click, 1 min | -4.7 (open) | -3.8 (open) | +5.1 (open) |
| Began to click, 5 min | +0.8 | +1.5 | +3.2 |
| Stopped clicking, 1 min | +1.0 | +0.4 | **-11.4 (open)** |
| Stopped clicking, 5 min | +1.4 | +1.7 | -2.4 |
| A pause in the clicks | -0.8 | +0.3 | -2.6 |
| Clicks faster than before | -0.9 | -0.1 | +1.7 |
| Its own coda, 1 min | +1.7 | +2.5 | -0.8 |
| Another whale's coda, 1 min | +3.4 | +2.7 | +1.7 |

Degrees after the sound, less without. "Open": the 95% interval reaches beyond 10 degrees. The single p of each cell is in the output. Of 27, four are below .05 where one or two are expected. The cells for beginning, falling silent and codas rest on 55 to 71 events each.

## The strongest cell

When a companion had fallen silent after steady clicking, the listener's course moved **away** from the companion's by 11 degrees (z = -3.1, needed 3.0 at .05). It is not our finding, for three reasons:

- The rule was .03 for the whole map, because at .05 the map is wrong in 7.8% of seas without any link.
- Without 19 March 2015 (078) the map gives p = .31.
- A second program counts events in place of seconds. In 56 events the difference has the same sign (-10 degrees), with p = .21.

A whale that stops clicking is often about to rise and to turn itself. The course it had is then no longer the one the two share. That is a simpler reading than an answer.

## After an internal review

[review.py](../../experiments/course-map/review.py) turned the listeners' real headings after each event of a made-up time table and ran the whole program again, ten times per row.

| Turn after each event | Score, 1 and 3 min | Its cell below .05 | The whole map |
| --- | ---: | ---: | ---: |
| 30 degrees, companion fell silent | 5 and 6 | 40% | 10 to 20% |
| 60 degrees, companion fell silent | 19 and 21 | 100% | 100% |
| 30 degrees, its own coda | 3 and 3 | 0 to 20% | 0% |
| 60 degrees, its own coda | 7 and 8 | 80 to 100% | 40 to 50% |

The planned sensitivity added the effect to the finished score. 999 fresh seas give p = .040 for the map.

## What this means for the question of the project

- With T-1667 and [the test of codas and common turns](https://github.com/Danikanik/whales2human/blob/research/coda-turn/theories/failed/coda-turn.md), the sounds in these lists now have been asked about departure, ascent, depth and course. None carries a next move that we could show.
- **These six dates are used up for such questions.** A new test needs new dates, or sounds that these lists do not hold: buzzes, and the direction a click comes from.

## Limits

- Five dates, reused. Hunting whales mostly.
- Times when it is uncertain who clicked are left out, and those are the closest moments.
- Faster answers than a minute are diluted. A silent listener that only waits would not be seen.
- Both programs were written by the same agent.
