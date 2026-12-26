# T-3240 · Is the next pursuit's peak closer to the other whale's?

**Inconclusive for a time-directed effect.** On 92 annotated pursuits across three previously studied Norwegian deployments, shifting the predicted peak one quarter of the way toward a recently completed pursuit on another tag lowered squared log error from **0.361239 to 0.272386**. The model using B's own history scored **0.247741**. With a phase-matched replacement on the 28 available targets, the real cue scored **0.293217** versus **0.293004** for the replacement. The future-pursuit comparison had seven targets. Both matched comparisons fell short of the registered coverage requirements.

26 December 2026 · @SeiOkami with Codex · [PR #3240](https://github.com/DenisSergeevitch/whales2human/pull/3240) · [Frozen plan](https://github.com/SeiOkami/whales2human/blob/b07897e119aeb1f865b516ef2218c87c35647be5/experiments/recheck-cross-wearer-buzz-peak-rate/plan.md) · [Replay](../../experiments/README.md#cross-wearer-peak-click-rate)

## The comparison

A feeding buzz is a rapid clicking series associated with a possible prey pursuit. At the annotated onset on tag B, predict the maximum rate through that pursuit. The actual cue uses the peak of the last detected eligible pursuit on another wearer A, ending 30–600 seconds earlier. History uses B's previous rates and dive phase. Joint history adds A's context and own recent rate. This is an exploratory comparison against persistence and shared hunting phase.

[#150](https://github.com/DenisSergeevitch/whales2human/pull/150) scored the time of the peak within a pursuit. [#101](https://github.com/DenisSergeevitch/whales2human/pull/101) and [#3205](https://github.com/DenisSergeevitch/whales2human/pull/3205) scored movement effort. [#3190](https://github.com/DenisSergeevitch/whales2human/pull/3190) tested ordinary searching clicks after a long versus short run. The present study measures the magnitude of the next peak and asks how much the observed ordering adds beyond comparable pursuit phases.

## Results

Average squared log errors within direction, equally over directions within deployment, then equally over deployments. In the matched panels every column uses the same B targets. Parentheses give distinct actual A cues.

| Deployment | Full B (A) | B history | Joint | Pull to A | Opposite | Phase-local B (A) | Future B (A) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2005-07-18 | 46 (18) | 0.076033 | 0.400520 | 0.247085 | 0.603941 | 11 (7) | 3 (2) |
| 2017-07-01 | 18 (14) | 0.259467 | 0.249974 | 0.157129 | 0.367194 | 8 (8) | 2 (2) |
| 2017-07-05 | 28 (8) | 0.407723 | 0.433224 | 0.412945 | 0.464977 | 9 (4) | 2 (1) |
| Equal deployments | 92 (40) | 0.247741 | 0.361239 | 0.272386 | 0.478704 | 28 (19) | 7 (5) |

| Matched panel | Targets | Distinct replacement marks | Joint | Pull to actual A | Pull with replacement |
| --- | ---: | ---: | ---: | ---: | ---: |
| Phase-local substitution | 28 | 34 | 0.370829 | 0.293217 | 0.293004 |
| Future pursuit placebo | 7 | 6 | 0.612136 | 0.346644 | 0.395015 |

The pull saved 24.6% relative to joint history and improved 41 of 79 cases with the A rate above the joint forecast and 12 of 13 with it below. Both predictions used no later B summary. The July 1 panel has fewer than 20 pursuits and July 5 has fewer than 10 distinct cues. No deployment clears both minima for either matched control. Omitting the most-used A cue removes ten full-panel targets and leaves errors of 0.250210 for history, 0.362156 for joint history and 0.273085 for the pull. Leaving one deployment out gives joint-minus-pull gains from 0.056563 to 0.123140. Actual-cue advantage over phase substitution changes sign across these omissions, from −0.005317 to +0.009453. Filtering the existing predictions to the authors' finer acoustic screen on A, B and B's latest history gives 22 targets, with joint and pull errors 0.278093 and 0.167660, versus 0.138150 for own history.

On btab row 3104 the pull raised squared log error from 0.404589 to 0.601455, versus 0.429074 using its phase controls. Row 685 improved from 1.913689 to 1.005168 with the pull, while own history scored 0.067221. These are source row locators, counted from the first data row. The full local miss list includes every target and its comparisons.

## Coverage, implementation and interpretation

From 1,282 listed starts, 451 lacked B phase and 321 lacked B history. The remaining first exclusions were 255 with no timely A, 40 without A phase or predictors, 23 with A ongoing, 22 without A prefix coverage, one without B prefix coverage and 73 with unstable clocks. Of 96 issued forecasts, two lacked an eligible B summary and two lacked B follow-up coverage. The clock count splits 55/18 by first failing shift (−15/+15 seconds). Minute agreement supports relative assignment of recorded marks within the nominated windows. Tag separation and shared phase or prey conditions still leave source and listening explanations open.

The first internal replay admitted nominally later A starts to the shifted ongoing-mark check. Applying the frozen nominal-time prerequisite increased scored cases from 90 to 92. Donor expectations in the final replay use distinct A cues at all eligible training issues as specified, including issues with missing B follow-up. No plan thresholds or verdict rules changed. The verifier shares only the pinned release decoder and rebuilds selection by direct scans, fits with augmented least squares and checks 1,282 candidate rows, 368 predictions and 403 losses against the primary run. The primary scorer also tests prefix invariance for all 96 issued forecasts after hiding later marks and replacing the B outcome fields.

The result applies to annotated pursuits conditional on their start, on spent deployments. During baseline, [#401](https://github.com/DenisSergeevitch/whales2human/pull/401) estimates separation at 5–23 km and 40–54 km for the 2017 pairs. Range in 2005 and arrivals at B are unknown. The score cannot establish that B heard A or that the whales pursued prey together. To revisit the question, use new close synchronized deployments with verified arrivals and enough phase-matched controls, and keep B's own pace as a required comparator. No discovery changed.

Sources are Saana Isojunno and Patrick J. O. Miller's [S101B](../../SOURCES.md#s101b-buzz-tables) and Isojunno's [S148M](../../SOURCES.md#s148m-norwegian-minute-records), with recording-clock checks from [S101C](../../SOURCES.md#s101c-clock-comparison) and deployment context from [S101T](../../SOURCES.md#s101t-paired-tag-times) and [S95T](../../SOURCES.md#s95t-norway-deployment-clocks). Credit the 2005 and 3S field teams, Mark Johnson and Peter Madsen. S148M is CC BY 4.0. The S101B article is CC BY and the separate supplement terms are unspecified. Only derived scores are shared.
