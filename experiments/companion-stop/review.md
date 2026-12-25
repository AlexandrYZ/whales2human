# T-1229 · Correcting the comparisons after review

2026-12-25 · @gulldan with Codex. This is an exploratory correction to
[#1229](https://github.com/DenisSergeevitch/whales2human/pull/1229), not a new test.
The closest checks are [T-2477](../../theories/current/companion-done.md#does-the-fault-reach-merged-results)
and [T-2438](../click-gaps/README.md#what-the-missing-dives-do-to-merged-results), with the same
[dates and groups](plan.md#which-dates-count) as T-1229 where covered. If a single draw per listener
dive changes the shortest-dive count's tail, repeated stops matter even with fixed ages.
If enforcing eight minutes between runs changes the shuffled comparison, the original shuffle
allowed schedules that the detector could never have returned.

## Before the replay

Keep S429C and every rule in [the plan](plan.md#exact-definitions) and
[the post-score checks](https://github.com/DenisSergeevitch/whales2human/blob/b0a770703/experiments/companion-stop/checks.py)
except as specified below. No new dates or split. The listener and companion are tags assigned
by the original clocks. The stop at depth is followed by at least 480 seconds between listed usual
clicks. No continuous audio check is possible from this table. A shared schedule, missed annotations
and clicks assigned to the wrong whale can all mimic the listener ending its own run early.

- [Scheduling](https://github.com/DenisSergeevitch/whales2human/pull/1229#discussion_r5015178795).
  Keep starts fixed, including those of non-hunting and incomplete runs. Shuffle only whole hunts
  ending after or at the quiet-hours boundary, per tag. Require each end at least 480 seconds before
  the next fixed start, with 1 microsecond of numerical tolerance. In descending duration order
  (ties in original order), place each dive uniformly among vacant eligible starts using the largest
  independent uniform variate. Every shorter dive fits those slots too, so each admissible assignment
  has equal probability. Retain the original seeds, case minima and draw counts. Use this for all
  shuffled-world checks, including calibration. Compare with the original .101 for the measured
  dates and .014 for the exploratory band, and preserve the original output.
- [Repeated stops](https://github.com/DenisSergeevitch/whales2human/pull/1229#discussion_r5015178818).
  For each of the existing date sets and start-gap bands keep ages with at least two eligible dives
  of the listener, using the joined case masks across the clock break. Group stops by date, listener
  tag and actual dive. Draw one dive uniformly from the intersection of candidates at all retained
  ages in the group, including the actual dive. At each age count a hit if the drawn duration equals
  that age's minimum among eligible dives, including ties. Convolve the exact hit-count distributions
  across groups and sum mass at or above the observed total. A singleton intersection is deterministic.
  Report stops and distinct dives. This still assumes separate draws across dives of the same whale.
  The 180 s inclusive to 900 s exclusive band was selected after scoring. Its published 7/12,
  expectation 2.9 and p .010 cannot confirm a response whatever the corrected tail.
- [Coverage](https://github.com/DenisSergeevitch/whales2human/pull/1229#discussion_r5015178780).
  Correct the interpretation of both endpoints and link the pressure-based check. No imputation here.

Prior work seen includes @gulldan's [working branch](https://github.com/gulldan/whales2human/tree/c4b8ce8a3/experiments/companion-stop)
with a fitted shuffle (.124 overall and .018 in the band) and a simulated joint draw (about .006).
Reuse its scheduling method while retaining the interface used by T-2477. Compare the exact tail with
that simulation and check it independently. Keep the original score and verdict separate.

## Results

Run the [original setup](../README.md#a-companion-falls-silent) with the same digest-checked
S429C file. These are the only output sections replaced in [output.txt](output.txt).
The [original output](https://github.com/DenisSergeevitch/whales2human/blob/b0a770703/experiments/companion-stop/output.txt)
remains available. No hand-selected stops.

```bash
D="$HOME/whales2human-inputs"
P=(uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -I)
"${P[@]}" experiments/companion-stop/test_checks.py
"${P[@]}" experiments/companion-stop/checks.py "$D/S429C/clall.txt" dealt own lead
```

| Comparison | As published | Corrected |
| --- | --- | --- |
| Measured clocks, shuffled runs, at least three cases per date | −0.83 min, p .101 | −0.72 min, p .124 |
| Starts at least 3 min apart, same minimum | −1.10 min, p .125 | −0.83 min, p .171 |
| Starts 3 to under 15 min apart, at least one case per date | −3.59 min, p .014 | −3.40 min, p .018 |
| Best of three bands at least as extreme | 7.9% | 8.5% |
| Shift test on 2,000 shuffled worlds, p ≤ .05 / all four steps | 7.5% / 4.1% | 11.8% / 8.5% |
| Shortest, all, 13/40 | expected 10.2, p .190 | expected 10.03, p .18048 |
| Shortest, 3 to under 15 min, 7/12 | expected 2.9, p .010 | expected 2.69, p .00610 |

The shuffled calibration includes accidental passes even when a response is impossible in the model.
Its rate is conditional on this construction, not an estimate for new dates. The frozen observed
clock-shift comparison (−1.27 min, p .0376) and the same-minute comparison (−1.20 min, p .080)
are untouched. The three-band selection check concerns the shuffled-duration score, not the shortest
count. No multiplicity correction makes that post-score count a planned test.

The fitted shuffle consumes a different part of the random stream in `lead()`. In the later
same-minute sensitivity runs the largest p across borders moves from .054 to .043 and across
date omissions from .008 to .007. The candidate sets there did not change. Treat those small
differences as simulation variation, including the crossing of .05.

### Which stops share a dive?

Of 43 cases on seven dates, 40 have another eligible dive at that age. For the lead, 12 of 13 do.
Counts below are stops / distinct listener dives / shortest hits. Equal credit for a tied shortest
dive means each tied candidate counts as a hit.

| Date | All | 3 to under 15 min |
| --- | --- | --- |
| 2002-09-11 | 6 / 5 / 3 | 3 / 2 / 2 |
| 2014-04-29 | 6 / 6 / 2 | 1 / 1 / 1 |
| 2015-03-02 | 3 / 3 / 2 | 1 / 1 / 1 |
| 2015-03-19 | 9 / 8 / 2 | 2 / 2 / 1 |
| 2015-04-01 | 5 / 5 / 1 | 2 / 2 / 1 |
| 2018-05-20 | 5 / 5 / 2 | 1 / 1 / 1 |
| 2021-08-03 | 6 / 6 / 1 | 2 / 2 / 0 |
| Total | 40 / 38 / 13 | 12 / 11 / 7 |

On 2002-09-11 two stops in one dive each have four candidates. Only three candidates work for both.
Two give zero hits, one gives one, none gives two. On 2015-03-19 a second repeat outside the band gives
either zero or two, never one. Dependence can move a tail in either direction.

A second Codex agent used the original tag and eligibility tables without importing the corrected
checks, rebuilt the stops and enumerated all 7,560,000 candidate combinations in the middle band.
46,112 gave at least seven hits (.00609947). Integer counts by convolution agreed in that band
and gave .18048114 overall. This checks the computation on shared data. Independent evidence still
needs new dates and continuous sound coverage.
