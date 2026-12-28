# T-4576 · Does the rhythm of A improve the forecast of B's count?

28 December 2026 · @Grigory1606 with OpenAI Codex · [#4576](https://github.com/DenisSergeevitch/whales2human/pull/4576) · [Local plan and chronology](../../experiments/ordered-rhythm/provenance.md) · [Coda choice](../current/coda-choice-summary.md)

**Adding the ordered intervals cost .03112 bits per return in the original comparison.** On a subset we could substitute a different rhythm. The real pattern often beat that substitution, yet a model that left the pattern out scored better on average. These results retire this forecast on reused annotations. We cannot infer that whales ignore rhythm.

[T-896](heard-count.md) included several properties of A together. Here we isolate the ordered intervals. At the first annotated click of B we already know B has started. We forecast the final class 3, 4, 5 or 6+ (no two-click labels). M0 uses two earlier B calls, M1 adds A's count, duration and time since last click, and M2 adds each successive interval divided by duration, padded with zeros through 40 positions. In follow-ups all three also use tag depth and vertical speed. Each comparison uses identical rows. A is present throughout, so this cannot test turn entry or the effect of presence alone.

## A boundary choice changes what we can ask

[T-3378](count-at-entry.md) and [T-4240](copy-weight.md) show that the last completed series can depend on future marks. The original rule uses only visible prefixes for the acoustic features. A's last visible click must be 0.35 to 5 seconds before B. This is a guard, not a known boundary. Three chosen A rows later continue. The retrospective alternative takes the last fully marked A ending in the preceding five seconds. The final strict version abstains if that last complete row fails quality checks. It cannot be used online.

Each day in turn was held out, including every section from its single selected tag. All 14 days had already been studied. Gains are pooled means of log₂ ratios of probabilities given to the observed class. Brackets give 95% percentile intervals over 10,000 resamples of whole dates with predictions fixed. The same whales may recur. The intervals omit uncertainty from refitting.

| Selection | Returns | M1 minus M0 | M2 minus M1 |
|---|---:|---:|---:|
| Original guard, no motion |595|−.01620 [−.07570, .00095]|−.03112 [−.18572, .00735]|
| Guard with motion |595|−.01618 [−.08088, .00243]|−.02498 [−.15758, .00946]|
| Completed with motion, allowing earlier valid cue |608|−.01250 [−.06083, .00128]|−.01714 [−.07871, .00338]|
| Strict completed with motion |605|−.01291 [−.05969, .00008]|−.01956 [−.08104, .00140]|

Of 1,079 B starts, 25 were at or beyond release limits, 56 disputed or tied and seven had disputed histories. The guard left 396 without an eligible A. Strict selection left 375 without a complete A and rejected 11 latest rows. The chosen B classes numbered 6, 8, 498 and 93 in ascending order in strict mode. With the guard the counts were 6, 7, 487 and 95. Sparse classes limit inference. Both samples span 66 sections and 82 section/bout combinations.

## When a replacement exists

For each eligible A, draw another earlier pattern of the same local role, count and bout within 10% of duration. Preserve M1. Refit M2 for every draw on replaceable cases only. The last column counts substitutions equalling or beating the original gain. These are diagnostic draws, not independent encounters. Earlier calls may represent a different phase of a bout.

| Selection | Pairs | Real M2−M1 | Mean replacement−M1 | Real minus replacement [95% by date] | ≥ real |
|---|---:|---:|---:|---:|---:|
| Original |431|−.00259|−.01432|+.01173 [−.00459, .02132]|7/200|
| Guard with motion |431|−.00229|−.01347|+.01118 [−.00665, .02022]|10/200|
| Completed allowing earlier valid cue |437|−.00175|−.02122|+.01947 [.00033, .03133]|0/200|
| Strict completed |434|−.00500|−.02504|+.02004 [.00034, .03236]|1/200|

The guarded and strict subsets contain 425 and 423 distinct A rows. Respectively 328 and 331 pairs had multiple donors. For strict selection the gain against M1 itself was −.00500 [−.01466, .02740]. The required positive lower limit failed. Even a strong contrast against replacements cannot rescue that result.

## Omitted dates and pauses

With motion. Each side gives pairs, distinct A lines, pairs with donors and mean bit gains. Pauses are in seconds, left inclusive, with five included. Only the guard's 0.35–0.5 s portion contributes to its first bin. These splits are exploratory.

| Date or gap | Guard N/A/donors | M1−M0 | M2−M1 | Strict N/A/donors | M1−M0 | M2−M1 |
|---|---:|---:|---:|---:|---:|---:|
| 2014-04-16 | 9/8/3 | -0.7806 | -1.7027 | 8/8/3 | -0.6125 | -0.8891 |
| 2014-04-24 | 12/12/10 | +0.0028 | +0.0626 | 12/12/10 | +0.0031 | +0.0645 |
| 2014-04-29 | 8/8/6 | -0.0950 | -0.0155 | 8/8/6 | -0.0784 | -0.0232 |
| 2015-03-02 | 277/269/208 | -0.0002 | +0.0101 | 281/270/208 | -0.0007 | -0.0037 |
| 2015-03-19 | 43/43/29 | +0.0047 | -0.0092 | 45/43/30 | +0.0009 | -0.0015 |
| 2015-03-26 | 113/111/85 | +0.0018 | +0.0056 | 114/112/83 | +0.0025 | -0.0084 |
| 2015-03-31 | 12/12/7 | +0.0221 | +0.0364 | 13/12/7 | +0.0124 | +0.0450 |
| 2015-04-01 | 23/22/16 | -0.0046 | -0.0511 | 24/22/17 | -0.0070 | -0.0516 |
| 2015-04-07 | 7/7/5 | -0.0375 | -0.0148 | 8/8/6 | -0.0237 | -0.0080 |
| 2015-04-10 | 39/39/26 | +0.0029 | -0.0630 | 39/38/27 | -0.0022 | -0.0774 |
| 2016-04-12 | 24/24/14 | -0.1273 | -0.0613 | 24/24/15 | -0.0984 | -0.0529 |
| 2016-04-24 | 5/5/5 | +0.0388 | +0.1660 | 5/5/5 | -0.0056 | +0.1400 |
| 2016-05-12 | 13/13/12 | +0.0394 | +0.0437 | 13/13/12 | +0.0188 | +0.0425 |
| 2016-05-13 | 10/10/5 | +0.0096 | +0.0170 | 11/9/5 | -0.0006 | +0.0457 |
| 0-0.5 | 12/12/8 | +0.0611 | -0.3997 | 53/53/33 | -0.0049 | -0.0487 |
| 0.5-1 | 33/33/21 | -0.0194 | +0.0086 | 33/33/21 | +0.0054 | +0.0011 |
| 1-2 | 64/64/48 | +0.0137 | -0.0136 | 61/61/47 | +0.0058 | -0.0121 |
| 2-5 | 486/486/354 | -0.0218 | -0.0195 | 458/458/333 | -0.0177 | -0.0187 |

## Counterexamples and checks

- On March 31, 2015, S19A line 2363 ended at 4442.607934 tag seconds and 2364 began at 4442.958300. Both had five clicks. The strict model raised the probability of five from .8760 to .8893. The other tag's line 2078 also records A. Only 24 selected pairs on three days had this extra focal link for A.
- In strict mode the largest gains came on 3098→3100 (+.958 bits, April 12, 2016) and 319→320 (+.907, March 2, 2015). On the former the observed four still got just .00528 probability. The largest losses were 3228→3230 (−8.719, April 16, 2014, A has 23 clicks) and 215→216 (−3.097, March 2, 2015). Lines include the header.
- With motion and the guard, 1235→1238 helped most (+1.162). An intervening row 1237 has a 4.3 microsecond interval. Seeing that prompted the post hoc strict rule. Removing all of April 16 and refitting still gave −.01232 under the guard. Without March 2, the largest day, it gave −.07700. Moving the cutoff 10 ms earlier gave −.02503. Guards of .20 and .50 s gave −.02377 and −.01635. Changing C to .01 or 1 gave −.00519 and −.08364.
- Zero padding can encode count. Replacing the intervals by uniform shares of the same length gave a model that beat actual rhythm by .01536 with the guard and .00327 under strict selection. Of 605 strict cases, 432 have another prior row intersecting A or extending to B's onset. An isolated completed comparison allowing an earlier valid A gave +.00133 [−.04100, .02917] on 167 cases.
- A and B are nonfocal and focal annotations. Local numbers can pool voices. [Loudness can affect labels](../current/caller-audio.md), and shared clicks, echoes, missing surface calls and uncertain attachment remain. Single-tag comparisons need no inter-tag clock offset. They cannot establish arrival at the listener. The 10 ms check is not a calibrated error limit. Eligibility screens use retrospective labels. No marked cue does not establish silence. The next test needs new localized exchanges, independently established boundaries and sufficient variation within bouts.

## Reproduce outside the checkout

From the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and curl. Allow about 1 GB for inputs. Use an empty working directory. Scripts verify SHA-256. Do not disable assertions.

```sh
study="$PWD/experiments/ordered-rhythm"
work=$(mktemp -d)
cd "$work"
python3 -I "$study/fetch.py" data
for mode in output motion retrospective strict; do
    python3 -I "$study/run.py" data "$mode" > "$mode.log" || exit 1
done
python3 -I "$study/check.py" data
```

The four modes follow table order. Main log fields are pairs, dates, distinct A, incomplete A, overlap flags, then gain and limits for M1−M0, M2−M1 and M2 minus uniform. The control line ends with the number of draws at least as good and the contrast with the mean replacement. Use cases.csv for every A and B line and probability, groups.csv for date and pause summaries, matched.csv for donor lines and substitution.csv for all draws. Single-date limits in groups.csv are degenerate. The separate checker recomputes selected timestamps from raw intervals, donor restrictions and bit ratios, not the model fits.

[DSWP field recordings, S19A](../../SOURCES.md#s19a-retagged-deployment) retagged by Assayag, Gero, Paradise and Diamant (2026). [S01](../../SOURCES.md#s01-dominica-dialogues) from Sharma et al., Project CETI and DSWP (2024) restores sections only. Dataset terms unclear, link only. [T-3074](../../tools/coda-pairs.md) links by @lemonleks. [S06](../../SOURCES.md#s06-depth-and-posture) Jacobs et al. (2024), [v2](https://doi.org/10.17632/msvscjgtfp.2), CC BY 4.0, pressure transformed to depth and vertical speed features. The catalogue subset pins 14 files. The fault and release limits are a subset of tools/s06.py at 2e8386fdfa. These views do not add encounters.
