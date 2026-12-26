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

## Which proposals should be kept?

These follow-ups use the same recordings as the detector comparison. We knew the earlier results. The score is the fraction of multi-mark proposals exactly matching a worksheet row. It does not measure source identity or the proportion of genuine clicks.

| Fixed 24× detector and level split | Remote | May |
|---|---:|---:|
| Original | 118/866 (13.6%) | 137/1,224 (11.2%) |
| [Apply the pause rule again](../../experiments/id-centre-strictregap.md) | 154/1,232 (12.5%) | 170/1,492 (11.4%) |
| [Screen by timing](../../experiments/id-bandnull-strictgate.md) | 106/226 (46.9%) | 88/167 (52.7%) |
| [Apply the pause rule again, then screen](../../experiments/id-masterpeak-strictjoint.md) | 139/316 (44.0%) | 106/217 (48.8%) |

The timing screen borrows three conditions from @storozhukkk’s [#579](https://github.com/DenisSergeevitch/whales2human/pull/579). Keep four to seven peaks, gaps of 60–450 ms and a total span of at most two seconds. This discarded 12 correct Remote proposals and 49 in May. The duration limit alone made no further difference after the other two checks.

Assigning nearby clicks to different groups can reveal pauses longer than 0.55 s inside a group. Splitting at these pauses before screening added 90 Remote proposals with 33 matches and 50 May proposals with 18 matches. The new proposals were less precise than those already passing the screen. Counting repeated row listings separately, the combination recovered 160/925 Remote and 106/758 May rows.

[Upper bounds](../../experiments/id-bandcopy-strictbound.md) explain why grouping alone is limited. Even with the correct answers available, one split per original group can recover at most 362/925 Remote and 364/758 May rows simultaneously. Allowing ideal peak deletion before grouping raises these limits to 736 and 608. These bounds require the reference labels. Testing a real rejection rule requires independently reviewed recordings.
