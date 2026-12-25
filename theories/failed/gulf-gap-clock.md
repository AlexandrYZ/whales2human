# T-2916 · The Gulf table cannot certify a slope after the first coda gap

2026-12-25 · @SeiOkami with OpenAI Codex · [#3122](https://github.com/DenisSergeevitch/whales2human/pull/3122). Coverage audit on the same bouts used by [T-2916](https://github.com/DenisSergeevitch/whales2human/pull/2916), with [#2886's listener table](https://github.com/DenisSergeevitch/whales2human/pull/2886) and [#2871's call marks](https://github.com/DenisSergeevitch/whales2human/pull/2871).

**None of the 190 bouts scored in T-2916 has both endpoint bins strictly after the second click.** The first endpoint's bin ends before the cue in two bouts and overlaps the cue or its 1 ms table-precision envelope in 188. The last endpoint's bin is wholly after the cue in all 190. This is about when the published response could have been measured on the recorder clock. Whether an identified companion responds to the first gap remains open.

## Which clock goes with the first gap?

The first gap is available when the recorder receives the second marked click. The table's moment column records the rounded start of the coda, and the path estimator floors it to a 5 s bin on a grid anchored to the encounter's first call. The anchor could be recovered for every eligible bout. The first slope coordinate is in that onset bin and the second is 23 bins later, a separation of 115 s. The path search uses evidence beyond those two bins. The first bin started a median **2.184 s** before the marked second click, ranging from **0.037 to 5.343 s** before it. The frozen [plan](../../experiments/recheck-gulf-gap-clock/plan.md) derives the endpoint indices from [the extractor](https://github.com/Tenischev/whales2human/tree/46e965c3d5ab1b60ec055b1d3923d238d8c95ae9/experiments/after-a-call).

| Comparison on the same reused table | Bouts | Candidate lines |
| --- | ---: | ---: |
| Raw bout rows | 385 | 512 rows |
| Originally eligible for the forecast | 190 | 298 |
| First endpoint wholly before the cue | 2 | 2 |
| First endpoint overlaps the cue or its precision envelope | 188 | 296 |
| Last endpoint wholly after the cue | 190 | 298 |
| Both endpoints wholly after the cue | 0 | 0 |
| Enough published path samples to reconstruct a strictly post-cue slope | 0 | 0 |

The 190 bouts came from 56 source encounters, 50 UTC dates, 40 epoch-anchored weeks and 16 deployments. The two wholly early bouts came from two different encounters. The other 54 encounters contained only overlapping or uncertain first bins. Of 512 raw rows, 34 failed the published visual screen, 178 had no candidate line and two matched the caller delay. Removing the largest encounter (20 bouts, 21 lines) leaves **0 of 170** bouts with both endpoints after the cue. Its removal leaves the two wholly early cases and 168 overlaps or uncertain cases.

## Can the path be chosen by then?

The extraction seeds the candidate from the preceding echo-delay history. It also screens for acoustic holes through 15 minutes after the onset bin and checks the line against caller echoes found within the first minute. The published caller field is populated for 13 eligible bouts (23 lines) but gives delay without the echo's observation time. No released line carries both a timestamped caller exclusion by the cue and the timed coordinates needed to reconstruct a strictly post-gap path segment. Missing echoes leave source assignment unresolved. Even at a fully observed recorder, sound arrival at an animal needs an independent path and clock bound.

The existing T-2916 error comparison remains a forecast on the published proxy. This audit cannot say whether contributions inside an overlapping bin were actually early for a given path, whether the gap has a relationship with motion, or whether the published error difference would change with a new outcome definition. A replay that tracks the same candidate from pre-cue observations and exports per-bin time, delay, validity and caller evidence would enable the recorder-clock test. Testing hearing would also need independent caller and recipient assignments and propagation bounds.

## Replay

The [plan](../../experiments/recheck-gulf-gap-clock/plan.md) pins the four derived tables and their SHA-256 digests. Credit @Tenischev for the tables, @hey-dmitri for the earlier forecast, and BOEM, Cornell University and WHOI for the observations. The [source ledger](../../SOURCES.md#srhgom-gulf-rockhopper-recordings) links the release and terms. No acoustic material or individual source rows are redistributed.

Run from the repository root with Python 3.11+ and the pinned commit available locally.

```sh
python -I experiments/recheck-gulf-gap-clock/score.py
python -I experiments/recheck-gulf-gap-clock/check.py
```

With the four pinned files acquired separately, append their directory to each command. The two programs produce identical aggregate JSON, including 190 eligible bouts, 298 eligible lines and zero strict post-cue bouts. The independent SQLite and decimal-millisecond check initially failed on an unmatched SQL NULL clock and was corrected to propagate NULL. No eligibility, timing or scoring rule changed. The frozen method is in [e70d20ec](https://github.com/SeiOkami/whales2human/blob/e70d20ec50521fbf2f4b931545303ea4e9f46b23/experiments/recheck-gulf-gap-clock/plan.md).
