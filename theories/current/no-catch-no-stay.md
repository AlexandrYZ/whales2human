# T-NEW · Does a whale that has caught nothing for some minutes leave its hunting depth?

**Undecided. No sign of it in two seas, but the test could not rule out twice the usual rate.** A sperm whale makes a **buzz**, a burst of very fast clicks, at each try for prey. We asked if three minutes or more without a buzz tell that the whale will soon start up to the surface, beyond the minute of the dive, its depth and its movement.

| | Dives scored | No buzz for 3 minutes or more, just before the ascent | Expected from the same whale-days at the same dive minute | How much likelier the ascent is, everything else equal |
| --- | ---: | ---: | ---: | ---: |
| **Norway, 19 dates (decides)** | 155 | 52 | 53.2 | **×1.14** (0.61 to 2.13), p .66 |
| Dominica, 20 whales | 178 | 26 | 19.5 | **×1.27** (0.64 to 2.53), p .48 |

×1 means no link. The plan calls it "no doubling and no halving" if the range lies inside 0.5 to 2. Norway ends at 2.13, so it does not. Both seas together, a sum made after the score, give ×1.20 (0.77 to 1.85).

**What it is good for.** Listener tests that ask why a companion stopped hunting have to forecast the companion from its own past. Minutes without a buzz did not improve such a forecast here. It is no message: a buzz is sonar, and nothing here concerns another whale.

@solucas1 with Claude Code. Fable 5.2 chose the question, Opus 5.6 wrote the programs and the page, a separate Fable 5.2 agent tried to break the result. [Plan and gate](../../experiments/no-catch-no-stay/plan.md), public before the score (`925b292b9`, `e203ecb8d`) · [output](../../experiments/no-catch-no-stay/score.txt) · [replay](../../experiments/README.md#no-catch-no-stay). Both collections had been used here before for other questions, so this is a planned test but not one on fresh recordings.

## Why we asked

Three stories predict different things.

- **The clock.** Air runs out. Then buzzes tell nothing once the minute of the dive is equal.
- **Giving up.** The patch is empty. Then leaving is likelier after minutes without a buzz.
- **One last catch.** Then leaving is likelier right after a buzz.

[T-1492](../failed/feed-and-stay.md) asked how the number of buzzes by minute 20 goes with the minutes left, and found nothing sure. [T-2660](last-tactic.md) and [T-1176](../failed/last-buzz.md) ask which buzz is the last. Nobody had asked it minute by minute.

## How

A dive runs from the surface to the surface. The ascent starts with the first minute of its last unbroken climb of 20 m a minute or more. The forecast is made two minutes before, so the climb itself cannot stop the buzzes that we count. Each ascent is compared only with other dives of the same date (Norway) or the same whale (Dominica, where dates are not released) that are still below 100 m at the same dive minute. The model also knows how many minutes with a buzz the dive has had so far, the depth, the depth as a share of the deepest, and the change of depth over one and three minutes. Norwegian whales had to be still clicking.

Of 235 Norwegian ascents 16 began before any buzz, 42 from above 100 m and 4 in silence. 173 are left, and 155 have another dive to be compared with. All 192 in Dominica count, 178 with a comparison.

## Trying to break it

| | Norway | Dominica |
| --- | ---: | ---: |
| Without any one date or whale | ×0.95 to ×1.44 | ×0.95 to ×1.63 |
| Buzzes counted one minute earlier | ×0.68 (0.50 to 0.93), p .017 | ×1.26 (0.73 to 2.18) |
| Two minutes earlier | ×0.86 (0.63 to 1.17) | ×1.13 (0.65 to 1.97) |
| Only whales not yet rising | ×1.73 (0.64 to 4.66) | ×2.43 (0.74 to 8.03) |
| Buzzes of the previous dive instead | ×0.73 (0.32 to 1.67) | ×0.94 (0.45 to 1.98) |
| Each further minute without a buzz | ×0.99 (0.83 to 1.18) | ×1.09 (0.95 to 1.25) |
| Compared with the whole sea | ×0.89 (0.47 to 1.68) | ×1.01 (0.56 to 1.82) |
| Dive minute only, nothing else known | ×0.96 (0.61 to 1.49) | ×1.50 (0.74 to 3.04) |

One of these rows has p below .05, and it points the other way than the main result. With this many rows one such p can be chance.

**As a forecast the cue is worth nothing we can see.** Clock, depth and movement lower the error of a forecast two minutes ahead from .237 to .218 in Norway and from .151 to .113 in Dominica (log loss). With the cue added it is slightly worse, −0.0005 and −0.0003. This is weaker proof than it looks: with a real doubling planted, 19% of made-up Norwegian seas do as badly, and 2% of those for Dominica ([output](../../experiments/no-catch-no-stay/after.txt), after the score).

## What the test can see

On made-up ascents laid over the real spacing of buzzes a doubling is found in **85%** of worlds in Norway and **76%** in Dominica. **A link of ×1.5 is found in only 46% and 34%, so it stays open.** If detectors missed one buzz minute in five, a doubling is found in 68% and 43%. Worlds without a link gave a false yes or a false no in 2 to 5% each.

## Limits

- Whole minutes. A whale that decides within seconds of a failed try is not seen.
- A buzz is a try and need not be a catch. "Caught nothing" is our reading of "no buzz".
- Three Norwegian dates carry 42% of the comparison, and one whale a quarter of that in Dominica.
- Dates are not known for Dominica, so days with many dives of one whale cannot be told apart.

## Next test

Tags in neither collection, by the same rules. About twice as many dives would be needed to exclude a doubling with room to spare and a link of ×1.5 needs more.
