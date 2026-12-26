# T-3593 · Is the gap before a coda tied to its length more than the gap after it?

[PR #3593](https://github.com/DenisSergeevitch/whales2human/pull/3593) · @lebedevilya, plan and first version by an AI agent, corrected with an AI agent · 2026-12-26, corrected 2026-12-27

[Plan](../../experiments/pre-post-pause-asymmetry/plan.md), frozen in [`bfbe5d442`](https://github.com/DenisSergeevitch/whales2human/commit/bfbe5d4423c824da1fc97f5bcddf966654e32063) · [Full report](../../experiments/pre-post-pause-asymmetry/report.md) · [Results](../../experiments/pre-post-pause-asymmetry/results.json) · [Replay](../../experiments/README.md#t-3593-gaps-before-and-after-a-coda-and-its-length)

**Not shown.** The verdict is `SYMMETRIC_OR_NULL`. The plan gives it to every result that does not meet its rule, so it does not mean that the two gaps are equal. The difference is -0.058 (95% interval -0.167 to +0.020, p 0.189). With the length of the neighbouring coda held fixed it is -0.149 (95% interval -0.379 to +0.184, p 0.389). A moderate difference in either direction is not excluded. The work is exploratory and changes no discovery and no progress bar.

## Question

A speaker may need more time before a long phrase (planning) or after it (recovery). In a run of codas labelled as one whale's, is the gap before a coda tied to the length of that coda more, or less, than the gap after it?

## Data and measure

[S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag, Gero, Paradise and Diamant), codas with `Focal == 1`, 989 codas on 14 dates with a gap of at most 10 s on both sides. [S01](../../SOURCES.md#s01-dominica-dialogues) (Sharma et al., Gero and the Dominica Sperm Whale Project) lists about 96% of the same codas, so it is a check of the table and not a second sample.

A gap is the time from the end of one `Focal` coda to the start of the next one on the same tag. `r_pre` is the correlation of the log gap before a coda with the log length of the coda, `r_post` the same for the gap after it. The difference is `r_pre - r_post`. Intervals draw dates. The p value comes from turning the time order around, date by date.

## Result

| Run | Codas | `r_pre` | `r_post` | Difference | Partial difference |
| --- | ---: | ---: | ---: | --- | --- |
| **S19A, planned main run** | 989 | -0.300 | -0.242 | -0.058 (95% interval -0.167 to +0.020, p 0.189) | -0.149 (95% interval -0.379 to +0.184, p 0.389) |
| S19A, centred within coda type, planned | 961 | -0.002 | -0.022 | +0.020 (95% interval -0.095 to +0.062, p 0.667) | -0.038 (95% interval -0.150 to +0.084, p 0.517) |
| S01 by excerpt, planned, faulty clusters | 966 | +0.155 | +0.046 | +0.109 (95% interval -0.011 to +0.230, p 0.125) | +0.198 (95% interval -0.007 to +0.402, p 0.101) |
| S01 by excerpt, real dates, added after scoring | 966 | +0.155 | +0.046 | +0.109 (95% interval -0.067 to +0.229, p 0.407) | +0.198 (95% interval -0.105 to +0.418, p 0.370) |
| S01 by tag, real dates, added after scoring | 982 | -0.154 | -0.171 | +0.017 (95% interval -0.092 to +0.084, p 0.894) | +0.206 (95% interval -0.092 to +0.421, p 0.336) |
| S19A, start to start, added after scoring | 989 | -0.047 | +0.059 | -0.106 (95% interval -0.215 to -0.017, p 0.052) | -0.297 (95% interval -0.563 to +0.101, p 0.169) |
| S19A, end to end, added after scoring | 989 | -0.002 | +0.012 | -0.013 (95% interval -0.111 to +0.053, p 0.745) | +0.135 (95% interval -0.062 to +0.366, p 0.329) |
| S19A, no coda above 10 clicks, added after scoring | 929 | -0.286 | -0.266 | -0.020 (95% interval -0.122 to +0.044, p 0.581) | +0.094 (95% interval -0.119 to +0.301, p 0.437) |
| S19A, no other whale's coda during the three, added after scoring | 252 | -0.451 | -0.391 | -0.060 (95% interval -0.224 to +0.080, p 0.455) | -0.300 (95% interval -0.709 to +0.362, p 0.571) |

**None meets the planned p < .01 rule**, but not every interval contains zero. In S19A the raw difference for the click count is -0.068 (95% interval -0.159 to -0.025, p 0.101), and at gaps up to 5 s it is -0.185 (95% interval -0.274 to -0.088, p 0.050). In S01 at gaps up to 20 s the difference for length is +0.113 (95% interval +0.010 to +0.187, p 0.054) and the partial one +0.221 (95% interval +0.052 to +0.359, p 0.041) (by excerpt, real dates, added after scoring; the planned run gave p 0.057 and 0.033). The signs are opposite. The [report](../../experiments/pre-post-pause-asymmetry/report.md#33-intervals-that-leave-out-zero) lists all of them. The smallest p of 23 runs is 0.027.

Of 10 whales with at least 30 codas, 5 have a positive and 5 a negative difference. Leaving out 2015-03-02 moves the raw difference most (to -0.093). Leaving out 2015-03-26 moves the partial one most (to -0.024).

## Other explanations

- **Arithmetic, the strongest one.** A gap is the time from start to start minus the length of a coda. Neighbouring lengths are close to each other (r +0.92). If starts come at a steady pace, long codas leave short gaps on both sides, and no whale has to plan or recover. From start to start the two correlations are -0.047 and +0.059, from end to end -0.002 and +0.012, against -0.300 and -0.242 for the gaps. These two measures have their own arithmetic: each contains the coda on one side.
- **Turn-taking.** In 735 of 989 cases a coda labelled as another whale's starts between the start of the first and the end of the last of the three codas. The gap may be the time of another voice. The 252 codas without one keep the negative correlations and show no clear difference.
- **Mix of coda types.** Within a type both correlations are near zero (-0.002 and -0.022). This fits a mix of types with different lengths and gaps. It does not show that the mix is the cause.
- **A few long codas.** Without cases that hold a coda of more than 10 clicks the partial difference goes from -0.149 to +0.094.

## S19A and S01 disagree on the sign

`r_pre` is -0.300 in S19A, -0.154 in S01 centred by tag and +0.155 in S01 centred by excerpt. The codas are mostly the same. We found two reasons.

- **Centring.** An excerpt is short. Its own mean takes away slow changes within a tag, such as a stretch of long codas with short gaps. What is left points the other way.
- **Where a coda ends.** 9 long codas of S19A stand in S01 as two or three shorter ones. On the 920 cases that both tables list in the same way, S19A gives `r_pre` -0.277, a difference of -0.009 and a partial difference of +0.218 (added after scoring).

So the sign of the partial difference depends on how a few long codas are cut.

## Earlier work

[T-1105](size-wait.md) and [T-274](long-coda-long-pause.md) asked whether the length of a coda tells when another voice starts. [T-2680](coda-bout-tempo-drift.md) and [T02 pace reset](../current/pace-reset.md) ([#1748](https://github.com/DenisSergeevitch/whales2human/pull/1748)) asked whether a gap goes with a change of pace. New here: the two gaps around the same coda, both between codas labelled as one whale's, are compared by their link to the length of that coda.

## Corrections, 27 December 2026

The [plan](../../experiments/pre-post-pause-asymmetry/plan.md) is frozen and stays as it was. A review on 27 December 2026 found these faults. All corrected numbers were computed after the outcomes were known.

1. **S01 excerpts were counted as days.** The plan took a date from `REC` by cutting a last letter. `REC` names an excerpt, so 108 excerpts passed for days. There are 13 dates. With gaps up to 10 s, p goes from 0.125 to 0.407, and for the partial difference from 0.101 to 0.370.
2. **The run without two tags removed nothing.** The plan used the S06 names `sw15_091a` and `sw15_078c`. S19A writes `sw091a` and `sw078c`. Without them 937 codas are left and the difference is -0.051 (95% interval -0.169 to +0.025, p 0.249).
3. **The planned rows per coda type are not correlations.** The values were centred within date and tag, then split by type and not centred again. The report now shows two centred versions beside them.
4. **The gap was called silent.** It is only the gap between two codas labelled `Focal`. In 735 of 989 cases a coda labelled as another whale's starts during the three codas, in 534 inside one of the two gaps.
5. **A wrong reason was given for S01.** The first report said that S01 has no codas of more than 10 clicks. It has. But 9 long codas of S19A stand in S01 as two or three shorter ones.

## Limits

- 14 known dates from one place. One date, 2015-03-02, holds 303 of 989 codas. Nothing here is a new sample.
- `Focal` is a label in the table. Where there is sound it behaves like a loudness label ([known faults](../../tools/known-faults.md)). We did not check it. Some codas are claimed by two tags. Codas near the surface can be missing, and then a gap looks longer than it was.
- 23 runs were looked at, 13 of them added after scoring. No correction was made for the number of looks.
- The recount was done by a second program of the same agent with the same plan. Nobody else has repeated it.
- A correlation of times does not show planning, recovery or intent.
- `S01/DominicaCodas.csv`, S02, S03 and S782M have no start times and cannot be used.

## Next step

Use recordings from other dates in which the caller was checked on the sound. Fix in advance how long codas are cut, and require the same sign for the gap, from start to start and from end to end. The moments when a whale changes the coda type are one place to look.
