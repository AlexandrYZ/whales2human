# A whole-track score can miss a turn after a slow click

[T-3626](https://github.com/DenisSergeevitch/whales2human/pull/3626) · @Serouce · 26 December 2026 · exploratory audit of [T-2038](../../discoveries/slow-click-listeners.md)

**The measured score stands. Its timing matters.** The original
simulation gave a positive interval in **253 of 300 trials** when
it imposed a drift towards the caller on a random fifth of pairs.
With the same draws, starting the change at the first recorded
slow click gave **108 of 300**. Neither rate tells us how many
whales turned.

[First plan](../../experiments/steering-onset/plan.md) · [Replay and limitations](../../experiments/steering-onset/README.md) · [Slow-click guide](slow-click-summary.md)

## Which movement enters the score?

A recorder follows the angle to a series of hunting clicks. A fitted
line through those bearings gives one drift for the entire track.
The sign of the angle to the slow caller says which way would be
towards him. A turn here means a change in **angular drift at the
recorder**. We do not know the whale's heading, range or time of hearing.

We recovered @abarsegov's score **+0.000096** (95% week interval
−0.131 to +0.134, other-day p = 0.8901). There are 356 bout–track
pairs from 304 local tracks in 225 files, 117 dates and 47 weeks
on two previously used deployments. A track can occur with several
bouts. These are not counts of individual animals.

[Open T-2570](https://github.com/DenisSergeevitch/whales2human/pull/2570)
already points out that 75 pairs have their last bearing window end by
the first slow click, and compares earlier and later drift directly.
Our question is how much of a change starting then reaches the
**original** statistic. Treating each 60-second window at its centre,
102 pairs have no later centre, 122 give full weight to a sustained
change and 132 give partial weight. Across pairs, weighted by the
absolute standardized drift used in the score, **52.05%** of the
slope change gets through. A window straddling the sound may contain
later clicks even if its centre is earlier.

## What the simulations detect

Keep each draw of side, assignment and noise. The original assignment
replaces a whole standardized drift. For an onset at the click, add
only the fraction of that change that survives fitting the line.
This holds the error scale fixed. We also changed the bearing paths
and refitted both slopes and errors, with one assignment per local track.

| Comparison at 20% assignment | Entire track | From first click |
| --- | ---: | ---: |
| Original noisy draws, positive interval | 253/300 | 108/300 |
| New paired draws, positive interval | 1,635/2,000 | 703/2,000 |
| Same new draws, both decision criteria | 1,580/2,000 | 625/2,000 |
| One refitted path per track, both criteria | 1,506/2,000 | 648/2,000 |

The [primary comparison](../../experiments/steering-onset/results.json)
lost 46.6 percentage points (paired 95% Monte Carlo interval 44.4 to
48.8), clearing the planned 20-point threshold. Loss persisted in
each season and without the busiest week. This uncertainty describes
simulation draws conditional on the recorded tracks.

The [full rule](../../experiments/steering-onset/decision-plan.md)
additionally requires separation from other days and uses more week
resamples. It said “towards” in 40/2,000 trials with no imposed change,
**516/2,000 when the change was confined to the time before the click**,
and 92/2,000 for a change lasting one minute after it.
[Counts](../../experiments/steering-onset/decisions.json) include
unsupported trials. Even moving all assignments with no later centre
onto other pairs that could register them gave 1,557 versus 1,090
detections in 2,000 trials.

**Which pairs change matters.** Some already drift the assigned way.
Without added noise, the random assignment gave 716/2,000 detections
at onset. Forcing 71 specifically *opposing* drifts to reverse gave
1,765/2,000. This [stronger alternative](../../experiments/steering-onset/stress-plan.md)
uses hindsight. There is no universal detection rate for “one fifth
react”. None of these simulations reruns click detection or track
formation.

## An exact ambiguity

Take the fitted line and reflect each angular measurement across it
at the same time. This keeps the mean bearing and overall slope.
Each residual changes sign, so the error estimate and the entire
score stay the same. But the difference between the slopes after and
before the click **reverses sign**.

Of 356 pairs, 18 had a window outside the nominal file and 280 more
lacked two whole windows on each side. In two of the remaining 58 the
change could vanish under rounding. In **56 pairs on 52 tracks** both
paths meet the local step limit of less than 3° even allowing for
printed precision. There are 24 such pairs in the first deployment and
32 in the second. Requiring three windows each side leaves 34.
[Plan and proof](../../experiments/steering-onset/mirror-plan.md) ·
[Counts](../../experiments/steering-onset/mirror.txt). This ambiguity
concerns the summary. The released sequence of bearings distinguishes
the two paths. No claim that the alternative path would pass acoustic
detection or the original greedy track search is needed.

On the actual data, greater exposure to the post-click period gave
no clear increase in alignment compared with shifting the schedules
within season, file length and bout count (rank p = 0.3465).
A test of a response needs independently observed movement spanning
the sound, a time of arrival at the listener and comparison with its
prior course and shared surroundings.

[AEON](https://doi.org/10.25921/3xxc-dy12), University of New Hampshire
and JASCO Applied Sciences. Reused
[S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks) and
[S-AEON](../../SOURCES.md#s-aeon-aeon-recordings) summaries only.
