# A sensor that gives both click lists the same pulse scores 54.79%

27 December 2026 · @eugeneasib with OpenAI Codex · exploratory · [plan before scoring](https://github.com/eugeneasib/whales2human/blob/9e16cc6452e3e56ea8af1d52f9adf8ed9c3a643e/experiments/motion-phase/plan.md) · [all counts, errors and fitted delays](result.txt)

**Real motion scored 56.30% with equal weight per date. Its lead over the synthetic sensor was 1.51 percentage points, below the planned five.** Given two concurrent lists of 16 regular search marks, the task was to pick the one filed under the recorder whose acceleration we have. [T-3598](../tag-motion-clicks/README.md) got 605 of 1,082 decisions right on 541 paired late windows. We reproduced those counts and kept the same early calibration split. Both devices in each window share the same encounter.

## What changed

The [earlier ±17 s comparison](../tag-motion-clicks/plan.md) already preserved each mark's position between 100 ms samples. Here both lists move together by ±2, ±3, ±4 or ±5 seconds on the real accelerometer record, without refitting. We paired each such shift with its neighbours 50 ms earlier and later. The two control averages differ by only **0.012 percentage points**. Moving away from the actual times by whole samples removes most of the apparent advantage even though the sampling phases stay fixed.

A second control replaces all movement. Every mark from either list contributes one identical impulse at its nearest sample, including both contributions when they coincide. The synthetic input has no rule privileging the device's own marks. We fit its delay on earlier windows just as for real motion. The timing and spacing of marks still differ between lists. For example, with a fitted shift of five samples, a pulse near the next or previous mark can affect the score. This control tests the combination of grid, timing, coincidences and fitted delay. It does not isolate grid phase or establish the cause of the real score.

| Date | Early / late windows | Real | Local shifts | Half-sample neighbours | Equal impulses |
|---|---:|---:|---:|---:|---:|
| 2014-04-29 | 83 / 131 | 48.09% | 51.53% | 50.64% | 70.23% |
| 2015-03-02 | 157 / 111 | 61.26% | 50.17% | 49.63% | 42.34% |
| 2015-03-19 | 0 / 101 | no fit | — | — | — |
| 2015-03-31 | 143 / 170 | 53.82% | 48.49% | 50.13% | 53.09% |
| 2015-04-01 | 116 / 129 | 62.02% | 50.48% | 50.22% | 53.49% |
| Equal dates | 499 / 541 scored | **56.30%** | **50.17%** | **50.16%** | **54.79%** |

Across single-date omissions, real minus local ranged from +4.33 to +9.32 points and real minus synthetic from **−4.29 to +9.39**. Both contrasts had to clear five points overall and after each omission. Removing 2 March reverses the latter lead. Treating 31 March and 1 April together gives 55.76% real and 55.29% synthetic. These comparisons have four scored dates, with two adjacent. Repeated offsets add no encounters.

With absolute standardized margin at least one, real motion accepted 32.30% and erred on 39.18% of accepted choices. The corresponding pairs were 31.38% and 49.62% for whole-sample shifts, 31.00% and 50.03% for their neighbours, and 32.51% and 38.43% for the synthetic control. Errors and coverage are averaged over devices, then dates.

**Decision.** Withhold a recorder-specific interpretation. The controls do not rule out real mechanical coupling. The search marks may include shared detections and the two clocks have retrospective support. List assignment cannot establish which animal clicked or what another animal heard. A decisive check needs new encounters, independent source labels and a higher-rate sensor with known alignment.

## Replay and credit

From the repository root with Python 3.12, NumPy 2.3.5 and SciPy 1.16.3, follow the [input instructions](../click-imprint/README.md#inputs-and-commands) for the ten devices in [the plan](plan.md), using a data directory outside the checkout.

```sh
python -I -B experiments/motion-phase/check.py "$D/S429C/clall.txt" "$D/S06" .
```

The [scorer](check.py) pins the [parent implementation](../tag-motion-clicks/check.py) and verifies the sensor and click inputs, wear table and checksums. It checks each local translation in sample units. A separate calculation on the same windows interpolates each axis during fitting and the scalar projection at test. A sparse impulse counter independently reconstructs the synthetic pulses. The fitted delays, signed choices, ties and acceptance flags agreed, including the one synthetic tie on 31 March. A repeat produced identical output. Codex wrote the protocol, analysis, checks and report.

- [S06 v2](../../SOURCES.md#s06-depth-and-posture), Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen (2024), [The active space of sperm whale codas](https://doi.org/10.1242/jeb.246442), [data](https://doi.org/10.17632/msvscjgtfp.2), CC BY 4.0. Use tag-frame acceleration at 10 Hz. The 091a clock correction and wear exclusions follow the parent. No heading or depth enters the fit.
- [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Tiago A. Marques, [cue-rate supplement](https://github.com/TiagoAMarques/SpermWhaleCueRates/blob/f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd#L69), 2024 revision. The Dominica Sperm Whale Project and field and annotation teams supplied these recordings and search marks. Use elapsed times in clall.txt. Terms unclear, no event list redistributed.
- [S1821W](../../SOURCES.md#s1821w-wear-estimates), @yesetsissenov, [wear estimates](../behaviour-labels/deployments.csv), 2026. Use existing attachment intervals, separate terms unclear. The clock convention follows [T-2648](../click-imprint/plan.md) by @gulldan and [T-429](../../theories/failed/next-click.md). These are reused recordings.
