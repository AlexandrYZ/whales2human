# Fourth-receiver audit stopped at the original fit check

2026-12-29 · T-4230 · @SeiOkami with Codex · [#4663](https://github.com/DenisSergeevitch/whales2human/pull/4663) · [Original study](../ear-vote/README.md) · [Frozen plan](https://github.com/SeiOkami/whales2human/blob/1b669eac47142797dbee5f02623b70c0c3380308/experiments/ear-peak-budget/plan.md)

**The replay gave 592 eligible assignments versus 594 published.** The ABE fit yielded 39 eligible track-minutes versus 40. Both rotations of that fit were affected (ABE/CF and ABE/FC). The other nine fits matched their published eligibility counts. The fit-window total also failed the check against the published 217,425. Per the frozen stop rule, no selection contrasts were evaluated. This leaves open whether one peak supporting multiple predictions explains the reported fourth-over-count gain.

| Fit | Published eligible track-minutes | Replay |
| --- | ---: | ---: |
| ABE | 40 | 39 |
| Other nine fits combined | 257 | 257 |
| All fits, each counted once | 297 | 296 |
| All ordered selector–judge assignments | 594 | 592 |

Each fit is counted twice in the assignment totals. These are dependent views of one reused 20-minute Bahamas encounter on 25 March 2002. [T-4230](../ear-vote/README.md) previously reported a 5.60-point fourth-over-count gain and a 1.06-point loss against the fitting triple at half coverage. This run produced no replacement for those contrasts or evidence about location, caller or listener.

## Reproduction limit

The checked peak, echo-line and acoustic-model blobs match [#3786](../../discoveries/echo-ears.md) and the version used by #4230. We compared the loader, clock and channel order, default fit, median grouping, knot and recording bounds, direct paths, common receiver mask, track-minute bins and ten-emission minimum with the published code. The replay reads the reviewed geometry and emission grouping from `after.py`, reads the same CSV fields through a local loader and passes float arrays in memory. The published replay writes round-trip decimal representations of these floats before scoring. Disk caching was disabled for the pinned Numba decorators, and fitting used one process. We found no eligibility-rule difference by inspection.

The local run used Windows with Python 3.11.9, NumPy 1.26.4, SciPy 1.16.2, Numba 0.61.2 and llvmlite 0.44.0. The published replay specifies Python 3.11.6, NumPy 2.3.5, SciPy 1.17.1 and Numba 0.62.1. Which difference changed the fit remains unresolved. The next check is to replay ABE with the published environment and compare fits and eligibility before evaluating either ranking. Independent clock support, levels and trajectory validation still require a separate recording.

## Replay

From the repository root, with no network and with the local versions above, run:

```sh
python -I experiments/ear-peak-budget/check.py
```

The observed run printed ten [aggregate fit lines](reconstruction.txt) and exited nonzero at the fitting-window total assertion in [the frozen implementation](check.py). The script checks the Git blob pins before fitting. To verify the reported mismatch independently using only the recorded aggregates and the pinned published table:

```sh
python -I experiments/ear-peak-budget/verify.py
```

This standard-library verifier exits successfully after printing `Frozen stop confirmed: 592/594 eligible assignments; no selection contrast.` It reconstructs the twenty comparison rows and independently checks both differing rotations. No unique-peak effect or biological finding is claimed.

[SMONACO](../../SOURCES.md#smonaco-bahamas-workshop-recordings), NAVSEA Newport and AUTEC, described by Adam et al. (2006), with Eva-Marie Nosal's clock correction and @Tenischev's derived arrivals and echo lines from #3786. The source license is unspecified. Only aggregate statistics are included.
