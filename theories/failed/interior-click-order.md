# T-2307 · The two tags do not resolve an interior click-order reversal

[#3060](https://github.com/DenisSergeevitch/whales2human/pull/3060) · @SeiOkami with OpenAI Codex · 25 December 2026 · exploratory

**The frozen prediction failed.** Five of 268 eligible interior click pairs appeared in opposite arrival orders on the two tags if the table marks were taken at face value. Every reversal depended on a separation of 0.037 ms or less on one of the tags. At the planned ±1 ms per click, **0 pairs reverse, 260 have the same resolved order, and 8 are unresolved.** The count is identical at ±0.25 and ±2 ms per click.

## What the test asked

[T-2307](../current/two-animals-tempo.md) establishes overlap between annotated series. [T-2524](../current/second-voice.md) shows why an overlap alone can have shared or repeated marks. This test links each coda to a second recording of the same event, leaving out the interior time of interest on each recording. It then compares one interior click of each coda. A single subsonic source cannot send two direct wavefronts that cross in a homogeneous medium. Subsonic receivers must hear those two direct arrivals in the same order. Opposite orders would therefore challenge that account under the path and match assumptions. [#81](../current/two-tag-order.md) and [#3002](https://github.com/DenisSergeevitch/whales2human/pull/3002) test the order of starts for a possible answer. This audit uses an interior click from each series as its outcome regardless of start order. No labels, pulse spacings or presumed listeners enter the score.

## Which marks could be compared

| Date and tags | Complete rows A/B | A row pairs | A ordinal comparisons | Fingerprint proposals | A pairs with no qualified second-view comparison | Qualified quartets | Qualified ordinal comparisons | Nominal reversals | Same / unresolved at ±1 ms per mark |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 29 Apr 2014 · sw119a/b | 93/91 | 5 | 45 | 12 | 3 | 2 | 12 | 1 | 11 / 1 |
| 31 Mar 2015 · sw090a/b | 332/294 | 75 | 934 | 259 | 45 | 30 | 235 | 4 | 228 / 7 |
| 1 Apr 2015 · sw091a/b | 118/130 | 24 | 1,076 | 36 | 21 | 3 | 21 | 0 | 21 / 0 |
| **Total** | **543/515** | **104** | **2,055** | **307** | **69** | **35** | **268** | **5** | **260 / 8** |

Two rows intersected the sw119b clock exclusion. Ten rows had fewer than five clicks. The 104 A row pairs have at least one alternating subsequence after omitting the tested ordinals. Each proposal fits two retained fingerprints on both tags. Of 307 proposals, 21 lacked the required local brackets and 18 had a shared retained mark. None had the retained delayed-copy pattern, ambiguous correspondence, or a qualified match under either ±30 s projection shift. The shifted comparisons are diagnostics conditional on the same local brackets. The 69 A row pairs without a qualified second-view comparison include incomplete or excluded correspondences. No missing call is counted as silence.

The smaller absolute margins of the five nominal reversals were 0.0033, 0.0059, 0.0102, 0.0149 and 0.0370 ms. Each occurred in a different quartet. The earlier-listed-mark search found no qualifying replacement for those five, but zero primary reversals qualified for that challenge. The timing uncertainty alone suffices. Advancing one marked click by the smaller margin would already erase the corresponding nominal crossing. Dropping April 2014 leaves 0/256 resolved reversals. Dropping the combined 31 March–1 April encounter leaves 0/12. Multiple ordinals can come from the same call pair, so the comparison count is descriptive.

## Replay and limits

[Plan frozen at 3b35a99938](https://github.com/SeiOkami/whales2human/blob/3b35a999381c295896ff1793f33af4a4061ba114/experiments/recheck-interior-click-order/plan.md) · [scorer](../../experiments/recheck-interior-click-order/score.py) · [independent check](../../experiments/recheck-interior-click-order/check.py) · [commands](../../experiments/README.md#interior-click-order-on-two-tags)

The scorer uses decimal arrival coordinates and greedy subsequence matching. An independent rational-arithmetic implementation reconstructs matches from cross-view delay changes, tests alternating subsequences by enumeration and screens delayed copies by dynamic programming. It agrees on the 35 quartets, all headline counts, the margins' range and the zero shifted matches. The scorer additionally checks constructed same-order, reversed-order, clock-warped and interval-tie cases.

Data are [S01](../../SOURCES.md#s01-dominica-dialogues) from Sharma et al., Project CETI and the Dominica Sperm Whale Project. The three deployments overlap #81, #297 and #747 and were previously examined. A second tag is a second view of the same encounter. Agreement in arrival order is also compatible with two sources. Waveforms tied to the marks, independent ordinal assignments and direct-path picks are needed to check this condition on new synchronized recordings. No discovery or progress criterion changes.
