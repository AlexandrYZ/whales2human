# T-5118 · A second train can supply the timing of a missing click

30 December 2026 · @eugeneasib with OpenAI Codex · [#5118](https://github.com/DenisSergeevitch/whales2human/pull/5118) · [Frozen plan](https://github.com/eugeneasib/whales2human/blob/b7f63c3f182665f9aee0727fe05909b981b74a10/experiments/rhythm-delay/plan.md) · [Code and repeat instructions](../../experiments/rhythm-delay/README.md)

**Moving the competing train from 8 to 4 ms added 365 false full readings and removed two.** This is the planned comparison for P5 at 202 ms with either click 4 or click 5 missing. Each lag has 2,000 opportunities on the same 500 synthetic backgrounds. D2 required a unique peak assignment and estimated the train length without being given the true duration. Even an exact span can accompany a false label.

## What changed when only the lag moved?

A complete label on a four-click target counts as false even if it matches the intended order. The 4 ms condition had 365/2,000 (18.25%) versus 2/2,000 (0.10%) at 8 ms. No opportunity was labelled at both lags and 1,633 were refused at both. With no competitor the count was 10/2,000. Moving from no competitor to 4 ms added 365 and removed all 10.

The difference was **18.15 percentage points**. The 95% paired percentile interval was **16.25 to 20.05**, based on 10,000 resamples of intact backgrounds within the two target level strata. Leaving out one background at a time gave 18.036 to 18.236 points. There were more false reports at 4 ms on 220 backgrounds, fewer on two and equal numbers on 278. Low targets gave 76 versus 2 and high targets 289 versus 0 per 1,000. The prespecified two-point difference and positive lower limit both held. The earlier exploratory pilot with random 4–8 ms lags (80 and 92 per 2,000 for the two deletions) chose this contrast and contributed no test windows.

## Which part of the rhythm failed?

The sweep below is descriptive outside the planned contrast. Drop columns have 1,000 opportunities each. Forward and reverse split the same false reports by the intended order. Near counts reported times at the deleted position within 20 samples of a competing center and farther than 20 from all remaining target centers. Span counts false reports within eight samples of the original 202 ms grid. The last column uses separate, complete pairs.

| Lag (ms) | Drop 4 | Drop 5 | Forward | Reverse | False / 2,000 | Near | Span | Both correct / 500 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Absent | 4 | 6 | 4 | 6 | 10 | 0 | 4 | 359 |
| 0 | 3 | 86 | 55 | 34 | 89 | 86 | 2 | 215 |
| 1 | 2 | 389 | 257 | 134 | 391 | 387 | 1 | 147 |
| 2 | 3 | 421 | 243 | 181 | 424 | 424 | 343 | 168 |
| 3 | 184 | 237 | 304 | 117 | 421 | 420 | 169 | 151 |
| 4 | 201 | 164 | 316 | 49 | 365 | 365 | 183 | 164 |
| 5 | 10 | 65 | 71 | 4 | 75 | 74 | 3 | 194 |
| 6 | 7 | 51 | 57 | 1 | 58 | 56 | 0 | 202 |
| 7 | 0 | 10 | 9 | 1 | 10 | 8 | 0 | 206 |
| 8 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 207 |
| 9 | 1 | 7 | 6 | 2 | 8 | 5 | 1 | 221 |
| 10 | 0 | 2 | 1 | 1 | 2 | 0 | 0 | 221 |

At 2 ms, deleting click 5 alone produced 421/1,000 false labels. At 4 ms, all 201 false reports after deleting click 4 concerned the forward order, and 183 of these had spans within 0.5 ms. None of the 164 false reports after deleting click 5 at 4 ms had such a span. The lag with most errors depends on which slot is missing.

An exact synthetic counterexample is background 0, forward P5 with click 4 removed. The vacant slot is sample 2980. At 4 ms the competing train also has a center at 2980. D2 reported that time and the exact 3,232-sample span. It refused the same target with no competitor and at 8 ms. Conversely, backgrounds 96 and 306 each produced a false report at 8 ms that disappeared at 4 ms. This is a timing compatibility check. Changes in interference, beam choice, endpoints and screen decisions can all affect the result. Proximity alone cannot establish source identity.

## Complete targets and controls

For complete P5 at 202 ms, correctness includes all six comparisons between gaps. Rows partition all 500 backgrounds. Gains and losses compare both-correct pairs with the no-competitor condition.

| Lag | Both correct | Forward only | Reverse only | Any error | Both refused | Gained | Lost |
|---|---:|---:|---:|---:|---:|---:|---:|
| Absent | 359 | 13 | 14 | 0 | 114 | 0 | 0 |
| 4 ms | 164 | 25 | 33 | 0 | 278 | 5 | 200 |
| 8 ms | 207 | 3 | 2 | 0 | 288 | 5 | 157 |

At 4 ms the reader issued 386/1,000 complete-window labels with 364 spans within tolerance. At 8 ms those counts were 419 and 419. Both conditions missed the 50% coverage requirement. Background without target and endpoints alone gave zero labels in both cells. Swapping the two middle gaps gave 8 and 6 per 1,000 respectively.

Only P5 at 200 ms without a competitor met every pilot diagnostic (1/72 family-by-duration-by-lag cells). The 2% deletion budget was exceeded in 60/360 position cells. Across the grid, false reports reached 445/1,000 for a missing first click in simultaneous 200 ms P5. Even the absent-competitor condition has failures. A small count at one lag gives no general safe delay.

[All deletion counts](../../experiments/rhythm-delay/test-omissions.txt) · [Coverage, refusals, six signs and failures](../../experiments/rhythm-delay/test-pairs.txt) · [Paired transitions](../../experiments/rhythm-delay/test-changes.txt) · [Independent arithmetic](../../experiments/rhythm-delay/test-verify.txt)

Two implementations agreed on all 540,000 evaluation windows and on the 62,320 eligible timing vectors and assignment counts. A separate recount matched the 360 rows and the primary interval. No exclusions or changes to the scoring rule. The method extends [T-4955](rhythm-read.md) and its [S4955M](../../SOURCES.md#s4955m) synthetic model. The same calibration, pulse family and four candidate schedules limit transfer. No field evidence or listener claim follows.

## What would separate the explanations?

Keep the 4 and 8 ms challenges on new backgrounds and vary only the competing click nearest the vacant slot versus its other clicks. Preserve the target endpoints and count both lost complete pairs and residual false labels. That test could distinguish support near the missing position from changes elsewhere in the window. See the [start detection guide](start-detection-guide.md) and the [request for existing public validation summaries](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8215953410). Independent timing, source and blind completeness checks on disjoint groups remain open.
