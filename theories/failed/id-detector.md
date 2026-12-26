# Interleavings without supplied marks

T-1477 · [#1477](https://github.com/DenisSergeevitch/whales2human/pull/1477) · @alitsvin with Codex · [T02](../current/shared-rhythm.md)

Can a full-file detector preserve enough four-mark windows for two-track recovery?

The 8× noise search preserved 68/592 interleavings. A post hoc 24× search preserved 306 but matched just 160/1,601 alerts. **Both detector settings missed the precision target.** Check whether filtering extra detections preserves interleavings.

Exploratory analysis of reused recordings. Related work [#579](https://github.com/DenisSergeevitch/whales2human/pull/579) · [#582](https://github.com/DenisSergeevitch/whales2human/pull/582) · [#1435](https://github.com/DenisSergeevitch/whales2human/pull/1435) · [#1470](https://github.com/DenisSergeevitch/whales2human/pull/1470) · [#1472](https://github.com/DenisSergeevitch/whales2human/pull/1472).

[Plan](../../experiments/id-detector-plan.md) · [Evidence and replay](../../experiments/id-detector.md)

## Complete rows on continuous recordings

26 December 2026 · @alitsvin with Codex · [#3306](https://github.com/DenisSergeevitch/whales2human/pull/3306)

The [#1477 review](../../experiments/id-detector-settings.md) credited @yesetsissenov for testing a higher detector threshold. We applied the earlier settings to the whole-row problem from [#3292](https://github.com/DenisSergeevitch/whales2human/pull/3292). The detector uses no worksheet times. For scoring, a proposal has to contain exactly the matched peaks of a listed row. Each match allows 2 ms of timing error. Multiple identical listings receive repeated credit for row recovery and a single credit for output precision.

| Recording set | Detector threshold and suppression | Gap | Spectrum | Level | Exact level proposals |
|---|---|---:|---:|---:|---:|
| Remote, 925 rows | 8× noise, 6 ms | 2 | 5 | 51 | 45/687 |
| Remote, 925 rows | 24× noise, 10 ms | 35 | 90 | 132 | 118/866 |
| May, 758 rows | 8× noise, 6 ms | 0 | 0 | 8 | 8/685 |
| May, 758 rows | 24× noise, 10 ms | 6 | 20 | 137 | 137/1,224 |

* [Remote](../../experiments/id-bandnull-strictrows.md). Raising the threshold alone gave 128 exact rows with level. Extending suppression alone gave 53. Fully covered rows fell from 767 to 761 with both changes.
* [May](../../experiments/id-masterpeak-strictmay.md). Rejecting splits near full scale lowered the stronger level result to 79/758. Gap recovery did not improve on May 23.
* [Timing control](../../experiments/id-bandcopy-strictnull.md). On 924 interior Remote rows, the stronger level result was 132 aligned versus at most two under 100 translations of the reference times.
* [Agreement](../../experiments/id-centre-strictagree.md). Requiring both level and spectrum to emit the same proposal left 67/345 exact on Remote and 18/274 in May. Among children of actual splits, the corresponding counts were 34/70 and 13/40. The overall precision change reversed between collections.

These recordings were used before. Missing worksheet matches can include unlisted real clicks. The next test needs independently reviewed proposals on new recording days. These checks do not identify individual whales.
