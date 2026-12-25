# [NEW] Two codas at once on the remote recordings: a rhythm tracker does not beat a gap threshold; level and spectrum agree with the published split

Owner @aklto with Claude Code (Claude Opus 5.5). Stage 1, Hear, check "settled", the part about splitting clicks into calls when two whales call at once. [Plan](../../experiments/hear-overlap-split/plan.md) committed before any rule or audio was scored; [scorer](../../experiments/hear-overlap-split/split.py), [independent recount](../../experiments/hear-overlap-split/recount.py), [output](../../experiments/hear-overlap-split/score.txt). Data: [S62R](../../SOURCES.md#s62r-remote-codas), the 33 Haifa sheets and WAV files of the CETI 2022 and 2023 remote recordings in Dominica.

## In short

- **The splitting rule failed.** A rhythm tracker with two constants tuned on 9 file groups reproduced 434 of 925 listed codas on the other 9 groups. The best gap threshold reproduced 444. Difference −1.1 points, 95% group interval −2.8 to +1.2. The tracker got only 5 of 339 overlapping rows right, and the gap threshold none.
- **Level and spectrum agree with the published splits.** This is not proof of two whales. Where two listed codas interleave in time, click level or spectral centroid separates the two rows in 164 of 178 eligible pairs (92%). The other 87 of the 265 pairs were not eligible: 76 contain an exact duplicate row and 11 keep fewer than 3 usable clicks. The same rule separates the odd and even clicks of one listed coda in 24 of 191 rows (13%). Difference +80 points, 95% group interval +64 to +85. Post hoc, after review, the rule was compared with a size-matched chance rate: random splits of each pair's own clicks are separated in 6.8% of draws, against 92% observed.
- **So the bar does not move.** The splitting half of "settled" needed both results, and the rival, a gap threshold, was not beaten. The audio check uses only mono level and spectrum. It cannot tell two whales from one whale's call cut in two by loudness, or a second whale from an echo. See the limits below.

## What was tested

A pair is **interleaved** if the later row starts after the first click and before the last click of the earlier row. That gives 265 pairs in 1,184 rows. Under the broader reading counted before the plan, any click of the later row inside the earlier span, there are 348. Both readings give the same verdicts ([dated note 1](../../experiments/hear-overlap-split/plan.md#dated-notes-while-coding-2026-12-25-after-a-was-scored-before-any-audio-was-scored)).

- **R0, gap threshold (rival):** start a call after any silence over g. g = 0.55 s was chosen on the development groups.
- **R1, rhythm tracker:** give each click to the open track whose last gap it continues best (gap ratio within r), else start a track; close a track after C s without a click. r = 3 and C = 0.6 s were chosen on the development groups.
- **Score:** a listed coda counts as reproduced only if one output call holds exactly its clicks.
- **Audio:** band-pass 2–24 kHz. Per click take the peak level within ±1.5 ms of the mark and the centroid of 2 ms around the peak. Two click sets are "separated" if the Mann–Whitney AUC of either feature is ≥ 0.9 or ≤ 0.1. Clicks within 3 ms of another row's click are left out (930 clicks).

| | development (9 groups) | test (9 groups) |
| --- | ---: | ---: |
| listed codas | 259 | 925 |
| R0 reproduced (all / overlap rows / single rows) | 131 / 1 of 97 / 130 of 162 | 444 / 0 of 339 / 444 of 586 |
| R1 reproduced | 109 / 4 of 97 / 105 of 162 | 434 / 5 of 339 / 429 of 586 |
| precision of calls of 2+ clicks, R0 / R1 | 0.675 / 0.378 | 0.672 / 0.509 |
| interleaved pairs separated by audio | 40 of 46 | 124 of 132 |
| odd/even halves of single rows separated | 11 of 55 | 13 of 136 |

Leaving out any one test group, R1 − R0 ranges from −1.6 to 0.0 points; it never turns positive. Without CETI23-221 to 225, one run of five files holding 535 of the 925 test rows, the difference is 0.0. Leaving out any one group, the audio difference ranges from +73 to +82 points.

## Why the tracker fails

The interleaved rows are mostly two codas of the same rhythm, 0.1 to 0.6 s apart. Of the 265 pairs, 129 are pairs of five-click rows. When two trains share a tempo, the next click of the other whale fits a track's gap ratio as well as its own. Timing alone does not decide the split, and a looser tracker also breaks single codas (precision 0.51 against 0.67). Rows whose clicks lie on another row's clicks within 3 ms cannot be split by timing at all.

## Post hoc checks (after scoring, not in the plan)

- **Duplicate rows.** 78 of the 1,184 rows repeat another row's clicks exactly, for example CETI23-224 rows 2 and 3 and rows 4 and 5, and CETI23-037 rows 3 and 4. 1,106 distinct calls remain, and 212 of the 265 pairs are distinct. Counting each call once: R0 412 and R1 403 of 847 test calls, −1.1 points (−3.0 to +1.1). Audio 181 of 197 distinct pairs against 25 of 199 control rows. The plan's 3 ms exclusion had already dropped every pair with a duplicated row from the audio score, so this recount adds them back once.
- **Echo rival.** A delayed copy keeps every gap. Only 7 distinct pairs have the same number of clicks and all aligned gaps within 5 ms. Without them the audio separates 176 of 190 (93%), against 25 of 199 (13%), +80 points (+66 to +85). The later row is the quieter one in only 106 of 190 pairs (median −1.5 dB). An echo would almost always be the quieter one.
- **The stereo file gives no direction.** CETI22-027 is the only two-channel file. Its channels correlate at 0.94 and differ by one sample on every click, so they are copies of one hydrophone, not a second view. The channel delay separates 0 of its 24 pairs. Exploratory only.

## Post hoc after review (2026-12-25)

An independent reviewer read the branch. These checks answer its points. [posthoc_review.py](../../experiments/hear-overlap-split/posthoc_review.py); the output is at the end of [score.txt](../../experiments/hear-overlap-split/score.txt). None changes a verdict.

- **Grid edge.** The planned tracker grid stopped at the chosen C = 0.6 s. A wider grid (r 1.25 to 8, C 0.2 to 1.5 s) picks the same r = 3 and C = 0.6 s on development, so test is unchanged at −1.1 points. On development the tracker is clearly worse (0.421 against 0.506).
- **Weight of one run of files.** CETI23-221 to 225 hold 535 of 925 test rows, and without them the difference is 0.0. With 9 groups and one dominant group, the interval is rough. The result is "no better than the gap threshold", not "equal to it".
- **Exclusions.** Of the 87 pairs not eligible for the audio check, 76 contain an exact duplicate row, whose clicks all lie on another row's clicks. The other 11 keep fewer than 3 clicks after the 3 ms rule. The written plan says "after removing their shared clicks", but the code also removes clicks within 3 ms of another row's click. Narrowing the exclusion to shared clicks (0.5 ms) leaves the same 178 eligible pairs, 164 separated.
- **Size-matched chance.** The odd/even control rows have 7 usable clicks (median) and the pairs 10. Random relabelling of each unit's own clicks, 500 times, gives chance rates of 6.8% for the pairs and 19.7% for the control rows. Observed: 92% and 12.6%. Pairs exceed their chance rate by +85 points (group interval +78 to +89). Controls fall below theirs, so there is no sign of alternating merges in single rows.
- **Timeline.** The first full run stopped at the first WAV it read (the stereo CETI22-027), before any audio feature was computed. The stereo format was then read from file headers, and the dated notes were committed (`70b36ae80`) before the audio was scored.
- **Not fixed.** The recount repeats the planned rules and so cannot catch design faults. It does not recount the post hoc checks. Whether the annotators used loudness to split rows cannot be tested here.

## Counterexamples

The audio does not separate 14 of the 190 distinct non-echo pairs (separation 0.20 to 0.72): CETI23-037, 157, 163b (two), 190, 203, 203b, 222 (three), 224 (two), 225 and 232. Either these are two whales that sound alike at the recorder or one call listed twice with different clicks. Mono audio cannot say which.

## What this does and does not show

- **Audio support is not identity.** The Haifa annotation team may have used loudness to split interleaved clicks. If so, separation by level is partly built in. The centroid is a second feature, but it is not independent of range either. A separated pair is consistent with two sources. It is not proven to be two whales, and an unseparated pair is not proven to be one ([T-2524](../current/second-voice.md)).
- **Merges.** The odd/even control bounds alternating merges inside single rows. 13% of rows separate, about the chance rate for 3 to 4 clicks a side, so there is no sign of many merged rows. Merges of calls that do not alternate are not tested.
- **Drops** of whole calls are not measured here. See [#1592](https://github.com/DenisSergeevitch/whales2human/pull/1592) and [T-1647](../current/missing-codas.md).
- **Reuse.** These recordings were used by T02, T-126, T-1056, T-1068 and the S62R studies [#1058](https://github.com/DenisSergeevitch/whales2human/pull/1058), [#1178](https://github.com/DenisSergeevitch/whales2human/pull/1178), [#1592](https://github.com/DenisSergeevitch/whales2human/pull/1592) and [#1941](https://github.com/DenisSergeevitch/whales2human/pull/1941). Held-out means file groups not used to tune these rules. Dates are unknown, so groups may share a day. One population.
- **The score is agreement with the published rows,** which are detector output checked by hand (Gubnitsky et al. 2025), not ground truth. The 7-click ceiling of the sheets ([#1941](https://github.com/DenisSergeevitch/whales2human/pull/1941)) also caps what any rule can reproduce.

## Next test

The splitting question needs a reference that is not level: two hydrophones far enough apart to give direction, or two synchronized tags. Then test a splitter that uses that direction on interleaved codas of the same tempo against a gap threshold, on encounters not used to choose it. The [Hawaiian](../current/hawaii-crowding.md) and Watkins multichannel recordings in open PRs ([#3021](https://github.com/DenisSergeevitch/whales2human/pull/3021), [#2924](https://github.com/DenisSergeevitch/whales2human/pull/2924)) are candidates.

## Related open work

[#2922](https://github.com/DenisSergeevitch/whales2human/pull/2922), [#2920](https://github.com/DenisSergeevitch/whales2human/pull/2920), [#2925](https://github.com/DenisSergeevitch/whales2human/pull/2925), [#2912](https://github.com/DenisSergeevitch/whales2human/pull/2912) and [#2909](https://github.com/DenisSergeevitch/whales2human/pull/2909) (@eugeneasib) count sources in constructed mixtures and 2005-table windows. Here the overlaps are real listed codas, scored against a gap-threshold rival. [#2192](https://github.com/DenisSergeevitch/whales2human/pull/2192) and [#2190](https://github.com/DenisSergeevitch/whales2human/pull/2190) (@alitsvin) split one intruding click out of a coda; here whole calls interleave. [#1033](https://github.com/DenisSergeevitch/whales2human/pull/1033) used S62R loudness for joining direction, not splitting. [#494](https://github.com/DenisSergeevitch/whales2human/pull/494) audits W04 boundaries under overlap. [#1564](https://github.com/DenisSergeevitch/whales2human/pull/1564) saw a blind detector merge dense one-channel overlaps. [#1293](https://github.com/DenisSergeevitch/whales2human/pull/1293) resolves one tag overlap by a pulse shift. In the tree: [T-587](../current/pulse-partition.md), and the S62R audio checks of whether 7-click rows are merged calls ([remote sevens](../current/remote-sevens.md)) or cut at a ceiling ([seven ceiling](../current/seven-ceiling.md)). Those look for a break inside one listed row. This page compares two listed rows that overlap.

Credit: recordings by Project CETI and the Dominica Sperm Whale Project; annotations by the University of Haifa team (Guy Gubnitsky, Roee Diamant and colleagues), shared with [Detecting the presence of sperm whales' echolocation clicks in noisy environments](https://arxiv.org/abs/2401.00900) (2024). See [S62R](../../SOURCES.md#s62r-remote-codas).
