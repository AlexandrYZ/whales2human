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

## Replay and result

Use the [T-1326 setup](../README.md#waiting-for-a-companion), including its 23-file folder,
and the [S19A table](../../SOURCES.md#s19a-retagged-deployment) under its original name.
Keep just the specified files in each folder. Both scripts check the table digest.

```bash
set -euo pipefail
D="$HOME/whales2human-inputs"
P=(uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -B)
A=experiments/companion-wait
"${P[@]}" "$A/test_timing.py"
grep ' S06/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
(cd "$D/S06-23" && shasum -a 256 -c -) < "$A/pressure.sha256"
for mode in whole trimmed; do
  prefix=()
  if [[ $mode = trimmed ]]; then prefix=(experiments/off-whale-audit/inside.py); fi
  for tags in S06-23 S06; do
    "${P[@]}" "${prefix[@]}" "$A/after_score.py" "$D/S429C/clall.txt" "$D/$tags"
  done
  "${P[@]}" "${prefix[@]}" experiments/chorus_dive.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06" --details
done
```

At three minutes the same **count** of 40 pairs from 11 wearers gives a weighted share
of .71 throughout. The middle share under turns moves from .53 to .56 after trimming.
The two p values below compare turns of each whale's own stays and shifts of its clock.

| Usable pressure tags | Record | Stays | Clear cue | Turns | Shifts |
| ---: | --- | ---: | ---: | ---: | ---: |
| 10 | whole | 175 | 132 | .04954752 | .03357518 |
| 11 | whole | 175 | 132 | .03784811 | .03202242 |
| 10 | trimmed | 174 | 131 | .08469577 | .03447586 |
| 11 | trimmed | 174 | 131 | .06889656 | .03407385 |

The ten-tag selection printed .050 after rounding. Adding pressure for sw15_061c reproduces
the other whole-record number in T-2403. Both trimmed selections fail the two-tail criterion.
The filled-in five-minute comparison also fails (.366 and .164 on 11 trimmed tags).
The T-2403 limits are estimates. No inference about silence follows from a gap in S429C.

The [archived output](https://github.com/DenisSergeevitch/whales2human/blob/b0a770703/experiments/companion-wait/after_score.txt)
allowed opposite sides. The [corrected output](after_score.txt) on the original files changes
only timing-alike rows, apart from extra precision for three minutes. Click lists retain
28 pairs, 21 on 2015-03-19. The two tails change from .859/.793 to .871/.789, close to the
maintainer's .86/.81. With ten pressure records filling gaps, 30 pairs give −0.4 minutes
(.888/.799) instead of 0.0 (.954/.826). With depth for both whales, the eight pairs are from
one tag. The 95% grid still reaches both limits, −15 to +15 minutes.

For [T-474](../../theories/current/chorus-dive.md) the original script already shortens nine
records. Applying T-2403 as well loses one bout outside the record and one with insufficient
follow-up. Of 89 bouts on 14 dates, 83 remain instead of 85. The difference rises from
+.1286 to +.1532, within-tag shuffle tail .1834 to .1757, matching T-2646. Only 14 bouts
have the target label, below the planned 20. Neither verdict changes.
