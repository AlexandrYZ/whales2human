# T-1326 and T-474 · Which records support the follow-up?

2026-12-25 · @gulldan with Codex · Exploratory correction to published checks. All outcomes have been seen.
The closest result is [T-2403](../off-whale-audit/README.md), on exactly the [T-1326 dates](plan.md)
and [T-474 bouts](../chorus-dive-plan.md) reused here. If the whole-record discrepancy follows
the inclusion of sw15_061c on 2015-03-02 while the loss of follow-up occurs within a fixed set of tags,
those are two distinct changes. Count all views of a date together, including the shared Dominica
dates 2014-04-29, 2015-03-02, 03-19, 03-31 and 04-01. No split, new evidence of identity or test of hearing.

## Checks fixed before this replay

1. Reproduce the [comment on #1326](https://github.com/DenisSergeevitch/whales2human/pull/1326#issuecomment-8013037339).
   Keep S429C and the post-score rules of [after_score.py at b0a770703](https://github.com/DenisSergeevitch/whales2human/blob/b0a770703/experiments/companion-wait/after_score.py)
   fixed. Compare the 23 [pinned files](pressure.sha256) of S06 with all 27 in [the manifest](../inputs.sha256),
   crossing both with whole records and the exact [T-2403 sample limits](../off-whale-audit/inside.py).
   Only 10 and 11 tags respectively have click lists here. Trim pressure only. The clicks remain as listed,
   including any after release. This is a sensitivity check, not a guarantee of attachment.
   Start each run at seed 4 and retain the order of the 20,000 turns and shifts. Compare filled stays
   with no companion classified as clicking, nearest surfacing strictly under three minutes away versus the rest.
   Report stays, clear cues, pairs and both two-sided tails before rounding. Both must be at most .05.
   The published .050/.034, the audit's .038/.032 before and .069/.034 after trimming are known.
2. Apply the [reviewed rule](https://github.com/DenisSergeevitch/whales2human/pull/1326#discussion_r5019804332)
   to timing alike only. Pair two stays of one whale if the signed gaps to the nearest companion
   surfacing differ by less than five minutes and both are negative or both nonnegative (zero means
   simultaneous). Enforce this on actual stays, both nulls, date subsets and the minutes grid.
   Keep the planned hunt-duration match unchanged. Check 28 observed click-list pairs and the maintainer's
   roughly .86/.81 against the archived .859/.793. Report any difference in other rows.
3. Run the [T-474 script](../chorus_dive.py) on S19A and the same full S06 folder with and without those
   limits. Check the two lost observations against the last coda end plus 900 seconds and the within-tag
   tail against [T-2646](../all-repairs/studies.csv). Expect 6/15 versus 19/70 to become 6/14 versus 19/69.
   Retain the planned minimum of 20 all-1+1+3 bouts. The recorder need not be the caller.

The original tests of longer stays and more frequent dives, clocks, scoring and alternatives are in the
linked plans. Shared dive schedules and incomplete records remain rivals. No discovery or progress change
is proposed. A disagreement will be reported alongside the original numbers.
