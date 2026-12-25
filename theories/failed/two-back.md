# [NEW] · A whale's coda two back forecasts its next coda beyond its recent mix

**Failed on the planned test: no detectable gain.** The coda a whale made two codas ago did not measurably improve the forecast of the type of its next coda on the May 2018 recordings. The rival used three things: repeating the last coda (adjusted for the time since it), the whale's repertoire so far in the record, and the share of each type among its codas two to six back. On the May 2018 tags the cue lost **0.0167 bits per coda** (worksheet bootstrap −0.067 to +0.042, 192 codas; 3.2 bits in total). It also lost to a placebo that used the coda three back instead. The interval does not exclude a gain up to about +0.04 bits per coda, so this is a failed forecast, not proof that no effect exists.

The rival's recent-mix term was added by the plan beyond the lane's three named rivals. Against those three alone, the coda two back did help on S04 (post hoc: +0.053 bits, +0.026 to +0.083, positive on all three tags). The recent mix alone gives most of that (+0.037). The recent mix itself contains the coda two back, so the test compares an ordered order-2 term with an unordered order-5 mix. It shows that the coda two back adds nothing detectable beyond the whale's recent mix. It does not show that whales lack sequence memory. **Stage 2 "settled" is not passed and the progress bar does not move.**

Owner @aklto, with Claude Code (Claude Opus 5.5), which chose the question, wrote the plan, the scorer and a separately written recount, and ran them. PR not yet opened. [Plan](../../experiments/two-back/plan.md), frozen in commit `99391c644` before any outcome was computed · [scorer](../../experiments/two-back/run.py) · [output](../../experiments/two-back/output.txt) · [recount](../../experiments/two-back/check.py) · [post hoc](../../experiments/two-back/posthoc.py) and its [output](../../experiments/two-back/posthoc-output.txt) · sources [S19A](../../SOURCES.md#s19a-retagged-deployment), [S04](../../SOURCES.md#s04-may-recordings), [S24G](../../SOURCES.md#s24g-identity-cues).

## The question

Sperm whales repeat one coda type many times. When a whale switches (A, then B), does its next coda go back to A more often than repeating B, its repertoire and its pace predict? Put generally: does the coda two back (t−2) add held-out log-likelihood for the next coda (t) beyond the strongest simple rival? This was the lane's Stage 2 PATTERN question, check "settled".

## Method (full rules in the plan)

- **Type** = click count, in classes 3 to 10 and 11+. The wearer's codas are the rows flagged `Focal = 1`.
- **Scored coda**: it and its two previous wearer codas have ≥ 3 clicks and sit in the same record (an S19A tag or an S04 worksheet), with start-to-start gaps of 0 to 120 s. Codas credited to the wearers of two tags on one day (equal clicks, every gap within 2 ms) abstain.
- **Rival R**: class intercepts and class-specific slopes in log time since the last coda; repeat-last; repeat-last × log time; log of the whale's smoothed repertoire so far in the record; share of each class among codas t−2 … t−6. **Cue C** = R + [class = type(t−2)]. **Placebo** = R + [class = type(t−3)].
- Conditional logit with an L2 penalty of 1, fitted only on the S19A development dates and scored once on S04.

## Result

| Set | Codas | Gain of C over R, bits/coda | 95% interval |
| --- | ---: | ---: | --- |
| **S04 May 2018 (primary)** | 192 on 17 worksheets, 3 tags | **−0.0167** | −0.0669 to +0.0419 (worksheets) |
| sw140a / sw140b / sw143a | 31 / 82 / 79 | +0.066 / −0.106 / +0.043 | |
| S04 rows with a t−3: cue vs t−3 placebo | 175 | −0.0214 vs +0.0094 | |
| S19A development, leave one date out (exploratory) | 890 on 7 dates | +0.0015 (4 of 7 dates positive) | |
| S19A later dates (spent, sensitivity) | 222 on 7 dates | −0.0177 | −0.049 to +0.013 (dates) |
| S24G 2005–2010, no time terms (secondary) | 1,279 | −0.0110 | −0.018 to −0.003 (dates) |

P1 (G > 0 with the lower bound above 0), P2 (every tag with ≥ 10 codas positive) and P3 (beats the placebo) all fail. **VERDICT: FAIL.** The separately written recount rebuilt the 890 development, 222 later and 192 test rows from the source files. It recounted every exclusion and both dispute screens, refitted the models, and printed the same numbers and `RECOUNT VERDICT: FAIL` ([output](../../experiments/two-back/check-output.txt)). The S24G secondary line was not recounted.

The fitted weight on the coda two back was positive (θ = +0.87). Whales do return to an earlier type, but the recent-mix term already predicts this. With the cue in the model, the recent-mix weight turns from +0.36 to −0.45: the two terms carry the same information. After a switch on S04 the next coda returned to A 19 times, repeated B 26 times and was something else 8 times. On those 53 switch rows the cue gained +0.055; on the 139 others it lost 0.044.

**Counts.** S19A 1,423 wearer codas: 43 had fewer than two earlier wearer codas, 162 failed the gap rule, 106 touched a disputed credit (109 flagged rows) and 1,112 were scored (890 development, 222 later). The missing-`Focal` rule removed none. S04: 399 rows on the 17 worksheets, 228 wearer codas, 34 with fewer than two earlier, 2 failing the gap rule, 192 scored; no disputed credits between sw140a and sw140b, and click counts equal `Coda size` on every row.

## Post hoc, after the result (not in the plan)

| Rival changed | S04 gain of the cue | S19A later |
| --- | --- | --- |
| (a) recent-five mix removed (only the lane's three named rivals) | **+0.0529** (+0.0256 to +0.0830), all three tags positive | +0.0003 (−0.018 to +0.027) |
| (b) whole-record repertoire removed, recent mix kept | −0.0349 (−0.093 to +0.034) | −0.0180 |
| (c) recent-five mix added to the lane rival, no cue | +0.0373 (+0.0150 to +0.0553) | +0.0076 (−0.002 to +0.025) |

Read (a) and (c) as a lead, not a result. The separately written recount reproduces (a) and (c) on S04 (+0.0529, +0.0373).

## Post hoc, after the independent review

The reviewer asked whether the verdict depends on how a record is cut, on the dominant date or on the placebo fit. Three checks, [review_posthoc.py](../../experiments/two-back/review_posthoc.py) and its [output](../../experiments/two-back/review-posthoc-output.txt), all leave the verdict unchanged:

| Check | S04 gain of the cue |
| --- | --- |
| (d) repertoire and recent mix also count earlier worksheets of the same tag (S19A records are whole-day tags; S04 worksheets are short); same 192 rows | −0.0141 (sw140a +0.064, sw140b −0.073, sw143a +0.016) |
| (e) development fit without 2015-03-02 (373 of 890 rows) | −0.0195 (−0.068 to +0.036), θ +0.96 |
| (f) placebo with rival, cue and placebo all fitted on the 880 development rows that have a t−3 | cue −0.0202 vs t−3 placebo +0.0037 on 175 rows |

**S04 is not naive for sequence questions.** Two earlier studies used consecutive S04 codas. [T-1901](export-runs.md) counted label changes between consecutive May 2018 codas (272 changes in 389 steps). [T-1741](../current/count-surprise.md) scored count repeats when a whale called again after another whale (gain 0.014950 on 42 returns). Neither scored a wearer's next type against its own coda two back. We had not looked at S04 coda sequences before scoring, but S04 is a reused collection, not an unseen one. The first version of the plan and of this page called it "never used for the type of a wearer's next coda". That was too strong.

**The bootstrap unit.** The interval resamples 17 worksheets. They come from 3 tags on 2 days, and sw140a and sw140b (same day) may hear one exchange. The effective sample is closer to 2 days than to 17 worksheets, so the interval is too narrow if anything. The verdict rests on the sign of G, which is negative. Line (c) suggests a new, testable pattern: the whale's recent five-coda mix forecasts its next coda beyond repeating the last coda, its record repertoire and the time since its last coda. It was chosen after seeing S04, so S04 cannot test it again. The later S19A dates do not show it clearly.

## What this does and does not show

- It does not show that whales lack sequence memory. With click count as the type, 1+1+3 and 5R1 (both 5 clicks) merge, and a return between them is invisible.
- A missed or extra click creates false switches and false returns.
- `Focal` is an annotation role. A nearby whale's codas may be mixed in.
- S04 is two days and three tags (sw140a and sw140b on one day may hear one exchange). It shows transfer to another year and annotation team, not to another population.
- The S24G secondary set has no times, uses the same recordings as S01 `DominicaCodas.csv`, and its date interval excludes zero on the losing side.

## Related work

Closest: [same-call-again](../../experiments/same-call-again/plan.md) and [T-1074](../current/silent-repeat.md) (same-type repeat after an unanswered coda, S19A). Open PRs [#3001](https://github.com/DenisSergeevitch/whales2human/pull/3001) (copying another whale's form vs returning to the wearer's repertoire), [#950](https://github.com/DenisSergeevitch/whales2human/pull/950) (cross-whale tempo drift), [#317](https://github.com/DenisSergeevitch/whales2human/pull/317) (copying a heard type), [#4](https://github.com/DenisSergeevitch/whales2human/pull/4) (partner's next coda) and [#1310](https://github.com/DenisSergeevitch/whales2human/pull/1310) (joining whale). All of these use another whale's coda as the cue. [#595](https://github.com/DenisSergeevitch/whales2human/pull/595) (runs of four identical opening rhythms, which five generators underestimated) is about run lengths of rhythms within excerpts; it does not score a forecast of the next type against a repeat-and-repertoire rival. Here the cue is the whale's own coda two back, fitted on S19A and scored on S04. [T-135](type-switch.md) is a switch spreading between whales.

## Next decisive test

Freeze the post hoc lead (c), the recent five-coda mix beyond repeat-last, repertoire and time, and score it once on wearer codas from a collection not used here, for example the CETI 2023 tag sheets. Use rhythm types (separating 1+1+3 from 5R1) where the labels allow, so that a return between same-length types can be seen.
