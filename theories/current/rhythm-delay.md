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

## Follow-up on fresh backgrounds

**Removing the single competing click nearest a vacancy reduced false reports at 4 ms from 325 to 2 per 2,000. At 8 ms the count rose from zero to three.** This is the [second plan](https://github.com/eugeneasib/whales2human/blob/8900b2bb990e9177c03bb6bc1711c01cb9a2eccb/experiments/rhythm-delay/nearest-plan.md), frozen after the sweep above. It used another 12 development and 500 evaluation backgrounds and the same D2 reader. The original 365 and 2 were on the earlier panel.

For P5 at 202 ms, omit target click 4 or 5 in each direction. At each lag match the competing center closest to the jittered vacancy, with earlier centers winning ties. In these four challenges every nearest index matched the missing slot. We removed only that competing pulse before adding the target. Building the same background directly from the four remaining pulses gave identical samples in every case. The generator knows the vacancy and the source. D2 sees only the waveform and fixed calibration.

### False complete labels

Each row has 1,000 incomplete target windows (500 per order). Kept counts labels issued both times. The column without competition is a reference on the same backgrounds. The intact and edited mixes share noise, target and competing pulse parameters.

| Lag | Missing slot | No competitor | Intact | Edited | Cleared | Added | Kept | Neither |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 ms | 4 | 1 | 201 | 0 | 201 | 0 | 0 | 799 |
| 4 ms | 5 | 3 | 124 | 2 | 123 | 1 | 1 | 875 |
| 8 ms | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 1,000 |
| 8 ms | 5 | 3 | 0 | 3 | 0 | 3 | 0 | 997 |

At 4 ms all 201 errors with click 4 missing concerned the forward order. With click 5 missing, forward reports fell from 86 to one and reverse reports from 38 to one. The two remaining reports came from the same background (index 460). At 8 ms the three new reports came from indices 314 and 460. In particular, three reports do not represent three independent backgrounds.

### How large was the reduction?

Each background contributes four incomplete windows per lag. R is the intact false rate minus the edited rate. Use 10,000 paired resamples of intact backgrounds stratified by target level. Units below are percentage points.

| Quantity | Estimate | 95% percentile interval | Range omitting one background |
|---|---:|---:|---:|
| R at 4 ms | 16.15 | 14.45 to 17.90 | 16.032 to 16.182 |
| R at 8 ms | −0.15 | −0.40 to 0.00 | −0.150 to −0.050 |
| **R at 4 minus R at 8** | **16.30** | **14.60 to 18.05** | **16.182 to 16.333** |
| Edited rate at 4 minus 8 | −0.05 | −0.15 to 0.00 | −0.050 to 0.000 |

The primary contrast cleared the predeclared two-point margin and positive lower limit. It was positive for 207 backgrounds and zero for 293. It averaged 4.7 points for low targets and 27.9 for high targets. The small residual difference does not establish equivalence.

### Cost on complete pairs

Restore the target click in both orders. Remove the same competitor pulse from both members of the pair. Each row has 500 paired backgrounds. Count an exact label and all six correct gap comparisons in **both** orders. Losses and gains are gross transitions from the intact mixture. The last two columns compare with the 362 correct pairs without competition.

| Lag | Pulse removed | Intact correct | Edited correct | Lost | Gained | Lost vs solo | Gained vs solo |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 ms | 4 | 153 | 202 | 0 | 49 | 161 | 1 |
| 4 ms | 5 | 153 | 168 | 1 | 16 | 194 | 0 |
| 8 ms | 4 | 198 | 198 | 0 | 0 | 166 | 2 |
| 8 ms | 5 | 198 | 241 | 0 | 43 | 127 | 6 |

The loss at 4 ms after removing pulse 5 occurred on background 52. The forward order failed the screen while the reverse order remained correct. All four cells met the two proposed cost limits (at most 20 residual false reports per 1,000 and 10 gross losses per 500). **All four still missed 50% coverage.** At 4 ms after removing pulse 5 there were 28 forward-only and 41 reverse-only readings, 263 double refusals and zero wrong complete pairs. False readings on gap swaps rose from 6 to 46 per 1,000, exceeding the 2% control limit. This shows why success on deletions alone is insufficient.

### Scope and independent checks

Across both families, all three durations and all five missing positions, 4 ms yielded 500 to 35 false reports per 30,000, with 490 cleared and 25 added. At 8 ms the change was 22 to 57, with 12 cleared and 47 added. Each of the 60 post-removal deletion rates met the 2% limit. Complete-pair loss can be greater elsewhere. For 200 ms W2 at 4 ms, removing the fifth competitor pulse lost 30 correct pairs per 500. These broader comparisons are descriptive and share the same 500 backgrounds.

Two signal readers agreed on 345,000 evaluation windows, including 47,421 eligible timing vectors and assignment counts. The independent [scalar recount](../../experiments/rhythm-delay/near_check.py) agreed on 120 rows of 28 fields. A separate [integer-weighted calculation](../../experiments/rhythm-delay/near_verify.py) verified all 12,000 target schedules and reproduced the estimates, intervals and influence ranges. No exclusions or scoring changes.

[Commands and field definitions](../../experiments/rhythm-delay/README.md#follow-up--remove-one-competitor-pulse) · [Deletion and transition counts](../../experiments/rhythm-delay/near-test-counts.txt) · [Complete pairs and controls](../../experiments/rhythm-delay/near-test-pairs.txt)

The nearest pulse can account for most of this lag contrast in this simulator. Removing it also changes interference and can move a beam, endpoint or screen decision. A selective deletion requires information unavailable to D2 on real mixtures. No source attribution or field performance follows. A fresh comparison against deleting a fixed, more distant competitor pulse (for example pulse 3 for these two vacancies) could test whether proximity matters beyond removing one pulse anywhere.
