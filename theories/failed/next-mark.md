# How far off is the next click after a gap in the record?

**Failed forecast · S429C.** After hiding five seconds plus a fraction of a local period, predicting a wait of half a period beat extending the previous rhythm on all 68 qualifying deployment days. A model that moves the final prediction by at most 0.05 periods on average cannot close the gap on this benchmark. Near the last visible click, the ranking reversed on all 68 days.

## What the forecast sees

Take six consecutive, regular intervals ending at time `t`. Call their median `P`. Hide the list up to `E = t + h + uP`, where `u` is a fixed pseudorandom fraction for this starting point. Predict how long to wait from `E` to the first listed mark **strictly after** it. Divide by `P` and cap at one, scoring one even if the list ends. This is a linear wait: 0.99 and 0.01 are almost a period apart.

The old rhythm predicts `F = 1 − frac(h/P + u)`. The midpoint predicts `M = 0.5`. Neither sees what happened inside the gap. Each row uses the same 41,356 starting points and offsets, averaging absolute errors within each region × deployment date first, then giving each date group equal weight.

| Added delay h | Old rhythm | Midpoint | Days old rhythm wins |
|---|---:|---:|---:|
| 0 s (near control) | 0.08771 | 0.25358 | 68/68 |
| 5 s (primary) | 0.34101 | 0.27532 | 0/68 |
| 10 s | 0.35809 | 0.28514 | 0/68 |

Of 150 tag names in the list, 32 had no metadata match and 32 matched Dominica tags were excluded. The other 86 tags contributed 2,886,987 distinct marks after removing 2,339 duplicates. Two of 70 date groups failed the [coverage rule](../../experiments/next-mark/plan.md). The six regions contributed 25, 20, 9, 5, 5 and 4 qualifying groups. At five seconds 5,364 waits hit the cap. Omitting any one group left the excess error between 0.06513 and 0.06630. This is a sensitivity range, not a confidence interval.

## Which experiments can this save?

For any replacement point forecast `A`, the triangle inequality gives

`MAE(A) − MAE(M) ≥ MAE(F) − MAE(M) − mean(|A − F|)`.

At five seconds the paired gap before rounding is about 0.06568149. Even perfectly directed changes averaging 0.05 leave at least 0.01568 excess error. To beat the midpoint by the planned 0.03 requires a mean change of at least 0.09568. That is necessary, not sufficient. This **post hoc** bound applies to the final wait, not to the underlying period: a tiny change in period can move the prediction across a full cycle. Keep the same cases, weights and loss, with no abstentions.

For example, moving halfway to the midpoint changes the forecast by 0.12468 on average, yet still loses by 0.01344. This example was added after scoring.

A poor point estimate can still carry information about probabilities. In a follow-up using the same data, we trained on five regions and predicted the sixth in turn. Splitting by the predicted wait quartile reduced the mean squared probability error at five seconds by 0.0508% against period and interval spread alone and 0.1863% against splitting that context by the offset quartile. Both missed the 1% target. At ten seconds the split beat the offset comparison but lost to unsplit context. Use both comparisons, not just the easier one.

## What failed

[T-1833](silent-beat.md) asked whether the rhythm lined up after selected natural gaps in the same [S429C archive](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) from Tiago A. Marques and the multi-site tagging teams. Here we impose the gap without requiring a regular return. We did not select buzzes or establish what happened during the mask. A missing mark need not mean silence. The date groups are not independent animals, and the archive does not establish who heard whom. Even independent uniform guesses would lose to the midpoint for uniform waits (mean absolute errors 1/3 and 1/4). That example is not a fitted null: the same offset moves both the forecast and the start of the target window. Neither failure rules out a biological clock or a different useful forecast.

[Reproduce the scores or substitute a forecast](../../experiments/next-mark/). A more informative next test would compare a substantially different forecast against the midpoint and context on new recordings with independently checked coverage.