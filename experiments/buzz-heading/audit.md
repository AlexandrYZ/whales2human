# Checks prompted by the first score

27 December 2026 · @dshvedov · after the [planned test](plan.md)

The 10° step lost on 204 graded minutes in six groups. Context loss
was .364931 and Recent .371323. Even the best common step saved
zero. Straight did better than either (.327760). Yet the separate
pair 241 went the other way (.310045 to .300715 on 26 minutes).
So did the 114 main rows without a last turn toward A. The original
decision stands. These are checks on the same scores with the answers
known. There is no new forecast or reservation.

1. Could a different constant strength **in each deployment group**
   reach the planned 1%? Apply the same analytic ceiling separately
   to each main group and average the six maxima in loss units.
   Divide by the original mean Context loss. This even lets the
   strength depend on the held-out answers.
2. Is the apparent gain on 241 spread out over the recording?
   Remove each distinct issue time once, both directions if present,
   with fits frozen. Show the range of gains. Count distinct times
   and report the full span. Compare the printed onset symbols with
   the 241 event clocks as a second check on the plot axes.
3. For the no-turn diagnostic the sign was taken before applying
   the angle gate. Repeat keeping every row outside the gate, since
   it has no actual step. For both readings report counts, wins
   by group and the range omitting each group from scoring. Also
   give the score excluding turns already in the proposed direction
   **before the start** of the selected buzzes (the two full minutes
   specified in the plan, requiring a measured turn). These subsets
   depend on a fitted prediction and need not retain class balance.

One agent separately reconstructed every main forecast and another
read the two plots. All 204 main keys and classes, and the 26 plot
keys and classes, matched. No field outcome was held back for
these checks. No change to the original gates or decision.

## Results

The maximum gain in loss units for 182, 186, 199, 244/245, 255 and
259 respectively was 0, 0, 0, .00000747, 0 and .01329592. Their
mean .00221723 saves **0.608%**. The formula uses C(cos d − 1) +
S sin d from the plan, with each group's own denominator and
d in [0, π/9]. For the common step C = .24375789 and S = −.01548320.
Both terms are negative for every positive d in the interval.

There were 20 distinct issue times on 241, 13:58:46.2 to 15:05:46.2
UTC on 29 August. Omitting one time gave gains between .00374 and
.01562. These forecasts can share the same dive. The independent
plot reader had already checked the blue onset symbols when we added
this check. Repeating it on pages 184 and 197 matched all 16 and 25
starts in order within 13 ms. Take the horizontal centre of each blue
fill in the depth panel as in [T-2964](https://github.com/DenisSergeevitch/whales2human/pull/2964),
with the panel and clock from [plot.md](plot.md). A common source for
the symbols and event table would give just this agreement.

| Keep turns away from A or no turn | Recent / all | Straight | Own | Context | Recent | Always | Groups helped | Gain omitting one group |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Last turn, sign before gate | 63 / 114 | .3022 | .3456 | .3501 | .3460 | .3443 | 3 | −.00136 to .00936 |
| Also keep all outside gate | 75 / 133 | .3030 | .3438 | .3540 | .3500 | .3483 | 3 | −.00155 to .00853 |
| Turn before buzz start | 66 / 108 | .3283 | .3417 | .3786 | .3889 | .3848 | 2 | −.01743 to −.00388 |

For all three use the sign from Context toward A's last heading.
The first subset saves 1.17% against Context, but loses to Own,
Always and Straight. In group 255 it leaves only three recent rows
and no older row.

## Checking the wearing intervals

Added 27 December after the above results, before the following
refits. [S95T](../../SOURCES.md#s95t-norway-deployment-clocks)
Table 1 reports a rounded 13.1 h with both sound and motion for
199c. Applied continuously from 16:57:12 minus the known two-hour
offset, that reaches 04:03:12 the next day on the archive clock.
One selection with 199c as A, event 3301 at the 04:16:47.2 issue,
is later. It has a timed mark and measured motion. The table gives
a duration, so a continuous cutoff is only one possible reading.
Repeat the fit removing that issue.

Group 259 is the largest and the only one with a gain.
[S164F](../../SOURCES.md#s164f-double-deployments) Table 3.8 prints
a release for 259b earlier on the same day than attachment. The
listed duration spans midnight and Table 3.4 continues on the next
date. Use the archive clock as planned. To check dependence on this
and every other group, repeat the full fitting loop after removing
each group in turn. The original omissions held the forecasts fixed.
The no-199 refit was in the original plan.
