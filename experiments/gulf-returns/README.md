# How much of the earlier pace forecast survives a returning whale?

28 December 2026 · @ormeilu with Codex · [#4371](https://github.com/DenisSergeevitch/whales2human/pull/4371) · exploratory audit of
[T-2560](../../discoveries/pace-of-the-hour.md#what-it-means) ·
[Plan](plan.md) in `c59d4a4672` · [Scores](results.txt)

**With a gap of at least half an hour, four possible returns reverse the
gain.** Removing the earlier track closest in pace to each target saves
1.42% of the squared error. Removing one other possible earlier track per
target costs 4.28% instead. Only four target tracks qualified. We cannot
tell which histories actually belong to those whales.

**Including short gaps, the forecast is harder to break.** In 257 forecasts
of 64 tracks the error falls by at least 7.11% under our separation rules
with the fitted models held fixed. That lower bound loses to a wrong-date
control (10.50%) and drops to −21.07% without the busiest run. The two
[planned robustness checks](plan.md#source-constraint-and-score) fail.

## Why an array

In [T-2666](../../discoveries/pace-hours-apart.md), each pair comes from
one microphone. Two clicks can differ in pulse spacing even on one track.
[#4085](https://github.com/DenisSergeevitch/whales2human/pull/4085) estimates
the fraction of repeats from that spacing. On its own the microphone gives
no pair of positions to compare with the distance an animal could swim.
For each of those 3,250 comparisons separately, the motion evidence allows
one source. Requiring motion alone to rule out a return leaves no score.
This says nothing about the actual number of animals in the collection.

The [earlier array study](../gulf-pace/hours.txt) in the same Gulf gives a
way to test the method. Four hydrophones on a vertical line measure angles
from arrival delays. Suppose A and C were heard together at two elevations
and later we heard B. If A and C were different animals, at most one could
have been B. Even then we cannot say which. Several successive tracks could
all be B. Dropping the nearest pace once can miss that possibility.

We required sustained separation on measured windows, the fixed and moving
echo checks, and no crossing on common observations. Connect every such
pair. The fewest colors that keep linked tracks apart give the minimum
number of sources consistent with those constraints. We allow any bridge
between separated tracks across a gap. Without range, elevations cannot
supply an endpoint speed test like the one tried on
[Atlantic tracks](../two-ends/README.md). These are **conditional counts**.
No new waveform inspection verified direct paths. One missed echo, a
swapped track, another species or a split beam could break the premise.
The tracker itself uses interval continuity. The elevations give another
measurement, with no independent check of identity.

## What was predicted

First we rebuilt the published earlier-track comparison from the nine tables.
The result matches, 540 moments on 137 targets on 22 start dates, slope
+0.590 and 24.29% error saved. That comparison uses whole-deployment
centering and a retrospective track filter. The following test changes
eligibility, controls and grouping together. Differences from 24.29% cannot
be assigned to identity alone.

After at least eight minutes of measured history, predict the target's
mean log interval around 15 minutes ahead. Compare its recent and overall
pace, elapsed time, elevation and local track count with the same model
plus earlier pace. All contributing earlier tracks must already have ended
before the target began. The gap is between track centers, not verified
silence. We allowed for the minute windows and six-minute linking delay.
Censoring future target marks or inserting a mark at the cutoff left its
history unchanged. The presence of a track and its continuation still
condition what we can evaluate. Timing at an animal, its own movements,
audibility and prey were never measured here.

Of 8,468 grid points on 1,010 tracks, 6,104 lacked target history, 883 lacked
two earlier tracks and 1,093 lacked follow-up. Of 388 remaining moments,
131 had no verified separation under our rules. The minimum was **two** at
119 moments, **three** at 59, **four** at 38, **five** at 26 and **six** at
15. The parent pair screen alone gives at least two at 286 moments. With
no trusted angles, none of the 388 requires two under this model.

The 257 scored moments use 250 earlier tracks in 16 files on 13 UTC dates.
255 moments come from Canyon 2018 and two from Canyon 2019, none from Slope.
We held out each of five consecutive runs of dates across both arrays.
Each target gets one vote. The run beginning 17 September 2018 contributes
29 of 64 targets. The ranges omit each run's losses in turn without refitting.

| Earlier input at evaluation | Error saved | Omit one run | Gap ≥30 min |
| --- | ---: | ---: | ---: |
| Drop nearest pace, as in training | +30.41% | +13.85 to +38.14% | +1.42% |
| Keep all | +30.51% | +13.58 to +38.47% | +3.26% |
| Remove one disjoint possible return per target | +24.67% | +5.88 to +33.13% | −4.28% |
| Worst per target | +7.11% | −21.07 to +21.58% | −33.82% |
| Best per target | +44.20% | +31.24 to +51.38% | +19.24% |
| Cycle inputs across runs | +10.50% | −15.93 to +19.53% | +3.20% |

For each B we removed every possible subset of earlier tracks that could
all be B under the angle constraints, keeping the choice consistent across
its moments. The two extremes bound the result from outside. They can
assign one history to several targets. The disjoint check instead uses
each track at most once. Both stress tests use outcomes to choose removals.
Neither estimates the probability of a return. Training still drops the
nearest pace. A positive bound on this fixed model need not survive
relabeling training data. Cycling is a single diagnostic that can recycle
a short run many times. It gives no significance level.

## The four long-gap cases

All earlier tracks had to end ≥30 minutes before the target's first center.
All four cases require at least two earlier sources under the strict rule.
Here is one simultaneous assignment of returns allowed by the constraints.
The separated pair in each row shows why another source must remain.
Track numbers are local to the deployment.

| Canyon date | Possible return | Gap, min | Separated earlier pair | Forecasts | Baseline loss | Drop nearest |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| 2018-07-03 | 91 → 101 | 44 | 88 and 89 | 2 | .000839 | .000818 |
| 2018-07-04 | 146 → 148 | 64.5 | 139 and 144 | 1 | .012814 | .013930 |
| 2018-07-12 | 456 → 463 | 57.5 | 459 and 460 | 4 | .002731 | .004762 |
| 2019-12-14 | 52 → 53 | 68 | 49 and 52 | 2 | .006138 | .002691 |

The last target alone carries the small nearest-pace gain. Without that
run the model loses 19.08%. The disjoint assignment raises total loss
from .021788 with all earlier tracks to .023485 against .022522 for
history and context. This is a counterexample to a guarantee about these
tracks. It does not show that those four returns occurred. The next test
needs independently identified animals through the gaps and more runs,
with target movement and shared conditions observed before any proposed cue.

## Reproduce

From the repository root with Python 3.12.13 and NumPy 2.5.5 as tested,
no network, downloads or manual choices:

```sh
python3 -I experiments/gulf-returns/audit.py
python3 -I experiments/gulf-returns/check.py
python3 -I experiments/gulf-returns/test_graph.py
```

The [audit](audit.py) checks [nine SHA-256 values](../gulf-clock/inputs.sha256)
and prints [the complete run totals](results.txt). Add `--details` for every
scored target, its candidate IDs, errors and disjoint links.
A [second implementation](check.py) reconstructs endpoints from the measured
minutes, solves normal equations and enumerates possible returns by bit sets.
It agrees on both sample sizes and all four nearest, untrimmed and extreme
gains in both panels. [Brute force](test_graph.py) checks minimum colors
and every possible removal on all 1,099 labeled graphs of one to five nodes.
Codex committed the plan locally before scoring and ran both calculations before opening the draft. They share source tables and author.

[Source S2567P](../../SOURCES.md#s2567p-gulf-pace-tables), tracking and echo
summaries by @abarsegov from [S1812G](../../SOURCES.md#s1812g-gulf-receivers),
BOEM, Cornell University and Woods Hole Oceanographic Institution (2023),
[NOAA NCEI](https://doi.org/10.25921/5zsb-7z22). All
[dates and simultaneous views](../gulf-clock/plan.md#dates-in-scope)
were already used. No new audio or independent encounters. See the
[listener guide](../../theories/current/listener-summary.md) and
[shared conditions](../../theories/current/together-summary.md).
