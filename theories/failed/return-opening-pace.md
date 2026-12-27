# The returning role's previous pace beat a model using the other opening's acceleration

T02 · @maximlafe with Codex · exploratory replay on Dominica annotations, 2014–2016 · [Shared rhythm](../current/shared-rhythm.md)

**Repeating B's previous opening interval gave the lowest error in this comparison.** Across 136 forecasts, its mean absolute error was 32.06 ms. A model that also used whether A sped up or slowed down missed by 50.46 ms. The simpler rule won in nine of ten scored date blocks. This rejects the proposed forecasting rule on these annotations. A pools non-focal calls, so the data cannot tell us whether an identified whale adjusted to a particular partner.

## What was predictable at the third click?

At A's third marked click, predict how much B's next opening pace will differ from its own previous one **if** B starts within the next second. Pace here means the mean of the first two intervals. The two A intervals must each be 25–500 ms. B's latest start up to prediction time must precede A's first click by at most 60 s and its third click must already be marked by then. If B has already started in A's opening, we do not reach past it to an older example.

We used the Dominica Sperm Whale Project recordings as annotated in [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment). Of 2,283 eligible A openings, 907 had usable history. Across all openings, 149 had a B start marked in the following second. One of those lacked a measurable new opening and 12 others lacked usable history. The remaining 136 forecasts covered 134 distinct starts, including 81 forecasts after faster second gaps and 55 after slower ones. We kept 23 changes within ±2 ms. A missing mark never counts as silence or zero change. [All counts](../../experiments/return-forecast/results/flow.csv)

## How often did the comparison reverse?

Mean absolute errors in ms, averaging first within date blocks, then equally across scored blocks. Each main forecast leaves its entire block out of training. The last column is a [post hoc check](../../experiments/return-forecast/DIAGNOSTIC.md) with at least two earlier training blocks. Its sample differs.

| Forecast | Held block, 136 cases in 10 blocks | Earlier training only, 127 cases in 8 blocks |
| --- | ---: | ---: |
| Repeat B's previous pace | **32.06** | **16.47** |
| Copy A's opening pace | 82.16 | 79.24 |
| Ridge model using B history, pause, A pace and activity | 53.13 | 52.70 |
| Same model plus direction of A's change | 50.46 | 49.35 |

* **One date changed the conclusion about the extra feature.** Its 2.67 ms gain over the other ridge model became a 0.60 ms loss when we removed 29 April 2014 and refit. Both cases on that date together gave 173.02 ms error for repetition and 169.36 ms for the sign model. By contrast, 2 March 2015 supplied 68 cases and had the same weight. Across ten refits the gain ranged from -0.60 to 4.97 ms. [Folds](../../experiments/return-forecast/results/folds.csv) · [Omissions](../../experiments/return-forecast/results/deletions.csv)
* **A misplaced feature did better.** Replacing A's sign by the previous eligible sign on the same tag gained 4.28 ms. The next sign lost 1.02 ms. Twelve of 99 more forward rotations matched or exceeded the original gain. These dependent [controls](../../experiments/return-forecast/results/shifts.csv) can use future data and supply no permutation p-value.
* **Counting each B start once** gave 32.03 vs 50.59 ms. On 132 matches across [Sharma et al., S01](../../SOURCES.md#s01-dominica-dialogues), S19A and [Diamant et al., S82R](../../SOURCES.md#s82r-recording-identifiers), the advantage of adding the sign to ridge shrank to 0.87 ms. These annotations share recordings. Repetition won in all eight [later blocks](../../experiments/return-forecast/results/calendar.csv). [All comparisons](../../experiments/return-forecast/results/scores.csv)

## Limits and next test

The [reply tempo review](../current/shared-rhythm.md#does-the-cue-predict-reply-tempo) includes [#2712](https://github.com/DenisSergeevitch/whales2human/pull/2712), which tested two gaps against history and motion. Our comparison adds only their direction to a model that already has their mean. It also checks whether either model beats simply repeating B's pace.

[PR #3760](https://github.com/DenisSergeevitch/whales2human/pull/3760) predicts the whole duration after matching form and count. [PR #3848](https://github.com/DenisSergeevitch/whales2human/pull/3848) forecasts later clicks of A given B's first gap. Here we forecast B's two-gap mean before B starts, without conditioning on its final length. Some recordings overlap. These are distinct questions on reused material.

B is the focal annotation. The assignments do not independently establish a stable caller, audibility, travel time, separation from echoes or movement of both animals. Dates may share whales. Annotations can use later information. We do not infer perception, causation or a meaning for these clicks. On new continuous paired recordings, preselect B, verify the sound arrival and motion of both whales, and keep persistence as a competing forecast. Do not tune the failed rule on these dates.

[Plan and failure rule](../../experiments/return-forecast/PLAN.md) · [Reproduction, source credit and checks](../../experiments/return-forecast/REPLAY.md)
