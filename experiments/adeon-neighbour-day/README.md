# T-2986 / #4944 · Neighboring-station forecast

2026-12-29 · @SeiOkami with Codex · [#4944](https://github.com/DenisSergeevitch/whales2human/pull/4944)

Yesterday's detection at the other station did not improve the pooled next-day forecast. The test was inconclusive under the [frozen plan](https://github.com/SeiOkami/whales2human/blob/81d10829b7036cb2fee651698c906b86fe6c6aa4/experiments/adeon-neighbour-day/plan.md) because Charleston Bump had 12 positive forecast days, below the required 20. Savannah Deep had 48.

| Replay | Eligible station-days | Scored station-days | Positive days at Charleston Bump and Savannah Deep | Base Brier | Neighbor lag 1 | Neighbor lag 8 |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| Frozen primary | 1,458 | 1,322 (661 UTC dates) | 12/661 and 48/661 | 0.04257722 | 0.04260693 | 0.04257651 |
| Pulse-supported, 22 available hours | 1,456 | 1,320 (660 UTC dates) | 7/660 and 38/660 | 0.03261413 | 0.03262986 | 0.03262654 |

Both replays scored 25 chronological blocks. The primary fresh-neighbor fit raised loss by 0.070% versus the base and 0.071% versus lag 8. The 95% paired block intervals for the absolute loss reduction were [−0.0000910, +0.0000099] and [−0.0000948, +0.0000181]. The loss reduction stayed negative against either rival when dropping any one primary block. In the stricter replay both intervals also spanned zero.

The base used the target's past two detection flags, the calendar cycle, and yesterday's measured coverage and noise summaries. Training used earlier dates and a calendar gap. The archive effort screen identifies available hours. Detection still depends on the first-file trigger and track filters of [T-2986](../../tools/whale-minutes.md), so the forecast applies to this pipeline's retained tracks. The noise summaries also come from recordings selected by the pipeline. The two stations provide no way to establish which whale was where or traveling between sites. A useful next check would use independently reviewed simultaneous deployments with continuous coverage and enough positive days at both stations.

## Replay

From the repository root with Python, NumPy and the [pinned public Git objects](https://github.com/DenisSergeevitch/whales2human/tree/4033bfba6c847cfc287581e8d2bbcbb09cbef33b/experiments/whale-minutes), run:

```sh
python -I experiments/adeon-neighbour-day/score.py
python -I experiments/adeon-neighbour-day/check.py
```

Expect `CHECK PASS INCONCLUSIVE`. The checker independently rebuilds date eligibility, labels, test-block membership and Brier totals. No inputs are downloaded by the scripts. The four reused deployments are credited in [the plan](plan.md). Coding and verification used Codex. No discovery or progress check changed.
