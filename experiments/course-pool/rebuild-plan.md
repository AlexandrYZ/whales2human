# One contribution per local track on reconstructed inputs

27 December 2026, @rocketmandrey with OpenAI Codex. [Step 1](bounds.txt)
found 32 forced rows in each release with the fallback for more
than 18 vertices. Before rebuilding the input minutes or scoring
the change, fix these rules. This checks the post hoc pooled
comparison only. Leave the planned A and B tests untouched.
No fresh holdout, no claim of a live forecast. We expect one
contribution per track to raise the recent-neighbour coefficient.
A smaller effect or the opposite sign is possible.

## Inputs and units

Use [hashes](second.sha256) and [the first list](inputs.sha256).
[SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
UNH, JASCO and NOAA NCEI, [2020](https://doi.org/10.25921/0ysj-0c90),
[released T-2986 detections](https://github.com/lemonleks/whales2human/releases/tag/whale-minutes)
by @lemonleks and [T-1522](../../discoveries/group-keeps-course.md)
by @abarsegov. Original terms apply. All first-season forecast
dates in the public table are at Blake Escarpment. Use every
Blake recording named in [the first-season manifest](../adeon/season-files.csv)
with four distinct channels 1–4, matched by device and UTC recording
start to BLE2017-501 or BLE2018-508. Exclude dates of 508 outside
11 June to 3 November 2018 inclusive per neighbours.START and LAST.
Keep previous files, even if they supply no forecast, for older
course. Report unavailable files. Keep all views on the recording
start day. No new sound. No biological identities inferred.

Read the matching Parquet files with hashes in [inputs.csv](../coda-hunters/inputs.csv).
Use their released unnormalised vectors (another fit of the array,
including later recordings), not the supplied track labels.
Read float32 second, loud, x, y, up, alike into fields 0,1,2,3,4,7
of the 10-column detector array, zero elsewhere. Ascending unique
seconds, no clock offset. Verify counts against T-2986 recording
summaries. Use floor(seconds / 60) complete minutes in each file,
zero-based. This substitutes released duration for original
noise-vector length. Require 100 to 75 × max(540,seconds+1)
detections inclusive as in the earlier local reconstruction.

## Track and window rules carried over

Use the pinned [lander.whales](../adeon/lander.py#L479-L588)
unchanged at 868 m, identity transform, up = (sin a cos b,
sin a sin b, cos a) for tilt a and direction b in degrees
(1.8, −154 for 501 and 1.7, −113 for 508). At 8 kHz require
SNR >9, correlation >.4, vector norm within .12 of one
(strictly), at least 30 retained marks and looseness 1.5.
Candidate echoes have lag <1.25 s, elevation gain >1.5°,
horizontal separation scaled by cosine of mean elevation <4°.
Seek matching delay slopes −2 to +2 ms/s in .25 steps over
±12 s. Require delay mismatch <2.5 ms and absolute lag change
≤2.5 ms + 2.1 ms/s times separation, scaled bearing difference
≤3.75°, elevations within 4.5° and 6° for direct and echo.
Require ≥6 other supports and ≥30% of local density (±12 s,
scaled bearing <2.25°, elevation <3°). Greedy non-reusing
pairs by decreasing support, earlier-link components over 40 s
with at most six qualifying links, average slope mismatch
<4 ms + .4 ms/s times separation, scaled bearing <3.75° and
elevation <4.5°. Keep components with ≥15 pairs. Attach spare
non-echo arrivals within 15 s and 1.95° of the closest fitted
track (9-mark running medians). Fit full-track angles with
15-pair and delays with 5-pair centred medians, interpolate,
use horizontal range from the direct and surface path at
1,500 m/s as in the corrected source. No later echo veto.
Require ≥60 clicks, median gap >.4 s, >40% of gaps within
.12 log units of a local seven-gap median.

Use [heading.read](../adeon/heading.py#L60-L76) pair rules.
Overlap ≥20 s, median 3D separation ≥5° at 25 inclusive,
equally spaced times. For both directions, in 60 s blocks
from common start through common end (last block full width),
compare B times in the block to A times with ±3 s padding.
Use blocks with ≥20 of each. Maximum number in any two adjacent
4 ms lag bins from −2.6 to +2.6 s divided by B count must be
<.25 (zero if no eligible block). This pairing and the initial
track fits use whole recordings.

Issue at even k from 2 through count−2. Earlier minutes are ordinary
[sideways](../adeon/heading.py#L23-L45) fits in all files begun >0
and ≤90 minutes before file start at the site, and in this file at
indices below max(0,k−4). Recent minutes and follow-up use
[strict.windows](../adeon/strict.py#L17-L45) on the last four minutes
up to k and next two minutes, smoothed separately by 15 paired bearings
with at least 8 pairs on that side, interpolated over times. All
minutes need ≥12 marks spanning >42 s and horizontal range median
strictly 250–3,500 m. Ordinary range uses ±60 s around the minute,
strict past adds a cutoff strictly before issue−4 s. Follow-up
uses range in (−120,−4) s relative to issue. Require ≥8 marks in
strict range windows. Fit an angular line at centred click times
three times, retaining absolute residual <3 times (1.48 × median
absolute retained residual + .000001 radians), stop on fewer than
8. Accept with ≥8 inliers and absolute angular slope times range
≤3.5 m/s. Error is the final residual scale times range divided
by the square root of the sum of squared centred times on retained
points.

B needs ≥2 recent minutes and ≥1 follow-up. At least one recent
neighbour A and one older track each need ≥2 minutes. Only use
segments meeting the two-minute minimum. For each minute take
lateral axis q = (−sin bearing, cos bearing) at the intercept, speed
v, weight w = 1/(error² + .49). Form sums M = Σwqqᵀ, b = Σwvq over
a segment's n minutes. Solve (2.16 I + Σ M/n)u = Σ b/n and project
on B's last recent axis.

* Original rule uses all eligible earlier segments, including B,
  and recent segments of every separated neighbour. Give each
  eligible segment its own divisor n.
* Revised rule uses exactly the same segments, but for parts of one
  track in this file sum M, b and n before division. Keep all other
  files separate. Never merge two identities or restore an ineligible
  part. Assert identical estimates on every unexposed row (tolerance
  1e−10).

## Decision and checks

Compare the [same partial cosines](plan.md) conditioning on B's own
last and mean recent speed, plus the respective pool, using mean next
speed and projected recent neighbour vector. Clip each scalar to
±2.5. Also give own only and older in place of the pool. Show the
parent's alternative denominator (product of population standard
deviations instead of RMS) as a diagnostic. Verify the original
calculation by the pinned table function. Report counts, overlap
by (file,second) with the range-corrected table (cap by smaller
count per origin), largest absolute change in the projected pool
(tie by file, time, B), per-date exposures, all single-date
deletions and leaving out 9–11 September 2018. No claim of matching
B identities to the parent.

Require ≥100 reconstructed cases, ≥6 dates, ≥20 repeated rows or
stop at coverage. Resample dates with replacement 10,000 times,
sorted dates, NumPy default_rng(1522), same draws in both arms,
refit projections in each draw, report linear 2.5% and 97.5%
quantiles of both and their difference. Omit singular draws and
report count. Call a shift material only at |change| ≥.03 (about
half the reported first-season interval half-width) and paired
interval excluding zero. State if either pool's interval excludes
zero. A failure cannot show equivalence. Independently recalculate
from identified per-minute contributions.

## Additional structural check, after seeing step 1

Drop the fallback in a labelled post hoc check. All vertices outside
E can be included in S for minimising repeats. Adding such a vertex
preserves any previous focal choices and adds no early neighbour to
them. For the maximum include every vertex. This checks all 16
fallback origins too. Do not infer an exact count on the original
rows from the reconstruction.
