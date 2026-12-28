# Can a tag tell apart two search rhythms with the same pace in thirds?

28 December 2026 - @ivanbaluta - [#4268](https://github.com/DenisSergeevitch/whales2human/pull/4268) - exploratory follow-up to [T-2648](click-imprint.md)

[Plan before scoring](https://github.com/ivanbaluta/whales2human/blob/a84a4eb50138dad580509120d34cb106f25b852d/experiments/matched-search-rhythm/plan.md) - [Replay](../experiments/matched-search-rhythm/run.py)

**The accelerometer picked the listed rhythm 62.54% of the time,
against 51.71% when both candidate rhythms moved 17 seconds.**
The difference was positive on all nine dates off Dominica. The
magnetometer did almost as well, 62.47%. Both sit on the same tag.

Take two trains of 48 search clicks recorded by the same tag. In
one train keep clicks 1, 17, 33 and 48 in place. Between those marks
fit the other train's gaps, stretching or shrinking them together
within each section. Each section still takes exactly as long.
Which timing fits the sensor better? Ask the same question with
the trains exchanging roles.

[Reversing all the gaps](click-imprint.md#what-can-one-tag-tell-us)
can turn a gradual speedup into a slowdown. Here the sensor still
distinguished the schedules when neither could win on the average
pace in any third. Finer changes of pace within a third could suffice.
This test uses the whole recording. It does not locate individual
clicks or identify the whale that made them.

## Where the choice worked

For each tag we learned the typical sensor pattern around its early
clicks. For each later train we compared how well the two schedules
fit that pattern on the same recording. Both choices per pair count.
We averaged within each tag, then across
tags on a date, then across dates. The shifted column averages scores
17 seconds early and late. The fractions count wins before weighting.

| Date | Pairs | Wins / choices | Listed | Shifted | Difference in points |
| --- | ---: | ---: | ---: | ---: | ---: |
| 16 Apr 2014 | 210 | 224/420 | 55.92% | 52.02% | +3.90 |
| 24 Apr 2014 | 252 | 326/504 | 64.99% | 50.54% | +14.46 |
| 26 Mar 2015 | 128 | 132/256 | 51.56% | 49.02% | +2.54 |
| 7 Apr 2015 | 98 | 123/196 | 62.76% | 52.30% | +10.46 |
| 10 Apr 2015 | 156 | 240/312 | 66.46% | 55.67% | +10.80 |
| 12 Apr 2016 | 85 | 126/170 | 74.12% | 56.76% | +17.35 |
| 24 Apr 2016 | 14 | 16/28 | 57.14% | 46.43% | +10.71 |
| 12 May 2016 | 132 | 167/264 | 63.26% | 51.70% | +11.55 |
| 13 May 2016 | 51 | 68/102 | 66.67% | 50.98% | +15.69 |
| **Total counts, equal-date rates** | **1,126** | **1,422/2,252** | **62.54%** | **51.71%** | **+10.83** |

There were 830 losses and no ties. On 26 March, late blocks 7 and
116 on 085a both chose their own timing. Blocks 3 and 96 each chose
the other. Two tags lost to their own shifted scores, 106b (48.96%
against 51.39%) and 100a (52.63% against 63.16%).

**All planned primary checks passed.** Leaving out any date kept
accuracy at 61.10-63.91% and the difference at 10.01-11.86 points,
above the 55% and five-point requirements. Removing 10 April, when
100b may have shifted on the whale, left +10.83 points. Counting
12-13 May together left +10.48. Only one of 512 ways of flipping
whole dates' signs did as well, assuming exchangeable signs.
Pairs can share background motion. The nine dates were already used
in T-2648 and do not imply nine independent whales.

## How much of the timing matters?

| Comparison | Pairs | Listed | Shifted |
| --- | ---: | ---: | ---: |
| Same pace in thirds, accelerometer | 1,126 | 62.54% | 51.71% |
| Same pace in thirds, magnetometer | 1,126 | 62.47% | 49.81% |
| Accelerometer, displacements of at least one sample | 486 | 62.98% | 52.26% |
| Accelerometer, only outer endpoints fixed | 1,126 | 66.55% | 49.57% |
| Accelerometer, no stretching, added after scoring | 1,126 | 67.23% | 49.82% |

The [short-coda comparison](https://github.com/DenisSergeevitch/whales2human/pull/4003)
often moved the inner marks very little. Here 486 pairs moved them
by at least one sample on average (100 ms, or 80 ms on 134a). The
advantage held on eight of nine dates in that subset. On 16 April it
fell to 48.04% against 51.50%.

[After scoring](../experiments/matched-search-rhythm/plan.md#after-scoring---28-december-2026)
we moved each substitute as a whole by an integer number of seconds.
The preference survived with all 47 donor gaps intact. This lets the
endpoints and pace in thirds differ. On 134a an odd second shifts
the sensor sampling phase by half a sample. Dropping that tag as a
further check gave 66.56% against 49.92%.

## Repeat it

Reuse the [three inputs and checksums](../experiments/click-imprint/README.md#inputs-and-commands).
The Dominica Sperm Whale Project recorded the animals. Use the Marques
supplement [S429C](../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)
for the click list, Jacobs et al. [S06 v2](../SOURCES.md#s06-depth-and-posture)
for 12 sensor files and @yesetsissenov's [S1821W](../SOURCES.md#s1821w-wear-estimates)
for estimated wear. The [plan](../experiments/matched-search-rhythm/plan.md)
specifies selection, scores and thresholds. With Python 3.12, NumPy
2.2.6, SciPy 1.15.3 and one BLAS thread, run from the repository root.
Replace `clall.txt` and `S06` with the file and directory paths.

```sh
python -I experiments/matched-search-rhythm/test_method.py
python -I experiments/matched-search-rhythm/run.py clall.txt --control
python -I experiments/matched-search-rhythm/run.py clall.txt S06
```

Of 268,425 unique marks within tags, 53,145 were left over in short
runs or tails. Of 4,485 whole blocks, 18 failed the wear margin and
17 fell in the buffer. The 2,005 early blocks across tags
calibrated the sensors. Of 2,445 late blocks, 193 had no match.
No tag was lost. The script prints exclusions, pair counts, median
displacements and examples by one-based late block index.

Before reading the sensors, noise alone gave 48.19% against 50.84%
shifted. Adding a pulse at every click gave 86.81% against 49.24%.
This checks the method at one artificial amplitude. A separate
implementation from the plan and source files matched the pair counts,
controls, primary and planned secondary scores.

A tag can move on the animal or pick up vibration. Filter timing,
echoes and the source of the clicks remain uncertain. The next test
needs independently assigned clicks and a second measurement of motion
away from the tag mount. The [caller question](../theories/current/click-maker.md#can-a-sensor-trace-check-the-names)
stays open.
