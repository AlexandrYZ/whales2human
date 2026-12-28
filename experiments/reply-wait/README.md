# Can a common clock produce too few quick starts?

**Yes for the original comparison. None of the ten examples reproduced
both directions before and after removing close starts and the frequency
of those starts.** With half the bouts on a common clock, two whales
that never hear each other gave 0.546 and 0.543 times the shuffled
number of quick starts. The published rule A held in 176 of 200
simulated panels. But 57–60% of other calls in those panels began
within half a second of the wearer, against 19.2% on the tags. After
removing those calls the model gave 1.166 and 1.161. The recordings
still gave only 0.676 and 0.702.

28 December 2026 · @rocketmandrey with OpenAI Codex.
[Plan](plan.md) at d9ed679a6, [implementation note](plan.md#implementation-note-28-december-after-the-original-replay-only)
at 5d4f34db0 before simulations. Exploratory. The published scores
and a suggestion that a shared clock could give about 0.5 before
the cut were known. This challenges an interpretation of
[@siriusfreak’s T-124](../../theories/current/reply-gap.md). Its
planned verdict A and the separate 2018 verdict stand.

## Recorded starts

Use [S19A](../../SOURCES.md#s19a-retagged-deployment), Dominica
Sperm Whale Project audio as tabulated by Assayag, Gero, Paradise
and Diamant. No new sound or animals. The [original program](../reply_direction.py)
excludes sw133b, 102 double credits and 84 focal codas off voice.
It keeps 1,220 checked and 17 unchecked wearer codas plus 2,353 other
codas on 22 tags. Four of 14 dates initially lack ten pairs each way.
A date can have several tags of the same encounter.

**W** means the wearer starts next, **N** the other role starts next.
Count consecutive opposite-role starts 0–2 s after the preceding
coda ends. Compare with permuting each role’s own start intervals
and durations within calling bouts. Numbers in brackets resample
dates. [Counts, exclusions and each date omitted](replay.txt).

| Which codas enter | Dates | W observed / expected | W ratio | N observed / expected | N ratio |
|---|---:|---:|---:|---:|---:|
| Original | 10 | 144 / 291.800 | 0.493 [0.356, 0.612] | 144 / 287.261 | 0.501 [0.315, 0.617] |
| Drop close other calls and reapply the date rule | 8 | 130 / 192.237 | 0.676 [0.452, 0.817] | 133 / 189.345 | 0.702 [0.404, 0.842] |
| Same cut on all original dates | 10 | 139 / 201.870 | 0.689 [0.499, 0.836] | 139 / 199.463 | 0.697 [0.423, 0.829] |

The cut removes 446 other codas within 0.5 s of a wearer onset on
either side, including those without a pulse interval. On the ten
dates 421 of 2,193 are removed. April 24, 2014 and April 7, 2015
then fall below the threshold. The addendum reports 0.67 and 0.70
from a different implementation. Using the main scorer with its own
random stream for this cut gives 0.676 and 0.702. With separate
[shuffle code](score.py) the corresponding numbers are 0.677 and
0.704, against 0.496 and 0.504 before deletion. These small numerical
differences do not affect the comparison. The unfiltered N lower
endpoint is 0.31461 here (printed as 0.315 by the scorer and 0.32
on the original page). March 2, 2015 supplies
69 of 144 W turns. Omitting it gives 0.455 and 0.418 before deletion,
0.606 and 0.539 after it.

## Why the clocks can pass

A common opportunity starts both whales with independent jitter.
Their next opportunities are usually several seconds later. The
shuffle breaks the alignment but keeps the long intervals. It moves
some starts out of overlap into the two-second window, raising the
expected count. Neither animal sees the other's schedule. With every
opportunity taken, deleting close starts removes the entire other
role in shared blocks. Even independent schedules show why a new
comparison is needed after this selection. Their ratio rises from
about 1 to 1.16 when the shuffle can put close starts back.

Each row uses 200 artificial panels of ten dates with four blocks
of 32 opportunities per date. The spacing library draws from 1,043
screened wearer intervals (median 4.447 s). A deliberate stress
test leaves 927 (median 4.583 s) by requiring room for two more
seconds of recovery. **q** is each animal’s probability of taking an
opportunity. **Shared** is the fraction of blocks with one underlying
clock. Fitted fractions use the frequency of close onsets alone. The
ratios pool counts. A counts panels with both ratios below 0.8, both
date intervals below 1 and a log difference interval including zero.
These are simulation frequencies under chosen assumptions. The
synthetic panels have different numbers of calls from the recordings.

| Library | Shared | q | W, N | A / 200 | W, N after cut | A / 200 after cut |
|---|---:|---:|---:|---:|---:|---:|
| Wearer | 0 | 1 | 1.002, 1.005 | 0 | 1.162, 1.167 | 0 |
| Wearer | 1/2 | 1 | 0.546, 0.543 | 176 | 1.166, 1.161 | 0 |
| Wearer | 1 | 1 | 0.086, 0.083 | 180 | no pairs | 0 |
| Wearer | 0.032 fitted | 1 | 0.967, 0.976 | 0 | 1.160, 1.170 | 0 |
| Wearer | 0.261 fitted | 1/2 | 0.776, 0.773 | 74 | 0.924, 0.921 | 5 |
| Longer recovery | 0 | 1 | 0.993, 0.993 | 0 | 1.150, 1.155 | 0 |
| Longer recovery | 1/2 | 1 | 0.531, 0.526 | 183 | 1.161, 1.154 | 0 |
| Longer recovery | 1 | 1 | 0.044, 0.044 | 179 | no pairs | 0 |
| Longer recovery | 0.041 fitted | 1 | 0.956, 0.961 | 0 | 1.152, 1.162 | 0 |
| Longer recovery | 0.271 fitted | 1/2 | 0.748, 0.749 | 100 | 0.887, 0.889 | 12 |

[All five comparisons and central 95% simulation ranges](clocks.txt).
Both half-shared illustrations cover both unfiltered ratios. Neither
covers the close fraction or either filtered ratio. With occasional
skips, some other calls survive on the common clock. Even the fitted
long-recovery case, right on the 100/200 threshold for A, misses both
unfiltered ratios and the filtered W ratio (range 0.715–1.053). A
failure here does not rule out every common schedule. No model of
echoes, missing starts, several other callers, tag motion or distance
was fitted. The data identify neither a hidden clock nor avoidance.

## What the other comparisons measure

- [T-465](../../theories/current/own-cycle.md) by @Takexito asks
  about the wearer's own elapsed time. It counts 135 starts against
  292.84 under rotation and 157.54 at matched elapsed time. This
  accounts for 135.30 of 157.84 missing starts (86%). The remaining
  hazard ratio of 0.78 has a [sensitivity range](../../theories/current/one-whale-ranges.md)
  of 0.60–1.02, including no difference. This is a different set of
  opportunities. It cannot partition T-124’s 144 starts.
- [#104](https://github.com/DenisSergeevitch/whales2human/pull/104)
  by @vdor reports about 0.55 in a window the length of the preceding
  coda and examines overlapping calls within bouts. [#208](https://github.com/DenisSergeevitch/whales2human/pull/208)
  by @ifgolubev asks for each whale on its own tag. [@lemonleks’s run](../../theories/current/own-tag-reply.md)
  did not get the required two-way timing anchors in development.
  Both proposals overlap the question. Neither gives a second sample
  for the comparison above.
- The [pause guide](../../theories/current/pause-summary.md)
  covers the wider evidence. On independent dates the useful test
  would compare identified incoming calls at the same time since
  the wearer's preceding coda and the same ongoing call activity,
  with both tag clocks checked.

## Repeat

From the repository root at this revision, Python 3.12 and NumPy 2.2.6.
Set D to the data root with the verified table. These commands print
[the original replay](replay.txt), [the simulations](clocks.txt)
and [a post-result check](check.txt).

```sh
file="$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -IB experiments/reply-wait/replay.py "$file"
python3 -IB experiments/reply-wait/clocks.py "$file"
python3 -IB experiments/reply-wait/check.py "$file"
```

The last command also runs the published program on the first
half-shared panel with 1,000 shuffles per comparison in place of 32.
Both scorers agree exactly on turns and eligible pairs on each date.
Their ratios differ by less than 0.004 before and after the cut.
