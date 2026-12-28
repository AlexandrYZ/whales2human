# Can two sonar sessions predict the timing of a third?

[T-2648](../../experiments/click-imprint/pings.md) · @ivanbaluta · [#4391](https://github.com/DenisSergeevitch/whales2human/pull/4391) · 28 December 2026
· [Plan before scoring](https://github.com/ivanbaluta/whales2human/blob/c71ac5182031ca425a1bc92cc881e1c616fcb10a/experiments/ship-clock/plan.md)

**Keeping the second session's correction fixed beat projecting its
change forward.** On 80 signals recorded on both tags, the median
absolute error was 455 ms with the fixed correction and 690 ms with
the new line. Only 10 predictions from that line came within 100 ms.
The marks alone cannot tell us how much of the error came from the clocks.

## Why change the selection?

The [earlier analysis](../../experiments/click-imprint/pings.txt)
missed the middle session's selected median by 41 ms using the first
and last sessions. Going forward from the first two, it missed the
last selected median by 186 ms. Those comparisons used the tenth of
pairs with the smallest combined delay in each session. What if a
few short periods set the slope? We kept the same number of calibration
pairs but spread them across time. We then scored **every matched
pair** in the last session, with no selection by combined delay there.
The 186 ms and the errors below answer different questions.

One previously studied encounter off Norway, 29-30 August 2019,
sw19_241a (A) and sw19_241b (B). This is an exploratory test within
that encounter. The earlier selection history and results were known.

## From ship to tags

For each scheduled time, add estimated travel time to each tag
(range divided by 1500 m/s). Add 4230 s to B's recorded starts.
Within 7 s of the expected arrival on each tag, require a unique
match in both directions. We matched 292/297 starts on A and 291/295 on B.
Dropping the last session before matching left both earlier lists
unchanged. Of 121 scheduled transmissions in each session, 101 in
HPC, 86 in HPD and 80 in HP6 had two matches. The other 96 slots
say nothing about silence.

Subtract the expected time from the marked start on each tag.
The **sum** of the residuals ranks pairs from early to late.
Their **difference** (A minus B) is the extra correction for B
we want to predict. Group consecutive scheduled slots in elevens,
leaving gaps in place. For each of HPC and HPD take either the
earliest pair per occupied group (spread) or the earliest tenth
of pairs overall, rounded up (pooled).

| Session | Pairs selected per rule | Groups represented by spread | Pooled groups (counts) | Spread median, ms | Pooled median, ms |
| --- | ---: | ---: | --- | ---: | ---: |
| HPC | 11 | 11 | 9 (2), 11 (9) | 330.576 | 114.388 |
| HPD | 9 | 9 | 8 (2), 9 (5), 10 (2) | 258.299 | 317.876 |

Fit a line through the two sessions' median times and median
corrections for each rule. Freeze both lines after HPD. The two
slopes have opposite signs. At the median matched HP6 time,
about eight hours after the HPD anchors, the spread line predicted
+28.636 ms and the pooled line +1019.401 ms.

## All 80 pairs in HP6

Absolute errors in ms at 1500 m/s. A hold repeats the HPD median.
Zero keeps just the 4230 s adjustment.

| Forecast | Median | 90th percentile | Maximum | Within 100 ms |
| --- | ---: | ---: | ---: | ---: |
| Spread line | 690.286 | 2323.362 | 3432.333 | 10 |
| Spread hold | 455.269 | 2445.678 | 3665.068 | 14 |
| Pooled line | 867.273 | 3213.211 | 4435.639 | 0 |
| Pooled hold | 395.692 | 2505.255 | 3724.645 | 2 |
| Hold all HPD pairs | 472.063 | 2428.884 | 3648.274 | 22 |
| Zero | 713.568 | 2356.013 | 3406.768 | 4 |

The plan required a median gain of at least 100 ms over both the
pooled line and the spread hold. The gains were +176.987 and
-235.018 ms, respectively. **The prediction failed.** It also
missed the separate target of 41/80 within 100 ms. The lowest
median (pooled hold) gave just two hits. The spread line did
better than its hold at the 90th percentile.

| HP6 group | Pairs | Spread line median, ms | Pooled line median, ms | Spread hold median, ms |
| --- | ---: | ---: | ---: | ---: |
| 1-3 | 0 | - | - | - |
| 4 | 8 | 1754 | 788 | 1531 |
| 5 | 11 | 2073 | 1102 | 1848 |
| 6 | 10 | 88 | 890 | 139 |
| 7 | 11 | 152 | 832 | 76 |
| 8 | 10 | 141 | 871 | 108 |
| 9 | 10 | 2434 | 3437 | 2667 |
| 10 | 10 | 627 | 936 | 393 |
| 11 | 10 | 812 | 206 | 575 |

The spread line won 49 pairs and lost 31 against the pooled line,
and won 28 and lost 52 against its own hold. No ties. It lost both
at the first paired slot (37), first beat the pooled line at 54
and first beat its own hold at 55. All six forecasts had their
largest error at slot 97, where the observed correction was -3406.768 ms.

## Would another part of the record change the verdict?

- Drop one occupied group at a time and refit. The spread line beat
  the pooled line on median error in 27/28 runs. Its gain ranged
  from -41 to +646 ms and reversed on removing HPC group 11.
  Against its own hold it won 0/28, with gains from -378 to -29 ms.
  Removing HPC group 2 or 3 tied for the worst result.
- Keep matches fixed and redo the ranking, fits and targets at
  1450 and 1550 m/s. The spread line still lost to its hold
  (805 vs 475 ms and 650 vs 461 ms). It lost to the pooled line
  at 1450 m/s (543 ms). Its count within 100 ms ranged from 0 to 35.
  These overlapping checks cannot estimate uncertainty across encounters.

Each session used a different signal type. Later marks could pick up
echoes or a different part of the signal. Path estimates also enter
the target. The [arrival order question](../current/click-maker.md)
remains open. To separate clock drift from those effects, check
repeat transmissions of the same type against instrument logs,
independently measured paths and verified first arrivals. This test
assigns no whale clicks and measures no listener response.

## Replay

Use @gulldan's [extract](../../experiments/click-imprint/transmission_slots.csv)
and [reconstruction notes](../../experiments/click-imprint/review.md#rebuild-the-medians)
from [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals),
[Burslem, Miller and Isojunno](https://doi.org/10.17605/osf.io/g698z),
experiment_clean.RData v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Credit the 3S-2019-OPS field, sonar, tracking and acoustic audit teams.
We used the relative times, ranges and SON marks in the checked-in CSV
and report new differences in ms. The [digest](../../experiments/ship-clock/plan.md#inputs)
checks that extract after CRLF conversion. We did not rebuild the archive.

Python 3.12, standard library, no downloads or manual steps.

```sh
python -I experiments/ship-clock/test_method.py &&
python -I experiments/ship-clock/run.py
```

Expect eight tests, `Improvement fail` and `Majority within 100 ms False`.
A separate implementation reproduced the matches, all 28 omission
comparisons and 144 group scores across six methods and three speeds.
After scoring we added test coverage and printed tied worst omissions
and counts of wins. All scoring rules stayed fixed.
