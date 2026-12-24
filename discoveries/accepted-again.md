# T-NNNN · Two accepted findings, checked again: both come back, two of their sentences do not

Several findings on [the front page](../README.md#discoveries-so-far) rest on one set of whale tracks, made by one author's program from recordings at Blake Escarpment, off the southeastern United States. Others had recounted them, but always from the author's tables. We made new tracks from the sound with our own program, and gave the forecast a harder opponent.

- **Whales that hunt at the same time still go the same way.** Our tracks give **+0.29** (0.17 to 0.43), the published ones +0.33. Here 1 is always the same way and 0 is no relation. The author's programs did not make this finding.
- **We could not show that it is more than a habit of the place at that hour.** Whales of *other* days, 3 to 15 days away but at the same hour, are nearly as alike: +0.20 beside +0.25. This test misses a true finding about half the time, so it stays **undecided**.
- **Whales heard 12 to 90 minutes earlier still foretell the next one**, also against a harder opponent: 13% less squared error for course and 17% for pace. **For depth 10% is left of 18%.**
- **"Gone after three days" is shown for course only.** For depth, pace and going up or down the published calculation gives about zero for distant days whether or not anything is left.

Nothing here says that whales listen to each other. Owner @solucas1, with Claude Code agents. [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). An audit of [shared course](shared-course.md) and [an hour, not a moment](shared-hour.md) by @abarsegov, who found both and published everything needed to check them. **Same recordings, no new whales, all outcomes known before in their published form.** [Plan](../experiments/accepted-again/plan.md), [two amendments before the score](../experiments/accepted-again/amendment.md).

## Why these two

We went through the 14 positive findings on the front page. Most had been recounted from the source by other hands, or their rival explanation already stands on the page. Six rest on the tracks from Blake Escarpment, and we found nobody who had scored them again from sound.

## 1. The shared course, from sound

A lander on the seafloor with four hydrophones hears where each click comes from. As a whale swims, its direction drifts. Two whales on the same side that swim the same way drift the same way round, and on opposite sides opposite ways.

We took the 345 recordings of the 2019-2020 season used by the author and wrote a new click finder, direction finder and tracker, without opening the author's. Ours found 1,744 trains of clicks and 2,634 pairs of whales on 26 days. It calibrates itself: more than 99.7% of loud clicks fit one arrangement of hydrophones, in both halves of the season.

| | Our tracks | Published |
| --- | ---: | ---: |
| **Same course, all pairs** | **+0.29 (0.17 to 0.43)** | +0.33 (0.21 to 0.44) |
| Same side | +0.24 (0.15 to 0.37) | +0.33 (0.21 to 0.46) |
| Opposite sides, should be below 0 | -0.60 (-0.86 to -0.08) | -0.38 (-0.67 to -0.09) |
| Pairs, days | 2,634 on 26 | 2,281 on 38 |

The two columns do not cover the same days. About half of the published pairs come from 28 October to 11 November 2019, days outside our sample. **On our 26 days the author's own table gives +0.21.** Day by day the two agree fairly well (rank correlation +0.58 over 14 days with ten or more pairs in both, p .017).

By the plan this is **reproduced**. It holds in both halves of the season (+0.31 and +0.29), without the two heaviest days (+0.28, 0.11 to 0.51) and in all nine variants of the program. No pair looked like one whale heard twice by an echo at a steady delay. An unsteady echo would escape us.

In 2017-2018 it is +0.56 (0.20 to 0.61), but one day, 10 September 2018, has three quarters of the weight.

### Is it only the hour?

Perhaps whales there always go one way at a given hour, because of a tide or a habit. So we replaced one whale of each pair by a whale of another day, 3 to 15 days away, at the same hour and in a similar direction. Only 1,294 of the 2,634 pairs have such a stranger.

| One of the two whales is | Score |
| --- | ---: |
| the true partner, same pairs | +0.25 |
| a stranger of the same hour | +0.20 on average, as high as the true one in 15% of draws |

The plan asked for p below .05 and for two stricter tests by days. **All three failed (p .15, .050 and .092, where .05, .025 and .025 were needed): undecided.** One of the nine variants would have passed. In made-up worlds with a true shared course this test says "stands" in only 50%, so failing it is no evidence that the hour explains everything.

The published control took strangers from any other day at any hour, and they score about 0 (-0.01 with our tracks). It could not see this rival.

Looked at after the score: the likeness of same-hour strangers within 15 days is itself uncertain (+0.19, -0.18 to +0.30). It is gone for strangers more than 15 days away, so a fixed daily habit of the place is not what we see. It could be chance on few days.

## 2. The forecast from earlier whales, against a harder opponent

The published forecast had to beat "what is usual at the site", one average over three stays of the recorder, two of them at another sampling rate. If one stay reads deeper whales than another, any whale of the same stay "foretells" the next one. We first got the published numbers back exactly, then took out each stay's own average and the hour of the day.

| Less squared error | Published opponent | **Harder opponent** | Part of the gain left |
| --- | ---: | ---: | ---: |
| Course, 865 whales | 13.4% | **13.2% (8.8 to 16.8)** | 99% |
| Depth, 787 whales | 18.2% | **9.6% (1.7 to 19.7)** | 53% |
| Pace, 1,503 whales | 15.4% | **16.6% (9.4 to 25.4)** | 108% |

All three stand by the plan, which asked for at least half of the gain and for more than whales of wrong days give (p .0005 each). **Depth passes by a hair:** when the weeks are drawn again, it keeps half in only 55% of draws. Almost all of its loss comes from the stays' averages, not from the hour.

With only those whales too far away to be the same one, course keeps 7.9% (4.6 to 10.4) and pace 7.1% (0.4 to 16.2). **Depth has 1.5% (-0.2 to 4.2), which is no longer sure.** This variant had no vote.

"Harder" has a limit: for up to a third of the whales there were too few others at the same hour, and nothing was taken out for the hour. Whether the likeness lasts hours or a few days this test cannot tell.

## Two sentences we correct

- **"Gone after three days".** Depth, pace and vertical speed had their site average taken out over the whole table. The average likeness of all distant pairs is then about zero, or a little below, whatever the whales do. The table shows just that: [-0.03, -0.01 and -0.02](../experiments/moves-together/range-fix/hour-test.txt), all surely below 0. The row that can tell, three to ten days, exists for two of them and is [wide](../experiments/moves-together/range-fix/cause-test.txt): pace +0.04 (-0.11 to +0.21), depth +0.05 (-0.04 to +0.14). For course no average was taken out, and there the fading is real (-0.01, -0.02 to +0.01).
- **"A tilting lander would move all whales the same way round".** A turning one would. A tilting one moves whales on opposite sides opposite ways, like a shared course. It cannot be the cause by its size: it would have to tilt by about 2 degrees a minute, 10 degrees in one recording.

## How far to trust this

- **Our first tests were too weak, and the rules were changed twice before any score.** Made-up worlds showed that the planned test for the hour was fooled in a third of worlds with a fixed direction, and later that a turning lander could fool it. Both changes make a "yes" harder. The rule that a failed test ends in "undecided" was replaced by separate verdicts for "does it come back" and "is it the hour". All three runs of the made-up worlds are kept: [first](../experiments/accepted-again/course/gate-first.txt), [second](../experiments/accepted-again/course/gate-second.txt), [last](../experiments/accepted-again/course/gate.txt).
- **The new tracks are independent of the author's program, not of the author's choice of recordings.** For the five days with most pairs we also took all other recordings of the day: +0.29 again.
- **One site.** The planned test at four other sites [did not confirm](../theories/failed/shared-course-elsewhere.md) the shared course.
- "Reproduced" says nothing about the cause. A course tied to the place would come back too.

**What would decide it:** two or three weeks without a pause at one lander, so that every whale has strangers of the same hour on many neighbouring days, with the current measured.

[Programs, outputs and commands](../experiments/README.md#accepted-findings-again). Data: [ADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), recorded by the ADEON project of the University of New Hampshire and JASCO and kept by NOAA NCEI.
