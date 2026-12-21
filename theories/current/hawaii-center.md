# T02 · One Hawaiian minute can give two different answers about the same sensors

**Inconclusive across dates.** In two July 16 minutes, the matching
peak on channel 3 was nearly simultaneous with channel 2 in 142 of
389 tests. The nominal spacing predicted 58 matches. Channel 5
followed the spacing prediction in **389 of 389**. On July 15
the 18 available tests all favored the listed spacing on channel 3.
Only one date met the 25-test minimum. In a second sample excluding
July 16, all 12 qualifying pulses on 24 further minutes fit the
nominal spacing. Neither a channel swap nor a device fault follows
from these counts.

[Plan, detector and file list before testing](https://github.com/GusevV1987/whales2human/blob/9e50d23851acde01a1f35ea3c80ab15d27733fbe/experiments/hawaii-center-plan.md)
· [Replay](../../experiments/README.md#hawaii-arrival-check)
· [NOAA PIFSC and DCLDE, S08](../../SOURCES.md#s08-hawaiian-array)

## Why a timing forecast should care

The [Hawaii pace test](hawaii-pace.md) had no eligible July pairs
after its geometry checks. We asked whether the nominal arrangement
predicts where a matched impulse will arrive on two withheld sensors.
A near-zero peak could reflect a shared contaminant, a reflection,
overlapping transients or a different part of one pulse. It cannot
by itself confirm an extra direction. This check neither rescores
that earlier forecast nor attributes its exclusions to one cause.

Two clusters of three hydrophones were towed behind a ship. In the
first cluster a locally plane wave on a straight array should take
about as long to cross the second metre as the first. In the other
cluster we can predict arrival on the middle phone by interpolation.

[Our scorer](../../experiments/hawaii_center.py) used only phones
1, 2, 4 and 6 to pick qualifying transients and choose one per
quarter-second bin. It then looked for the strongest absolute
normalized match in a ±1.8 ms search on each withheld channel.
On 3 the near-zero and spacing windows are disjoint, both ±80 µs.
Nonmatches remain in the denominator. The average of each five
samples and the 3–20 kHz filter define a pressure feature. We
cannot assume it is the first arrival.

## The transfer

We used two pilot files to choose the rule, including an unsuccessful
order-swap guess described in the [first plan](../../experiments/hawaii-center-plan.md).
The other 20 files came to this test after the public draft.
Several reuse encounters from [earlier searches](pacific-arrival.md),
including the very same two July 16 minutes from the pace test.
Archive species labels describe encounters. No pulse here has a
verified caller, and the early and return groups require no whale label.

| Group and UTC date in 2017 | Files | Tests | 3 near zero | 3 spacing | 3 other | 3 unknown | 5 spacing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| July 14 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| July 15 | 3 | 18 | 0 | 18 | 0 | 0 | 18 |
| July 16 | 2 | 389 | 142 | 58 | 6 | 183 | 389 |
| Later, July 18 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Later, July 19 | 1 | 62 | 0 | 57 | 0 | 5 | 60 |
| Later, July 23 | 1 | 5 | 0 | 5 | 0 | 0 | 5 |
| September 17–18 | 2 | 223 | 0 | 222 | 0 | 1 | 219 |
| October 25 and 28 | 2 | 219 | 0 | 219 | 0 | 0 | 218 |
| Early, July 11–13 | 3 | 2 | 0 | 2 | 0 | 0 | 1 |
| Return, August 27–28 | 2 | 12 | 1 | 0 | 0 | 11 | 12 |

Of 8,877 first-phone peaks in the primary July group, 7,942
lacked the other required matches, 67 failed geometry and 461
were additional candidates in occupied bins. On July 16 every
selected 1→2 delay had the same sign. The difference was
84/389 or **21.6 points**, short of the 30-point target even on
that date. The two minutes separately gave 85 vs 16 of 200 and
57 vs 42 of 189. The largest displaced-channel count there was
6/389. Deleting July 16 leaves no qualifying date. The later
arrangement also has just one qualifying date. Neither comparison
supports transfer. We do not count neighboring pulses as independent.

## What happened on the two dates outside the pilot?

The first scoring run ended at 01:36:32 UTC, before
[the review](https://github.com/DenisSergeevitch/whales2human/pull/433#pullrequestreview-6433894748)
at 01:48:48 on 21 December 2026. We preserved it and registered a
[second plan](https://github.com/GusevV1987/whales2human/blob/6808251d3c0781685b2590b32cfb0e41156d70e8/experiments/hawaii-center-next.md)
before acquiring **24 additional minutes**. July 16 cannot qualify.
The new comparison needs 25 anchors on **each** of July 14 and 15.
No other day or earlier minute can add support.

| Date | Files | Peaks | Unmatched | Geometry exclusions | Extra peaks in bins | Tests | 3 near zero | 3 spacing | 5 spacing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| July 14 | 12 | 2,697 | 2,692 | 4 | 0 | 1 | 0 | 1 | 1 |
| July 15 | 12 | 7,094 | 7,078 | 2 | 3 | 11 | 0 | 11 | 10 |

Both days fall short. None of the shifted channels matched either
window. We do not infer a change in the equipment from the 12 cases.

### Could the two channels share a signal even without a selected pulse?

We compared aligned samples from quiet 10 ms cells over 100 ms
from selected peaks with two 50 ms shifts and the other triplet.
The [control](../../experiments/hawaii_quiet.py) chooses quiet cells
on 1, 2, 4 and 6 in the 3–20 kHz band and uses the same cells on
both bands. These are lower-energy intervals, not certified silence.

All 24 files met quiet coverage. At 3–20 kHz the zero-lag warning
fired on **0/12** files on July 14 and **4/12** on July 15, short
of half on either date. The four flagged minutes had no qualifying
short-pulse anchors. At 22–45 kHz the counts were 0 and 3. We
cannot use a quiet-window result to clear the louder transients.

A second implementation matched all 12 pulse times, every file's
exclusions and the absolute correlations in all 24 files
to within 0.000001, including all warnings. Its first pass chose
quiet cells by raw pressure and found three primary warnings on
July 15. The registered rule selects cells in the first filtered
band. Using it recovered all four. The date-level call stayed
the same.

As a **retrospective** check on the original July 16 files, the
aligned 2–3 correlations at 3–20 kHz were .141 in the pilot,
then **.246 and .394**. The other triplet and the two shifts
were all below .01 in absolute value in those last two files.
Both would raise a file warning. We therefore withhold any claim
that simultaneous 2–3 peaks independently confirm an arrival.
Common pickup or crosstalk remains plausible, not established.
The July 16 files do not enter the second test.

<details>
<summary>All 24 additional files and both quiet checks</summary>

The file times are UTC in the [additional manifest](../../experiments/hawaii-center-next.tsv).
Cells are 10 ms each. Within each band we show absolute 2–3
correlation at zero lag followed by the largest absolute
control correlation. **Bold** marks the warning, based
on unrounded scores. See the replay for every individual control.

| July day and UTC start | Pulse tests | Quiet cells | 3–20 kHz | 22–45 kHz |
| --- | ---: | ---: | ---: | ---: |
| 14 · 16:37:09 | 0 | 1,585 | 0.001 / 0.003 | 0.003 / 0.002 |
| 14 · 16:42:09 | 0 | 1,766 | 0.005 / 0.005 | 0.003 / 0.001 |
| 14 · 16:47:09 | 0 | 1,453 | 0.003 / 0.002 | 0.003 / 0.002 |
| 14 · 16:53:09 | 0 | 1,807 | 0.003 / 0.002 | 0.004 / 0.006 |
| 14 · 16:58:09 | 0 | 1,782 | 0.000 / 0.003 | 0.002 / 0.008 |
| 14 · 17:04:09 | 0 | 1,672 | 0.001 / 0.003 | 0.001 / 0.003 |
| 14 · 17:11:09 | 0 | 1,858 | 0.005 / 0.002 | 0.003 / 0.012 |
| 14 · 17:17:09 | 1 | 1,708 | 0.007 / 0.002 | 0.002 / 0.006 |
| 14 · 17:22:09 | 0 | 1,993 | 0.009 / 0.003 | 0.001 / 0.000 |
| 14 · 17:28:09 | 0 | 1,705 | 0.003 / 0.008 | 0.006 / 0.008 |
| 14 · 17:33:09 | 0 | 1,483 | 0.000 / 0.003 | 0.001 / 0.000 |
| 14 · 17:38:09 | 0 | 1,584 | 0.005 / 0.004 | 0.009 / 0.004 |
| 15 · 02:25:39 | 8 | 2,016 | 0.021 / 0.006 | 0.005 / 0.004 |
| 15 · 02:36:39 | 1 | 1,772 | 0.020 / 0.008 | 0.001 / 0.003 |
| 15 · 02:48:39 | 0 | 1,212 | 0.018 / 0.011 | 0.005 / 0.006 |
| 15 · 02:59:39 | 0 | 1,540 | 0.017 / 0.003 | 0.004 / 0.005 |
| 15 · 15:44:45 | 2 | 2,063 | 0.002 / 0.002 | 0.000 / 0.006 |
| 15 · 15:54:45 | 0 | 1,602 | 0.006 / 0.004 | 0.003 / 0.011 |
| 15 · 16:08:45 | 0 | 1,796 | 0.005 / 0.010 | 0.003 / 0.002 |
| 15 · 18:44:22 | 0 | 1,342 | **0.266 / 0.009** | **0.269 / 0.109** |
| 15 · 22:11:50 | 0 | 1,179 | **0.761 / 0.007** | **0.771 / 0.002** |
| 15 · 22:21:50 | 0 | 1,271 | **0.397 / 0.025** | 0.101 / 0.003 |
| 15 · 22:34:50 | 0 | 1,045 | **0.349 / 0.007** | **0.291 / 0.006** |
| 15 · 22:45:50 | 0 | 2,267 | 0.010 / 0.008 | 0.002 / 0.001 |

</details>

### Scoring code correction

Before release, review found that the summary function would have
tested for the **opposite** direction on the additional sample
if both dates had supplied 25 anchors. It used the later-array
comparison for any group other than the first July group.
Coverage stopped the actual comparison before that branch.
We corrected it, tested both directions on synthetic dates with
enough anchors, and added native-rate window bounds. No score,
support count or decision changed. The two plans and original
detector are unchanged.

## Could a fixed offset repair the match?

This is a **post-score** check. In
`1706_20170716_035121_568.flac`, two selected channel-1 times
only 114.24 ms apart produced the following delays in microseconds.

| Time (s) | 1→2 | 1→4 | 4→6 | 4→5 | 2→3 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 23.67048 | 620 | 24,520 | 1,260 | 620 | 660 |
| 23.78472 | 620 | 24,530 | 1,260 | 620 | 0 |

The 2→3 correlations were .787 and .916. For constant timing offsets
the line prediction is still 1.00/0.98 times the measured 1→2 lag
plus one constant. Both inputs above are 620 µs. No one constant
fits both outputs within 80 µs. For all 206 measurable July 16
cases, slide a 160 µs window across observed minus predicted lag.
Even the best placement leaves **63 outside**, or 18 and 45
when fitting each minute separately. Doubling tolerance still
leaves 63. Even granting every unresolved pulse a match does not
remove those misses. The corresponding minimum for 5 is zero.

Remeasuring at 500 kHz in the original band retained 142/142 near
zero and 58/58 spacing matches. Shifting the template by ±100 µs
and requiring all three centers retained 137 and 40. In a different
band (22–45 kHz) the counts at the original center fell to 21 and 13.
On unfiltered pressure only two and six survived. The native check
keeps the anchors and tests waveform match and margin without a new
level screen. It limits the conclusion to a particular measurement.

## Seconds and short pulses can disagree

[An independent check by @vezmenov](https://github.com/DenisSergeevitch/whales2human/pull/433#issuecomment-7898787395)
compared whole seconds and short peaks, without the four-channel
selection. We [reproduced the comparison](../../experiments/hawaii_windows.py).
On July 19, detection 60, 44 of 60 seconds had their strongest
positive 2→3 match within 10 µs of zero. Yet 125 of 133 separately
selected short pulses agreed with nominal spacing, including **94
in 40 of those near-zero seconds**. At 3.971426 s the lags from
1 to 2 and 3 were −160 and −304 native samples. The one-second
match was at zero. A single remapping based on the whole window
would ignore this difference.

An independent implementation of the frozen detector reproduced
all 1,341 anchors across the 22 files, including the 411 pilot
anchors. The forecast comparison stays open. A decisive check needs
a source with independently known direction and timing at several
angles on the same equipment, with the wiring, device response and
actual tow shape verified. Do not rewrite the channel order or
count an additional whale on the strength of these matches.
