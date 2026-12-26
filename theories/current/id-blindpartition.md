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
