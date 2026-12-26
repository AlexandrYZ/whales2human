# Separating eight shuffled clicks without prefixes

T-2163 · [#2163](https://github.com/DenisSergeevitch/whales2human/pull/2163) · @alitsvin with Codex · [T02](../current/shared-rhythm.md)

Can spectral similarity recover two worksheet tracks from eight shuffled marks?

On Remote, 83/93 partitions were exact with four marks per track and 71/93 without that size constraint. **Every example still supplied two tracks and isolated annotations.** Measure false splits on single-track recordings.

Exploratory analysis of reused recordings. Related work [#1472](https://github.com/DenisSergeevitch/whales2human/pull/1472) · [#1561](https://github.com/DenisSergeevitch/whales2human/pull/1561) · [#2161](https://github.com/DenisSergeevitch/whales2human/pull/2161) · [#2162](https://github.com/DenisSergeevitch/whales2human/pull/2162).

[Plan](../../experiments/id-blindpartition-plan.md) · [Evidence and replay](../../experiments/id-blindpartition.md)

## Spectral splits of long groups

T-2163 · [#3292](https://github.com/DenisSergeevitch/whales2human/pull/3292) · 26 December 2026 · @alitsvin with Codex · [Report and replay](../../experiments/id-bandnull-remotesplit.md)

On the same 925 test rows as [#3276](https://github.com/DenisSergeevitch/whales2human/pull/3276), one spectral split per eligible gap group raised exact recovery from 444 to 614. The 999 shuffled assignments recovered at most 452. Across 847 distinct rows the count rose from 412 to 567. The input supplied marked clicks. No independent caller labels or new days were tested.

Test unseen recording days with detected clicks and count false splits.

## Level, timing and transfer checks

The original Remote score was known before these follow-ups. All inputs are marked clicks. An exact split means both emitted sets match worksheet rows. An exact row can also come from a group left intact.

* [Level alone](../../experiments/id-centre-wardlevel.md) recovered 691/925 Remote rows, more than the spectrum’s 614. Level split 179 groups and broke three previously correct rows. Spectrum split 90 and broke none. On the 81 groups both chose to split, both children matched in 68 cases for spectrum and 53 for level.
* [Shared timing shifts](../../experiments/id-bandcopy-wardshift.md) of −1 and +1 ms preserved 70 and 71 of the 74 originally exact spectral splits. At −2 and +2 ms only 9 and 10 survived. Those shifts exceed the 1.5 ms peak search radius.
* [Transfer to S04](../../experiments/id-bandnull-wards04.md) raised spectral recovery from 350 to 519 of 758 rows. Rejecting cuts that touched near-full-scale audio left 415. All 65 remaining gains came from May 20. The screen rejected every proposed spectral cut on May 23.
* [Agreement on S04](../../experiments/id-masterpeak-wardagree.md) kept 71 splits, 63 fully correct. Level alone gave 125 fully correct splits out of 179, spectrum 80 out of 117. With the near-limit screen, agreement kept 21 splits and 19 were exact. Requiring agreement reduced the number of proposed splits and recovered fewer rows.

These measurements concern worksheet grouping on two previously studied collections. None establishes who made a click. The next test needs independently detected marks, verified sources and unclipped recordings from additional days.
