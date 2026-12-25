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
