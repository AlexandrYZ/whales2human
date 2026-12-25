# T-2846 · The same ordinary click train is not reliably tracked by two hydrophone pairs

**Engineering gate fails on both main tapes.** For ordinary-paced five-click windows assigned to one source by hydrophones 3–4, the second pair uniquely matches only 127 of 1,062 and 78 of 674 windows. Among these timing matches, 65/127 (51%) and 55/78 (71%) retain one source label; the frozen hurdle required 25% match coverage and 80% label continuity on each tape. This does **not** show that the whales stopped clicking or that the acoustic signals did not come from a single animal.

@hey-dmitri with OpenAI Codex · 25 December 2026 · [#2846](https://github.com/DenisSergeevitch/whales2human/pull/2846) · parent [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762), listener goal [#1415](https://github.com/DenisSergeevitch/whales2human/pull/1415). [Frozen plan](../../experiments/watkins-track-crosscheck/plan.md), publicly committed in [`ea516c802246`](https://github.com/hey-dmitri/whales2human/commit/ea516c8022465093c65daa11d76b52c5d9d2740d) before the six click tables were opened. No changes to the plan after scoring. No new independent encounters or discovery/progress change.

## Why this matters

A test of whether a whale changes its ordinary search pace after another's coda needs to follow the same listener across the event. [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762) provided ordinary and social click times and local direction tracks on Watkins tapes; it had too few clean fast openings to test W01, and too few expected coda/listener bouts for #1415. [#2823](https://github.com/DenisSergeevitch/whales2human/pull/2823) audits marked coda starts instead. Here we asked whether independently processed pairs retain the same local label over an ordinary-paced sequence, using a label-blind temporal match. Labels are not independently identified whales. Either pair can split or merge a source, and two physical paths or different emissions can share timings.

## Result against the planned comparison

Five disjoint clicks from one primary label separated by 0.2–2 s; align to a second pair using the four published cross-channel clock fits and an extra ±100 ms lag allowance. Match all five with no more than ±3 ms relative discrepancy; count every possible alignment to distinguish no match, unique, ambiguous. Secondary labels are examined only after an alignment, but the provided tables already select source-assigned marks. Fixed offsets shifted by 20, 47, 133 s are negative comparisons. No caller/recipient assignments or prospective hearing claims; two detections of the same emission would be copies, not two voices.

| Tape and primary pair | Eligible | Missing | Ambiguous | Unique | All five one label | Shift unique (20,47,133 s) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 83022, 34 | 1,062 | 828 | 107 | 127 (12.0%) | 65/127 (51.2%) | 0, 0, 1 |
| 84015, 34 | 674 | 563 | 33 | 78 (11.6%) | 55/78 (70.5%) | 0, 0, 0 |
| 83022, 12 (reverse) | 528 | 377 | 98 | 53 | 21/53 (39.6%) | 0, 0, 0 |
| 84015, 12 (reverse) | 263 | 165 | 48 | 50 | 21/50 (42.0%) | 1, 0, 0 |
| 90040, 34 (drift, parent development) | 717 | 253 | 185 | 279 | 173/279 (62.0%) | 1, 2, 2 |
| 90040, 12 (drift, reverse) | 738 | 466 | 60 | 212 | 146/212 (68.9%) | 1, 0, 1 |

Neither main date passes alone: both have >=20 unique matches and satisfy the <=10% shifted-match hurdle, both fail coverage and continuity. Descriptive Wilson intervals **per matched window**, not encounter-level confidence, are 42.6–59.7% and 59.6–79.5%. A one-label primary train can thus be broken into several labels on the second pair even when its five times line up. Earliest illustrative fragments (window number in ordered disjoint primary windows, secondary local IDs in temporal order): 83022 window 44, 38/33/36/36/36; 84015 window 12, 5/5/5/5/4. These IDs do not establish identity or direction of a second animal. The shifted results suggest the time pattern isn't usually recovered by those displacements, not that the selected paths are direct; tied/alternative matches abstain. 

## Challenge the result

- Tight vs loose 2/3/5 ms tolerances: main 83022 unique 116/127/113, coherent 65/65/61; 84015 unique 62/78/78, coherent 42/55/63. On 84015 at 5 ms conditional continuity crosses 80% but yield remains low. No setting passes both tapes. As expected, loosening can turn unique matches into ambiguous ones rather than increase unique counts.
- Excluding every window sharing even one secondary mark with another unique match leaves 57/110 (51.8%) and 45/67 (67.2%) coherent; the failure is not only duplicated secondary detections. Reverse directions also fail.
- **Potential lead, not a tested forecast:** conditioning on the first four secondary labels agreeing gives fifth agreement in 65/71 and 55/57 (91.5%, 96.5%). But these windows were selected by the successful five-time match, and are only 71/1,062 and 57/674 of eligible windows. A prospective version must stop matching at four clicks, then evaluate the fifth without selecting on it. This cannot rescue the original gate.
- 90040 yields more matches with the parent drift correction, but fails label continuity both directions. Do not combine it with main dates.
- The first pair direction is selected by parent assignment share, the second pair also depends on the same separation method. Shared detector biases, missing detections, echo paths, multiple sources in the same direction, uncalibrated path/clock uncertainties, and unknown reference channel remain. A change in label can be fragmentation of the same animal, a false primary join or false alignment, not a behavioral change. No source of silence or completeness of annotation is known. The illustrative 20 independent-window binomial pass probabilities for true coherence 90% vs 60% are 0.957 and 0.051; actual windows are correlated and only two main date groups are available.

Independent check: a separate SQLite range-join implementation reconstructed groups with SQL lag/row number, searched candidate alignments by indexed SQL time ranges, and matched all 11 counts in 72 panels (3 tapes × 2 directions × 3 tolerances × 4 offsets), plus run, remainder and boundary-exclusion counts. Both implementations written separately by Codex; not an independent annotation or biological replication. Full [outputs](../../experiments/watkins-track-crosscheck/output.json), [check](../../experiments/watkins-track-crosscheck/check.txt), [replay](../../experiments/watkins-track-crosscheck/README.md).

## What would open a response test

The recipe is not adequate to establish stable tracks across ordinary clicks on these tapes. Validate a joint four-channel separator on manually labelled or planted direct/echo sequences, with known clock/reference metadata and a fixed recovery/false-join/fragmentation gate. Then use synchronized named recipients, verified arrivals and continuous prior and later pace/depth/motion on new dates. No W01 ending, reply, pace change or movement response was scored; no biological negative inference. More useful future observations are already coordinated in [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8050091756), so no duplicate request.

Source: [S1818M](../../SOURCES.md#s1818m-watkins-master-tapes), [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762), recordings by William A. Watkins and colleagues; **William A. Watkins Collection, courtesy of the New Bedford Whaling Museum and WHOI**. Non-commercial terms; use pinned published derived timings only, no tape audio or raw click table reproduced.
