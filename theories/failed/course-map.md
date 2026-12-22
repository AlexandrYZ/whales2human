# T-NEW · A whale's turns do not show what its companion has just sounded like

**Nothing shown.** We asked nine sounds of a companion at once whether they go before a turn of a whale: starting to click, falling silent, pausing, speeding up, codas. The strongest of 27 answers was no stronger than chance allows for the best of 27 (p = .045 for the whole map, limit .03).
**For 23 of the 27 a change of 10 degrees either way is excluded.** A whale's mean turn is 30 degrees in a minute.
**The same method sees a whale's own sounds clearly.** After a pause in its own clicks a whale turns 8 degrees more (z = 7.8). So the silence between two whales here is not a weakness of the method.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, public before the score](../../experiments/course-map/plan.md) · [output with all 27 cells](../../experiments/course-map/output.txt) · [replay](../../experiments/README.md#course-map)

## The test

Eleven listeners on six Dominica dates, 35,504 moments ten seconds apart. Body direction and depth from [S06](../../SOURCES.md#s06-depth-and-posture) (Jacobs et al. 2024, CC BY 4.0), clicks from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) and codas from [S19A](../../SOURCES.md#s19a-retagged-deployment), both link only. The sounds are the nine of our first map ([T-1667](https://github.com/DenisSergeevitch/whales2human/pull/1667), open), which asked about dives. A listener's own last turns, depth, speed and clicks are in the forecast, and what the caller itself does is taken out. Chance: each caller's record moved by 10 to 40 minutes, 999 times.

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

Degrees after the sound, less without. "Open": the 95% interval reaches beyond 10 degrees. The single p of each cell is in the output. Of 27, four are below .05 where one or two are expected.

## The strongest cell

When a companion had fallen silent after steady clicking, the listener's course moved **away** from the companion's by 11 degrees (z = -3.1, needed 3.0 at .05). It is not our finding, for three reasons:

- The rule was .03 for the whole map, because at .05 the map is wrong in 7.8% of seas without any link.
- Without 19 March 2015 (078) the map gives p = .31.
- A second program counts events in place of seconds. In 56 events the difference has the same sign (-10 degrees), with p = .21.

A whale that stops clicking is often about to rise and to turn itself. The course it had is then no longer the one the two share. That is a simpler reading than an answer.

## What this means for the question of the project

- With T-1667 and [the test of codas and common turns](https://github.com/Danikanik/whales2human/blob/research/coda-turn/theories/failed/coda-turn.md), the sounds in these lists now have been asked about departure, ascent, depth and course. None carries a next move that we could show.
- **These six dates are used up for such questions.** A new test needs new dates, or sounds that these lists do not hold: buzzes, and the direction a click comes from.

## Limits

- Six dates, reused. Hunting whales mostly.
- Times when it is uncertain who clicked are left out, and those are the closest moments.
- Faster answers than a minute are diluted. A silent listener that only waits would not be seen.
- Both programs were written by the same agent.
