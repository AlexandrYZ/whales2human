# Moving the whales between dives made the delay estimate worse

[T-401](../../theories/failed/norway-pair-separation.md) · @ivanbaluta ·
[#4417](https://github.com/DenisSergeevitch/whales2human/pull/4417) · 28 December 2026
· [Plan before joining positions](https://github.com/ivanbaluta/whales2human/blob/0fbb69edd3b7057ea40ce7d16c34175210d5b3c6/experiments/range-at-click/plan.md)
· [Rebuild links](cohort.py) · [Score](run.py) · [Tests](test_method.py)

**On the 20 later starts, mean absolute error rose from 369 to
545 ms when we interpolated horizontal positions.** Even holding the
median of the reconstructed gaps constant gave a smaller error,
480 ms. The planned improvement failed on both comparisons.

## What the maps left open

The maps of two whales off Norway on 29-30 August 2019 suggest
[their distance changed](https://github.com/ivanbaluta/whales2human/blob/f5f0afb0382dd79768ebf4d9e6c1f6fb8158526a/experiments/horizontal-gap/README.md)
between sonar sessions. Could we estimate it *at the clicks*?
[Earlier depths](https://github.com/ivanbaluta/whales2human/blob/1d65ddb101c1211248bc57a6eafdadf76c09fc4b/experiments/depth-delay/README.md)
had helped a little with one fixed horizontal length. We used the
same two tags sw19_241a (A) and sw19_241b (B), same depth rule
and same timing target. All views belong to one spent encounter.
We knew the previous results. This reconstruction uses positions on
both sides of the start, including future observations.

- Rebuild matches of 13 clicks with each gap within 5 ms on both
  tags. Of 719 eligible A groups in calibration, 22 matched.
  Later, 20 of 2,872 matched. B supplied 9,379 and 37,325 eligible
  windows. All links were unique and disjoint. Reversing gap order
  on A left zero in either period. No pressure or position losses.
- Estimate the **absolute** difference between the two start times
  after shifting B by [4,230 s](../../theories/current/pressure-time.md).
  Use depths available ten seconds before the adjusted B start.
  For each horizontal estimate combine it with the earlier vertical
  difference by Pythagoras, then divide by 1,500 m/s.
- For horizontal movement use the B start to look up position,
  never the observed lag. Join the 34 A and 24 B dive midpoints
  separately by straight lines at constant speed on each segment.
  Subtract the two positions. The median time between surrounding
  fixes on the test links was **47.2 minutes on A and 46.1 on B**.
  A turn between fixes can change both the distance and its timing.

## How much did we know at a start?

Assume speeds up to 3 m/s per animal and up to 100 m of error per
position. A pair of asynchronous positions limits the separation
at the query by the total distance each whale could have covered
since or until its observation, plus both errors. Intersect all 816
limits and the [three map intervals](plan.md#reconstruct-without-using-the-lag)
expanded for elapsed time. These are outer bounds. They allow
possibilities that a full track might rule out.

| Period | Interpolated | Map tightened a bound | Estimate clipped | Delay interval <= 200 ms |
| --- | ---: | ---: | ---: | ---: |
| Calibration | 22/22 | 3 | 0 | 0 |
| Later | 20/20 | 0 | 0 | 0 |

For the later starts the horizontal lower bounds were all zero.
Upper bounds ranged from 3.10 to 7.85 km. The corresponding delay
intervals were 1.98 to 5.15 s wide, median 3.08 s. Even granting
exact depths and clocks, none of these bounds could certify an
estimate to within 100 ms. This does not tell us the actual spread
of possible tracks.

## Which rule worked better?

Each of six occupied test hours gets equal weight. "Fitted" holds
556.879 m from the 22 calibration links. "Median" holds 993.628 m,
the median interpolated distance across the 20 later links, using
no test lags. "Moving" uses each reconstructed distance in turn.
Clipping changed no estimates. "Minute A" is a later diagnostic.

| Hour | Links | Fitted (ms) | Median (ms) | Moving (ms) | Minute A (ms) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 1 | 120.071 | 104.400 | 67.782 | 44.086 |
| 8 | 3 | 351.025 | 641.961 | 463.029 | 240.348 |
| 12 | 3 | 355.260 | 621.739 | 1,203.651 | 1,144.898 |
| 13 | 8 | 212.406 | 491.457 | 497.718 | 560.929 |
| 14 | 4 | 354.042 | 475.478 | 381.736 | 494.344 |
| 18 | 1 | 822.690 | 543.023 | 657.147 | 690.834 |
| **Mean across hours** | **20** | **369.249** | **479.676** | **545.177** | **529.240** |

Moving won 4 and lost 16 against fitted. Against median it won 8
and lost 12. No ties. It cost 175.928 and 65.501 ms against the
two controls, where a gain of at least 10 ms was required.
Moving did land within 100 ms twice (ranks 1 and 16), fitted once
(rank 16) and median never.

### Could one hour or a clock choice explain the loss?

- Removing hour 12 reduced moving error to 413.482 ms. Fitted
  still gave 372.047 and median 396.747. Across all nine single-hour
  omissions with refitting, moving lost by 41-244 ms to fitted
  and 17-143 ms to median.
- Rotating only the horizontal estimates out of time gave equal
  or smaller errors in **13 of 19** shifts. Rotations overlap and
  give no independent replications.
- Each separate change to 2 or 5 m/s, or to 0 or 250 m error,
  passed the internal consistency checks. No test interval
  reached 200 ms width or less. No estimate changed. Using
  the pressure origin 0.641 s earlier gave 545.208 ms.
- At B offset changes of -110 and +110 ms moving lost to fitted by
  132 and 217 ms. At -50 and +50 ppm it lost by 871 and 135 ms.
  It lost to median in all four checks as well.

### What if one track has minute positions?

After the primary result we [wrote a separate comparison](https://github.com/ivanbaluta/whales2human/blob/918b6bef49bcd4d18f8fabe6702144f8c2703268/experiments/range-at-click/minutes.md)
before scoring it. The same archive supplies 1,257 minute positions
on A and none on B. Substituting only A covered all 20 starts.
The median position change was 208 m, the median absolute change
in separation 115 m. The maxima were 456 and 419 m, both at rank 16.
Estimated delay changed by over 100 ms in 5 of 20 cases.
The mean error fell by 16 ms to 529 ms, still above both constants.
The two tables may share processing. Neither gives verified truth.

### All later comparisons

Ranks follow B time. H is the interpolated horizontal gap. Upper
is the outer upper limit. Width is the delay interval width. The
last three columns are absolute errors.

| Rank | Hour | H (m) | Upper (m) | Width (ms) | Fitted (ms) | Median (ms) | Moving (ms) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 7 | 669 | 5656 | 3377 | 120.1 | 104.4 | 67.8 |
| 2 | 8 | 725 | 7482 | 4970 | 351.2 | 642.2 | 463.3 |
| 3 | 8 | 725 | 7531 | 5002 | 350.3 | 641.2 | 462.3 |
| 4 | 8 | 725 | 7762 | 5152 | 351.5 | 642.4 | 463.5 |
| 5 | 12 | 1935 | 5017 | 3272 | 259.0 | 547.0 | 1172.8 |
| 6 | 12 | 1875 | 6325 | 3975 | 369.6 | 630.1 | 1196.7 |
| 7 | 12 | 1866 | 6513 | 4057 | 437.1 | 688.0 | 1241.4 |
| 8 | 13 | 1015 | 4118 | 2728 | 122.8 | 413.8 | 427.9 |
| 9 | 13 | 1014 | 4164 | 2738 | 127.5 | 417.8 | 431.1 |
| 10 | 13 | 1013 | 4210 | 2768 | 130.9 | 421.2 | 433.7 |
| 11 | 13 | 1000 | 4727 | 2995 | 237.4 | 514.6 | 518.7 |
| 12 | 13 | 999 | 4775 | 3027 | 243.3 | 520.5 | 523.8 |
| 13 | 13 | 998 | 4821 | 3058 | 248.8 | 526.1 | 528.7 |
| 14 | 13 | 994 | 4962 | 3113 | 278.6 | 548.6 | 549.0 |
| 15 | 13 | 993 | 5012 | 3095 | 310.0 | 569.2 | 568.8 |
| 16 | 14 | 721 | 3104 | 1978 | 50.8 | 235.4 | 56.0 |
| 17 | 14 | 554 | 4175 | 2746 | 225.5 | 515.8 | 223.6 |
| 18 | 14 | 550 | 4273 | 2769 | 250.0 | 537.3 | 245.6 |
| 19 | 14 | 366 | 7849 | 5071 | 889.9 | 613.4 | 1001.7 |
| 20 | 18 | 818 | 3297 | 2058 | 822.7 | 543.0 | 657.1 |

### What this rules out

Retire this straight-line interpolation as an improvement on this
recording. The result leaves horizontal motion, clock error,
indirect paths, a third whale and incorrect links in play. Both
tags were in a sonar study. Excluding those exposures at the tag
level leaves no encounter. We have no identified source or
[listener response](../../theories/current/listener-summary.md).
The next test needs frequent simultaneous positions for **both**
tags with error estimates, independent clocks and direct arrivals.

## Replay

Use Python 3.12 in a fresh environment and an external directory D.

1. Use [the two T-505 inputs](../README.md#t-505-norwegian-pressure-time),
   Tiago A. Marques and the tag teams' [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)
   and Wensveen et al.'s [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags).
   No separate data license identified. Keep the originals local.
2. Add [experiment_clean.RData v1](https://osf.io/download/6ac6e69e73f202a07cf7ce6f/?version=1)
   as `D/S2648R/experiment_clean.RData`. Credit Burslem, Miller and
   Isojunno for [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals),
   CC BY 4.0, and @codeproger for the [table reader](../tagged-course/norway/table.py).
3. The [plan](plan.md) gives the three derived intervals and time
   anchors. Credit Kvadsheim et al. for [S300F](../../SOURCES.md#s300f-norwegian-depth-plots),
   the 3S field, tracking and annotation teams, and @gulldan for the
   [schedule](../click-imprint/review.md). No PDF download, manual
   clicks or code from the two earlier branches required.

```sh
python -m pip install numpy==2.2.6 pandas==2.3.3 xarray==2025.6.1 rdata==1.1.0
python -I experiments/range-at-click/test_method.py &&
python -I experiments/range-at-click/run.py "$D"
```

Expect eleven tests, `Decision fail` and minute means of 369.249,
479.676, 545.177 and 529.240 ms. Warnings about POSIX classes
refer to using numeric seconds. The replay checks file digests and
time grids. A separate implementation using a tree search for
rhythms and direct reads of the position vectors reproduced the
comparison, omissions, sensitivities and minute check.
