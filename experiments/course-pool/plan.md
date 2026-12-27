# Does the pooled course really count each track once?

27 December 2026 · local exploratory audit · @rocketmandrey with
OpenAI Codex. Before deriving any multiplicity counts or revised
scores. The [reported results](../../discoveries/group-keeps-course.md#why-passing-was-not-enough)
by @abarsegov, example CSV rows and code are known. We have used
the same Blake dates to study newcomer forecasts. This is a
possible correction of the central control in [T-1522](https://github.com/DenisSergeevitch/whales2human/pull/1522).
[T-2289](../pooled-course-power.md) assesses its sensitivity to
attention and [T-2714](../forecast-equal-days/README.md) changes
date weights. Neither operation reconstructs a pool with exactly
one contribution per track. [T-3642](../../theories/current/next-way-elsewhere.md)
is a different procedure.

## The distinction

At each forecast the earlier course and recent neighbours are
combined. The text claims each track counts once. A neighbour that
contributes in both periods might be counted twice. That could
let the control absorb more of the association of recent neighbours
with B's next two minutes of sideways motion. Conversely a repeated
estimate of a persistent group course could help without copying.
A track here is the **same within-recording index** throughout.
No matching of identities across recordings. We test the calculation,
not whether anyone heard a click. There is no claim of an absent
listener response.

## Step 1. A direct check on the published rows

Use [these hashes](inputs.sha256) at `6ad8f8c69`. Reuse
[SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
via @abarsegov's derived tables (UNH, JASCO and NOAA NCEI,
[2020](https://doi.org/10.25921/0ysj-0c90), original terms).
Use every released first-season row in season-forecasts.csv
and then [the range correction](../adeon/range-fix.md) separately,
same dates and local track numbering, with matching season-windows
and the common season-pairs. Report all days and count distinct
recordings, issue times and rows. Reproduce pooled partial r
+.023 on the published 432, +.039 range-corrected, and +.013
and +.023 respectively with later-forecasts appended. Stop on
discrepancy exceeding .0006. No per-track first-season bounds on
the later tables, which lack the same minute-level releases.
Do not mix in the [echo sensitivity](../adeon/echo-check.md).

For the partial r, clip each scalar to ±2.5 m/s after projecting
the two components of recent neighbours on the printed focal
axis. Remove least squares projections of that value and the
printed next speed on own last, own mean and pooled with no
intercept. Take the cosine between residuals. Give own only
and own plus older as reference. No outcome enters any bound.

At each distinct (recording, second) use all r rows, in file
order. [season.py](../adeon/season.py) sets STEP to 60 before
importing [strict](../adeon/strict.py). Let k be second/60, even
from 2, leaving at least two full minutes. The graph is every
unordered pair in [season-pairs](../adeon/season-pairs.csv),
including pairs with a small horizontal difference. The original
rule required median 3D separation ≥5° over 25 points of ≥20 s
overlap and both copy fractions <.25. The [writer](../adeon/heading_tables.py)
includes every such pair independently of speed fits. Older
current-file contributors E have at least two ordinary finite
speeds in minutes numbered strictly below max(0,k−4), from
season-windows. The active set S has at least two finite
strict past estimates within the last four minutes or since
recording start. Ordinary speeds need not be strict. The
identity of S is missing. Do not fill it from ordinary speeds.

Enumerate every subset S of vertices incident to a pair. Each
printed focal B is in S and has a neighbour in S. All S neighbours
of B contribute in the recent part. If any of these is in E,
the [pool](../adeon/season_checks.py#L25-L48) sums two separately
normalised contributions for it. For each S compute the counts
of eligible B with and without such a neighbour. If fewer than r
are possible discard S. The smallest forced duplication count for
that S is max(0, r minus the count without), the largest possible
is min(r, count with). Take extrema across S at each issue then
sum. For over 18 vertices use the weaker bounds obtained by
constraining B only by its incident edges. Allow any vertex with
a neighbour outside E to escape duplication, and any with a
neighbour in E to have it. Report fallback counts. This relaxation
deliberately omits speed values, continuity and assignment
constraints across times. Also give the weaker bounds everywhere
and an explicit forced example, earliest by day, recording, second.
Zero through minute four is a required negative control. Any
positive lower bound refutes "each track counted once" for actual
rows. If none is positive, report only a code possibility. Use a
second enumeration with a separate implementation.

## Step 2. How much could it change?

The summaries omit the recent per-track design matrices and
right-hand sides. Do not claim an exact revised score without
them. If a repeated contribution is established, freeze a second
method before building any new estimates. Use the separate T-2986
click reconstruction from BLE2017-501 and BLE2018-508 (same
2017–18 recordings, different calibration), **without audio**.
Hold all windows and forecasts fixed between the two ways of
pooling. Compare the current rule with adding together the minute
sums of each eligible part of the same track, dividing once by
the total number of eligible minutes. No change to which parts
qualify. Count every failure to reconstruct, separate mismatch
from reweighting, report uncertainty by dates and dominance.
No threshold search or new detector test.
