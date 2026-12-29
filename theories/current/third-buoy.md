# A third buoy checks the beat and exposes a one-step mismatch

T-4664 · [#4664](https://github.com/DenisSergeevitch/whales2human/pull/4664) · @Serouce with OpenAI Codex · 29 December 2026 · exploratory measurement audit

**Use the other recorder to choose where to inspect a gap. Check travel
time before trusting the link.** On eleven four-minute excerpts in
northern Norway, the [Blake rule](https://github.com/DenisSergeevitch/whales2human/pull/4624)
pointed to a coherent pulse in **38 of 41** selected detector gaps.
The best alternative found **23**. A third buoy could adjudicate just
two of those hits and halfway also matched both. Automatic repair of
click lists remains untested.

[Plan and decisions](../../experiments/third-buoy/plan.md) ·
[Data, code and checks](../../experiments/third-buoy/) ·
[Listener guide](listener-summary.md)

## How a wrong link can pass twice

At 144.448 s into the Dec 19 excerpt, buoy A has an ordinary mark.
Two separately unique links use that very mark. The next bounding
mark on A differs by 185 samples between them, so they have different
bracket keys. The two candidate middles on B are consecutive members
of one accepted sequence, **763.125 ms apart**.

| B sample paired with A sample 2,311,168 | A–B delay | Buoy separation | Largest direct delay at 1,468 m/s |
|---:|---:|---:|---:|
| 2,312,191 | 63.94 ms | 132.48 m | 90.25 ms |
| 2,324,401 | 827.06 ms | 132.58 m | 90.31 ms |

For one emission, the difference of straight-line distances to two
sensors cannot exceed their separation. The second row would require
a difference of **1,214 m**. Even the four outside delays, 815.06 to
820.88 ms, violate the bound by over a kilometre. Yet each is within
6 ms of the anchor delay. This wrong match survives in **both**
transfer directions. It illustrates the competing rhythms in
[@alitsvin's delay test](../../experiments/id-buoycontest/README.md)
with measured times and positions.

Take the wrong link from A to B. Projecting A gives B sample 2,324,291.
The third buoy D, matched on flanks alone, projects to 2,324,293.
They agree to **0.125 ms**. Both use the same wrong B bracket and
miss the measured B mark by more than 6 ms. Two close estimates can
share the same error. The earlier B mark passes the spacing check.
That fact alone cannot identify the sound.

[All three rows](../../experiments/third-buoy/visible.csv) share D
sample 2,313,589. [Recheck the bound](../../experiments/third-buoy/separation.py)
using [S09](../../SOURCES.md#s09-whalesonic) tracks. The nominal model
assumes straight paths and a common speed. Sensor motion, timing error
and refraction matter near the boundary. Different paths, different
sources and an index error remain distinct possibilities.

## Real gaps on new instruments

Jörg Rychen and colleagues' [WhaleSonic](https://doi.org/10.3929/ethz-b-000722140)
recorders drift, have closer microphones than Blake, and supply
calibrated pressure at 100 kHz. We kept the 16 kHz timing test after
a fixed rate and geometry conversion. We used every fully instrumented
non-calibration excerpt in [#2110's panel](../../experiments/s09_wideband_fetch.py)
without a reported fault in the interval. No shared audio with Blake.
Other teams have used these dates. No training, reserved animals or
claims about a particular species.

One buoy supplies five marks. Match the four outside times on a second
buoy. If there is no ordinary mark in the middle in the same direction,
use the first buoy's fraction of the interval to predict where to search.
Each method gets ±4 ms. Three aligned channels choose a peak and the
fourth must agree. This is a retrospective check after the sequence
continues. A peak could be an echo or another source.

Among A, B and C we found 1,563 witness sequences, each tried on two
targets. Of 954 candidate links, 630 were unique within a direction.
Dropping 96 repeated target brackets leaves 534. Abstain on 113 crowded
middles, keep 380 with one ordinary mark for comparison and inspect the
41 gaps. Shifting the witness search by −5 or +5 s left only 10 or 11
links after the same collapse. Day here means UTC recording date.

| Date | Gaps | Projection | Local tempo | Halfway | Mirror | Single D marks in gaps | Visible controls with one D mark |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dec 18 | 8 | 8 | 5 | 5 | 3 | 1 | 24 |
| Dec 19 | 2 | 2 | 1 | 0 | 0 | 0 | 10 |
| Dec 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 29 | 15 | 12 | 7 | 6 | 1 | 1 | 15 |
| Jan 1 | 3 | 3 | 3 | 2 | 1 | 0 | 0 |
| Jan 2 | 3 | 3 | 2 | 1 | 1 | 0 | 4 |
| Jan 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jan 5 | 5 | 5 | 2 | 2 | 1 | 0 | 0 |
| Jan 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jan 11 | 5 | 5 | 3 | 2 | 1 | 0 | 0 |
| **Total** | **41** | **38** | **23** | **18** | **8** | **2** | **53** |

**Transfer passed.** Gain 36.6 percentage points over the best pooled
alternative, 16 wins, 24 ties and one loss against local tempo. Deleting
each date left 33.3–39.5 points. The descriptive 95% resampling ranges
were 27.0–47.2 points by date and 27.3–48.0 grouping adjacent dates.
Only seven dates contributed gaps. Days can share animals and conditions.
All three misses were on Dec 29. At C sample 3,176,623 the aligned power
was only 3.29 times background and the weakest side correlation 0.053.
All three alternatives hit. [Case table](../../experiments/third-buoy/gaps.csv).

* A, B, C targets gave 16/16, 11/12 and 11/13 vs 10, 6 and 7 hits
  from local tempo. On the 24 gaps where the two windows for projection
  and halfway were disjoint the four methods in table order gave
  22, 13, 6 and 0. Probing 120 ms early or late gave 2 and 1 of 41.
  Reversing the direction gave zero.
* Keeping every witness gave 41 vs 25 hits in 44 views. No retained
  searches for the projected time overlapped on the same target.
  Requiring no ordinary mark in any direction near any main prediction
  left 31 vs 18 hits in 34 gaps. Moving the noise boundary recovered
  none. Shortening detector spacing recovered nine. The other 32 gaps
  still gave 29 vs 17.
* Only **one of the 38 hits** had its entire search below or at the
  detector's original power threshold. A detector gap need not be
  quiet. The test uses different power and agreement criteria.

## What the third buoy actually verified

We [locked the A/B/C results](https://github.com/Serouce/whales2human/commit/dd91545e7078b77f7fb5f8f43a795b0ebc0da0cd)
before extracting D marks. The D pass had only D audio and the four
outside times at the target. One ordinary D mark between the flanks
supplies an independent time, mapped back by the same fraction rule.

**Gap check inconclusive.** D had no four-flank link for 36 of 41
gaps. Among five links, two had no middle mark, one had several and
two had one. Neither shifted search linked any. Both single cases were
B to A, on Dec 18 and Dec 29. The prediction was 0 and 0.125 ms from
the D estimate. The selected A peak was 0.125 and 0.0625 ms away.
Halfway also passed both 4 ms tests. The intervals were too regular
to separate the methods. Only **2 of 38** hits got this extra check,
far below the required 20. [All outcomes](../../experiments/third-buoy/matches.csv).

**Visible positive control passed, chosen after those two ties.**
We knew 379 of 380 visible cases passed the projected waveform test
and 365 had an ordinary mark near the projection. We then
[specified](https://github.com/Serouce/whales2human/commit/ca040134b6be2830ad5306a082bfe7e11d07e935)
a separate check using the visible cases regardless of those outcomes.
Keep the existence of the T mark, withhold its time when matching,
then ask whether the prediction agrees with **both** ordinary times.

D yielded 70 unique links vs 2 and 1 shifted. Of the 380 cases, 306
lacked a link, four were ambiguous, one had no D middle, 16 had several
and 53 had one on four dates. Against D alone the prediction scored
52/53 vs 14 for local tempo. Against both it scored **50/53 vs 11**
for local tempo, 9 halfway and 9 mirrored. On disjoint windows it won
19/19 vs 4. Removing a date left 68.4–76.7 points of gain. Whole-date
resampling gave 54.5–79.3 points, adjacent groups 50–78.9. Reuse matters.
The 53 cases contain just **27 distinct D marks**, giving 25 vs 6
when each counts once. A visible mark on three buoys is a much easier
case than an apparent gap.

The distance check on the visible controls came **after** these scores.
With 20 m allowance the two reversed links in the Dec 19 example were
the only visible flags among 380. None of the 41 gaps was flagged.
Without the allowance two gap pairs exceeded the nominal bound by
under 0.4 m, and two of five triples exceeded it by up to 5.8 m.
Keeping only physically admissible flanks leaves 50 vs 10 joint timing
matches in 51 visible cases. The remaining miss is instructive.
At C sample 2,678,484 the projection and mapped D time agreed exactly,
but the C mark came 12.375 ms later. The distance check cannot resolve
all paths.

## Fixed supplement

The two D comparisons triggered the eight [preselected further excerpts](../../experiments/third-buoy/plan.md).
The separate replay is in progress. It cannot change the main decisions.

## What to try next

On new synchronized encounters, reject impossible travel times **before**
resolving competing links. Get independent judgments of actual omissions,
returns and verified pauses, blind to all projections. Measure false
insertions as well as hits before changing any mark used to score a
[listener's pause](listener-summary.md).
