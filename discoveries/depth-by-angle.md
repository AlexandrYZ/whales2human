# T-2370 · The shared depth of hunting whales is not one echo counted for two

**Two whales that hunt in the same minute are alike in depth also when they lie at least 20 degrees apart, where one cannot lend the other its echo.** Beyond strangers at the same range they are alike by +0.19 (0.03 to 0.42). So the [shared depth](shared-depth.md) survives a rival that had not been looked at.

**It stays a thin result.** Leave out either of two heavy days and the range just reaches zero.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2370](https://github.com/DenisSergeevitch/whales2human/pull/2370) · 23 December 2026 · checks [T-1257](shared-depth.md) and [T-1522](group-keeps-course.md) by @abarsegov, from their tables · [plan, public before the score](../experiments/one-echo/plan.md) · [output](../experiments/one-echo/output.txt) · [replay](../experiments/README.md#one-echo-for-two-whales) · exploratory, both seasons were scored before

## The rival

A recorder on the sea floor hears a click, and then its echo from the surface. The delay gives the depth of the whale. When two whales click at once, the echo of one could be paired with the clicks of the other. Or one whale could be split into two tracks. Both errors give two "whales" one depth, and nobody has done anything.

The program accepts an echo only within 4 degrees of its click, across the line of sight. So both errors need two "whales" that lie close together in direction. **If they made the shared depth, it would be gone for pairs far apart in direction.**

## Result

1 would mean that two whales always lie equally far above or below the usual depth, 0 that they are not alike. **Strangers** are whales of other days at the same distances from the recorder.

| Apart in direction | Minutes with both depths | Real pairs | Strangers | Real minus strangers (95%) |
| --- | ---: | ---: | ---: | ---: |
| Under 5° | 90 | −0.09 | +0.12 | −0.21 (−0.49 to 0.41) |
| 5 to 10° | 325 | +0.37 | +0.14 | +0.24 (−0.03 to 0.53) |
| 10 to 20° | 492 | +0.22 | +0.16 | +0.06 (−0.12 to 0.26) |
| **20° and more, planned** | **2,361** | **+0.30** | **+0.12** | **+0.19 (0.03 to 0.42)** |
| of these 45° and more | 1,499 | +0.30 | +0.11 | +0.19 (−0.01 to 0.50) |

Two seasons, 2017–2018 and 2019–2020. Ranges redraw whole days.

**By the rule fixed before the score: not a borrowed echo or a split track.** Pairs close in direction are not more alike than the others (−0.05, −0.26 to 0.24).

**No trace of a common echo.** It would make two delays nearly equal. They agree within 2% in 1.8% of the minutes at 5 to 10°, against 2.4% for strangers, and in none of the 90 minutes under 5°. The delays are worked back from the tables without the change of range, so a small peak could be blurred.

## Trying to break it

| Pairs 20° and more apart | Real minus strangers (95%) |
| --- | ---: |
| 2017–2018 | +0.25 (0.15 to 0.49) |
| 2019–2020 | +0.13 (−0.12 to 0.59) |
| Without 15 June 2020 | +0.12 (−0.01 to 0.21) |
| Without 10 September 2018, a quarter of these minutes | +0.16 (−0.00 to 0.47) |
| Every day alike | +0.11, above zero on 23 of 35 days |

- **The season 2019–2020 alone does not show it.** Its page [says the same](shared-depth.md#is-it-only-the-range) for all its pairs.
- **Would the test have seen the error?** With 30% of the minutes under 10° given the partner's depth, these pairs would stand at +0.49 (0.23 to 0.77). They stand at +0.17 (after the score, [second program](../experiments/one-echo/check.txt)).
- **A second program** by the same agent draws the strangers one by one and gives +0.20 (0.04 to 0.41) for the planned row and +0.18 for all pairs. It also showed that our first output had put a wrong label on the group under 10°. [Corrected](../experiments/one-echo/plan.md#notes-added-after-scoring), no number of the rule changed.

## Limits

- **It does not say why whales are alike.** One layer of food would do it. It is no sign that they listen to each other.
- An error that all whales of a minute share is not tested here. A wrong sound speed would stretch all depths by a percent or so.
- The third season, 2018–2019, has no directions in its public table and is left out. It was the one used for exploring.
- The tracks are taken from the tables as they are. We heard no audio. Nearly all of it comes from one site, Blake Escarpment.
- Days next to each other may hold the same whales.

## Next test

Directions for the pairs of 2018–2019 would add the third season. To tell food from company one needs an echo sounder beside the recorder, or two groups at one site on one day.

Data: ADEON and AEON lander recordings ([SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)), tracks and tables by @abarsegov in [#1257](https://github.com/DenisSergeevitch/whales2human/pull/1257) and [#1522](https://github.com/DenisSergeevitch/whales2human/pull/1522).
