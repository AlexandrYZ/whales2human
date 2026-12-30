# When two buoys disagree, one of them is often right

T-5110 · [#5110](https://github.com/DenisSergeevitch/whales2human/pull/5110) · 30 December 2026 · @raphaelorlev with Claude Code

[Plan](https://github.com/raphaelorlev/whales2human/blob/e425d33885949cc0274cc79901d43ca14f1189ca/experiments/eight-ms-veto/plan.md) · [Locked estimates](https://github.com/raphaelorlev/whales2human/blob/1dbec3934e0ed2c5b14dd5084508baba0d4f8a1f/experiments/eight-ms-veto/predictions.csv) · [Counts](../../experiments/eight-ms-veto/results.txt) · [Replay](../../experiments/eight-ms-veto/README.md)

**Every conflict came from the 8 ms cutoff, none from the physical limits. Whether dropping the cutoff helps on other dates stays open: only two of six dates supplied trials, and the plan needed more.**

## The question

[T-4710](../failed/buoy-votes.md) asked two buoys when a pulse would reach a third. If their estimates were more than 8 ms apart, or the buoys were too far apart in time for the distance between them, the rule ignored both and used the local tempo. That cost seven hits net in 16 conflicts. @eugeneasib [asked](https://github.com/DenisSergeevitch/whales2human/pull/4710#issuecomment-8184264694) which condition was responsible and whether the loss could be recovered while keeping the physical checks.

## What we found

**The cause.** All [16 conflicts of T-4710](../../experiments/eight-ms-veto/conflicts.txt) differ by 8.06 to 11.81 ms and pass both the distance limit and the ±2 s window. So do all seven conflicts on the other dates. The physical checks therefore cost nothing at this step, and the whole 1.91-point loss was recoverable with them in place.

**Why falling back loses.** A hit means landing within 4 ms. Two estimates more than 8 ms apart cannot both be hits, but one can. In T-4710 one witness was right in 15 of 16 conflicts, witness 1 in seven and witness 2 in eight. Local tempo was right once. The slot number carries no information about which witness to trust, it is only the cyclic order of the buoys.

**On the dates that suggested the change** (after the fact, [counts](../../experiments/eight-ms-veto/old_dates.txt)), using witness 2 in a conflict gives 316 hits of 452 instead of 309, and a gain of 6.49 points over the best single rule instead of 4.58. Witness 1 gives 315 and 6.35. Both would clear the five-point goal, but these dates chose the rule and cannot confirm it.

**On six other dates**, with the plan and estimates published first:

| Date in December 2023 | Pairs | Conflicts | Old rule | Witness 2 in a conflict | Witness 1 in a conflict |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7 | 3 | 2 | 2 | 1 | 1 |
| 15 | 134 | 5 | 102 | 104 | 104 |
| 30 November, 10, 11 and 14 | 0 | 0 | | | |
| Total | 137 | 7 | 103 | 104 | 104 |

The plan required ten conflicts on three dates, and pairs on five dates. We have seven on two, and pairs on two. **Both planned questions are inconclusive.** With equal weight per date the new rule scores 15.92 points lower, which is one lost hit among the three pairs of 7 December. Without that date it is 1.49 points higher. Neither number should be used. One witness was right in four of the seven conflicts, local tempo in one.

## Limits

The six dates are new for this rule, not untouched. We had scored [another rule](https://github.com/DenisSergeevitch/whales2human/pull/4908) on them and knew its totals. Several buoys can hear the same reflection. Witness marks may come after the target, so this is no warning in advance. Species, callers and what any animal heard are unknown.

## What would settle it

Take dates used in neither study with at least three working buoys. Count side-only conflicts first, and open the fourth channel only once there are ten on three dates. Conflicts were 16 of 452 and 7 of 137 pairs, so expect to need a few hundred pairs. A better rule would say *which* witness to trust from information available before the outcome, for example how steadily each one tracked the previous three intervals. Always taking a fixed slot can recover only about half of these cases.
