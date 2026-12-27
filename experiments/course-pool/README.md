# What counts once in the pooled course?

**The published description needs a correction.** At least 32 of
432 first-season forecasts give one neighbour separate contributions
for its earlier and recent movements. This concerns the exploratory
control in [T-1522](../../discoveries/group-keeps-course.md). The
[planned tests](../adeon/season-plan.md) use no such
combined predictor. Their results stand.

27 December 2026 · @rocketmandrey with OpenAI Codex, checking
[@abarsegov's #1522](https://github.com/DenisSergeevitch/whales2human/pull/1522).
[Plan](plan.md) `e8dd3971d`, [second plan](rebuild-plan.md)
`564726b06`, [follow-up](history-plan.md) `53970dbc1`.
Same Blake Escarpment recordings. No independent biological test.

## What the published rows establish

The question was whether the current course of neighbours still
predicts B's next two minutes of sideways movement, given B's recent
movement and a common course fitted to earlier and current tracks.
[The program](../adeon/season_checks.py#L25-L48) first builds one
set of sums for each track with two or more older minutes. It then
adds another set for every eligible neighbour with two or more
minutes in the last four. The [solver](../adeon/earlier.py#L20-L25)
divides each set of sums by its own minute count. A track in both
periods gets **two divisors**, even though the comment and result page
say it counts once. Different minutes enter each set. Neither
identical observations nor twice the influence follow from this.

The released forecasts lack recipient indices and separate recent
track fits. The pair list and earlier minutes nevertheless force
some overlap. At 600 s of AMAR508.20181006T150934Z.flac there were
two forecasts. Earlier contributors were 0 and 1. Eligible pairs
were 0–1, 0–2, 1–2 and 1–3. If either forecast was for 2 or 3,
its recent neighbour must have supplied earlier minutes. Otherwise
both 0 and 1 were eligible recipients and each supplied both
periods for the other. Thus at least one forecast used a track in
both periods. At minutes 2 and 4 no within-file earlier part can
yet exist.

| First season | Files | Issue times | Dates | Forecasts | With at least one such track |
| --- | ---: | ---: | ---: | ---: | ---: |
| Published | 62 | 197 | 16 | 432 | 32–281 |
| [Range corrected](../adeon/range-fix.md) | 61 | 196 | 16 | 435 | 32–283 |

These [bounds](bounds.txt) allow every possible roster of tracks
with recent speed estimates consistent with the graph and the
number of forecasts. They ignore the speed values. The lower bounds
come from 18 issue times in five files (20 rows on 10 September 2018
and 12 on 6 October). A [separate enumeration](verify.txt) agrees.
Keeping only the pair list without enforcing simultaneous eligibility
gives a lower bound of zero. Removing the planned computational
fallback at 16 large graphs [leaves the bounds unchanged](uncapped.txt).
The two sets of forecasts overlap. Never add their rows.

| Replayed partial association | Own | Own and older | Own and pooled |
| --- | ---: | ---: | ---: |
| Published 432 | +.2777 | +.1135 | +.0228 |
| Published 1,297, all seasons | +.2250 | +.0998 | +.0129 |
| Corrected 435 | +.2885 | +.1161 | +.0388 |
| Corrected 1,306, all seasons | +.2296 | +.1031 | +.0231 |

These are the [planned residual cosines](bounds.txt), with no intercept.
[The original replay](../adeon/season_tables.py) divides the mean
residual product by the product of population standard deviations.
[Both versions](verify.txt) are shown separately. Neither computes
the effect of reweighting on the original rows. Later seasons lack
the first season's full set of tables for the structural check.

## One weight per local track

We reconstructed tracks from the [T-2986](../../tools/whale-minutes.md)
arrival directions with the original track fitter, without applying
the later echo veto. This changes the calibration and can change
track assignments. The first [inventory](../adeon/season-files.csv)
covers 96 Blake files. All matched the release. Of 1,245 fitted
tracks, 553 passed the regular-click screen. [The rebuild](rebuild.txt)
gave 1,047 separated pairs. The [screen](coverage.txt) counted 986
possible recipient occasions with at least one recent minute. Of
these, 236 lacked another recent minute, 46 then lacked older
course, 101 lacked a recent neighbour and 184 lacked a usable
outcome. An absent speed is missing evidence.

On the remaining **419 forecasts** from 51 files at 180 issue times
on 11 dates, 240 had a neighbour contributing twice. Pooling each
track's eligible minute sums before dividing once changed the
[partial association](comparison.txt) from +.1132 to +.1280.
The paired change was **+.0148** (date resampling +.0058 to +.0337).
It fell below the planned .03 minimum despite an interval above
zero. The interval still allows changes above .03. At 360 s on
AMAR508.20180714T030934Z.flac, B = 0, combining track 1 moved the
projected estimate from −.599 to −.371 m/s. All 179
unexposed forecasts were unchanged. On deleting 9–11 September
only 101 forecasts remained. The change was +.0202.

At most 363 of the 419 could match the corrected publication by
file and second. Resampling ten runs of consecutive dates instead of days on the
short list widens the interval on the original weighting to
−.0374 to +.1760. It includes zero. The estimate was already
different **before**
changing the weights. One known problem is missing history.

## Can restoring the history explain the difference?

**No.** [T-1916](../../theories/current/turn-forecast.md#which-recordings-count)
identified 34 unlisted recording starts that contributed to the
older course in 169 of 432 original forecasts. We reproduce both
counts. On the corrected tables 34 unlisted starts contribute to
171 of 435 forecasts. We searched the two released detection files
for all recordings starting in the previous 90 minutes before
each of our 96 file starts. Of [104 additional starts](history/rebuild.txt),
one failed the size screen and 20 lacked a regular track. Of the
83 remaining, 46 supplied at least two usable minutes on a track,
including 30 of the 34 omitted starts in each comparison. This
recovery is incomplete.

**Of the same 419 cases**, 155 gained earlier inputs. This moved the
published weighting rule from +.1132 to +.1302. The increase was
+.0170 (+.0073 to +.0935 by day). Own motion, recent neighbour
projection and outcome were unchanged. [Twenty more cases](history/coverage.txt)
now qualified. On all 439, at most 378 could match the corrected
publication by file and second. In both checks we used the fixed
[post hoc plan](history-plan.md).

| Reconstructed inputs with earlier files | Separate segments | One weight per track | Change |
| --- | ---: | ---: | ---: |
| Fixed 419, 11 dates | +.1302 | +.1458 | +.0156 |
| All 439, 15 dates | +.1307 | +.1458 | +.0151 |
| All except 9–11 September, 121 forecasts | +.1713 | +.1924 | +.0211 |

On all 439, the [date interval](history/comparison.txt) for the
change is +.0088 to +.0329. The [12 runs of consecutive dates](history.txt)
give +.0037 to +.0434. One run supplied 319 forecasts. With that
grouping the intervals for the two partial associations are
+.0695 to +.2303 and +.0870 to +.2567. Neither includes zero.
The point change again misses .03. The direction is consistent
on dropping each date, but the magnitude is uncertain.

The reconstructed series thus shows an association even using
the original pooling rule. The published first-season series
did not resolve it. The discrepancy is larger than the change
from pooling the same track once. Changed calibration, assignment
of clicks to tracks, completeness of range estimates and case
selection can all matter. The comparison cannot isolate them.
The [release](../whale-minutes/tables.py#L136-L158) rounds levels,
direction components and correlations. Its duration field counts
finite noise bins. The [original calibration](../adeon/scan.py#L157-L167)
fits the array and vertical separately. In a post hoc inventory
[no contributing file](history.txt) had an absent direction fit
or fell below the [release warning](../../tools/whale-minutes.md)
of 70%. That does not validate track identity. We deliberately
kept the original handling of echoes, which has [known errors](../adeon/echo-check.md).

The track screen and separation use whole recordings, and the
range calculation can use later echoes. These retrospective
associations do not show that a live forecast was possible or
that one whale heard another. Shared travel can produce them.

## What would settle the numerical correction?

Release the earlier and recent minute sums, fitted axes and local
recipient indices for the exact forecasts in each season. With
those inputs one could repeat the paired change without swapping
the track reconstruction. The power results in [T-2289](../pooled-course-power.md)
refer to attention simulated on the original 1,297 rows with
their original weights. [T-2714](../forecast-equal-days/README.md)
also uses that pool in a secondary check. Neither estimates power
or a biological response for these reconstructed tracks.

## Reproduce

Run at the repository root with Python 3.12.16. Only NumPy is
needed for the first step. [bounds.py](bounds.py) enumerates
active sets. [verify.py](verify.py) enumerates the earlier subset
and checks small graphs by explicit recipient choices. Expected
outputs are [bounds.txt](bounds.txt) and [verify.txt](verify.txt).

```sh
E=experiments/course-pool
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 -IB "$E/bounds.py"
python3 -IB "$E/verify.py"
python3 -IB "$E/verify.py" --uncapped | grep '16 days'
```

For the second step use NumPy 2.3.5, SciPy 1.17.0, DuckDB 2.0.1,
Numba 0.68.1 and llvmlite 0.50.0. Set D to a writable directory
outside the checkout. Keep the two inputs and individual tracks
there. [rebuild.py](rebuild.py) verifies [methods and tables](inputs.sha256),
[manifests](second.sha256) and the [two release digests](../coda-hunters/inputs.csv)
before using each source. No serialized track files or audio are needed.

```sh
export NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR="$D/cache"
base=https://github.com/lemonleks/whales2human/releases/download/whale-minutes
for name in BLE2017-501 BLE2018-508
do
  curl -fsSL "$base/$name.parquet" -o "$D/$name.parquet"
done
mkdir -p "$D/history"
python3 -IB "$E/rebuild.py" "$D" "$D"
python3 -IB "$E/rebuild.py" "$D" "$D/history" --history
for folder in "$D" "$D/history"
do
  python3 -IB "$E/compare.py" "$folder" --coverage
  python3 -IB "$E/compare.py" "$folder"
  python3 -IB "$E/witness.py" "$folder"
done
python3 -IB "$E/history.py" "$D"
```

[compare.py](compare.py) solves the two-dimensional normal equations.
[witness.py](witness.py) fits weighted least squares on individual
minutes with two added prior rows. They share the track and minute
fits. [Both](witness.txt) [checks](history/witness.txt) recover all
six parent columns to 1e−10 and agree on exposure counts, point
estimates and date intervals. [history.py](history.py) compares
the two inventories using the same local track identifiers.

[SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive),
University of New Hampshire and JASCO Applied Sciences (2020),
*ADEON Raw Passive Acoustic Data*, NOAA NCEI,
[DOI](https://doi.org/10.25921/0ysj-0c90). Original access and
citation terms apply. @abarsegov supplied the public forecast
tables, tracking and scoring methods. @lemonleks supplied the
[T-2986 detections](https://github.com/lemonleks/whales2human/releases/tag/whale-minutes).
Only derived counts and comparisons are included.
