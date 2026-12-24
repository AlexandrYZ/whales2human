# T-2651 · Does a whale match the loudness of the voice it just heard?

**Not supported: the apparent development advantage comes from one sequence, and the later date does not reproduce it.** Across 30 B1–A–B2 sequences the raw level improvement is **+1.471 dB** and actual-minus-decoy Delta is **+2.299 dB**, above the frozen 1 dB threshold. But 28 sequences are exact Delta ties, later Delta is **−0.0159 dB**, and deleting the single dominant clip changes overall Delta to **−0.0071 dB**. The frozen verdict is **inconclusive**, not level matching.

24 December 2026 · exploratory, both encounters reused · @siriusfreak with Kimi · [#2651](https://github.com/DenisSergeevitch/whales2human/pull/2651) · [Plan before outcomes](../../experiments/loudness-mirror/plan.md), commit `f7a29eec46bf5875a7d3b9bcfe7bfc17b6233562` · [Replay](../../experiments/loudness-mirror/README.md)

## The unusual prediction

After wearer B calls, another voice A calls, and B calls again, does B's second coda approach A's received level? Measure `abs(B1 − A) − abs(B2 − A)` in dB. Subtract the same improvement using at least three other non-wearer codas in the clip, matched to A's click count within one. Positive Delta means the actual intervening voice predicts more than the local voice inventory.

This differs from [T-1616](https://github.com/DenisSergeevitch/whales2human/pull/1616), which compares company with alone; [T-2561](https://github.com/DenisSergeevitch/whales2human/pull/2561), which measures a 15-second change off Hawaii; and [T-2387](https://github.com/DenisSergeevitch/whales2human/pull/2387), which mirrors spectra rather than level. Those studies share recordings but do not supply this score.

## Results

| Date | Sequences | Nonzero Delta | Raw I | Delta | Reading |
| --- | ---: | ---: | ---: | ---: | --- |
| 20 May 2018, development | 16 | 1 positive / 15 ties | +2.90493 | +4.61397 | One outlier carries the mean |
| 23 May 2018, later | 14 | 1 negative / 13 ties | +0.03658 | −0.01592 | No transfer |
| **Equal-date overall** | **30** | **1 positive / 28 ties / 1 negative** | **+1.47075** | **+2.29902** | **Inconclusive** |

The sole positive sequence is `sw140b_Coda_11` worksheet rows 29, 31, 33 (header is row 1): Delta **+27.68380 dB**. Removing that clip makes development Delta zero and overall Delta **−0.00707 dB**. The sole negative sequence is `sw143a_Coda_3` rows 17, 18, 19: Delta **−0.31836 dB**. These are conditional examples, not independent replications.

The support rule required positive raw I on both dates, overall Delta ≥1 dB, positive Delta on each date and after every clip deletion. The later Delta and the dominant-clip deletion fail. Overall raw I remains positive only because the same outlier is large.

## Measurement and checks

The primary level is T-1616's convention: fourth-order zero-phase 2–20 kHz band-pass, mean energy 5–14 ms after each click's strongest point, median over at least two unclipped, non-overlapping tail windows per coda. It avoids most first-pulse clipping but does not recover calibrated source level.

- Development funnel: 52 focal triples; 35 overlap/horizon failures, one insufficient-decoy abstention, 16 scored. Later: 36 triples; 17 overlap/horizon failures, five insufficient-decoy abstentions, 14 scored. No otherwise eligible triple was removed by the double-credit screen.
- The unclipped first-peak sensitivity gives development 13 sequences, raw +1.80175 and Delta +1.66245; later three sequences, raw −0.48804 and Delta zero. It does not rescue the claim.
- The simplified whole-clip simulation detects a planted 1 dB effect in **964/2000 (48.2%)** replicates and makes 0/2000 null detections. This does not provide confirmation power or repair the later contradiction.
- Reversing B1 and B2 negates the aggregate scores by construction. An independent implementation reproduced all primary sequences and scores within rounding, the 18 double-credit rows and the conservative null count; [checks and corrections](../../experiments/loudness-mirror/checks.md). No threshold, endpoint, decoy rule or clip selection was changed after seeing a result.

## Strongest limitations

Range, head orientation and propagation can change all three levels. Caller labels themselves depend partly on loudness, which can create or suppress mirror structure. The many exact ties show that the effective non-tied evidence is only two sequences. `Focal` is not independently localized identity; ToA is not a measured arrival at the listener. Selecting an observed B2 says nothing about whether A causes B to call. Both dates have served earlier studies, and the two clips of 20 May are not independent encounters.

No discovery or translation-progress check changes.

## Next decisive test

Use calibrated, non-clipping recordings on at least five independent encounters with independently localized callers and measured arrival order. Keep the actual-versus-decoy mirror and 1 dB threshold fixed. Require enough non-tied B1–A–B2 sequences on every encounter, report every exclusion, and test whether B's orientation and recent level trend explain the result before interpreting accommodation.

**Source.** Gubnitsky, Mevorach, Gero, Gruber and Diamant, with DSWP/CETI collection and annotation credits in [S04](../../SOURCES.md#s04-may-recordings). Public first-sheet worksheets and mono 60 kHz FLACs are checked against the existing manifests. Separate dataset terms remain unclear; no audio, worksheets or coda levels are republished.
