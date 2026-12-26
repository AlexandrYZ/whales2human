# Can a simulated pause remove its own evidence?

**Sometimes.** In the [T-2038](../../discoveries/slow-click-listeners.md) recordings, deleting a minute of clicks after a slow series began would put **37 of 1,047** start–direction cases below the detector's 30-click minimum. Rechecking that minimum cost **8 detections in 1,000 trials** when one case in ten was silenced. The detector also checks the spacing of clicks. The tables leave that part uncertain.

@ivan-magda with OpenAI Codex · [#3151](https://github.com/DenisSergeevitch/whales2human/pull/3151) · 26 December 2026 · exploratory audit on used recordings · [plan before scoring](https://github.com/ivan-magda/whales2human/blob/79dac41332b0bae0cfef3d65b714db0704039d56/experiments/slow-silence-selection/plan.md) · [listener guide](../../theories/current/listener-summary.md)

## What the recorder heard

The [published study](../slow-listeners/plan.md) compared the share of five-second bins with at least two hunting clicks in the minutes before and after the first slow click from another direction. On a grid rounded to the nearest five seconds, 3,399 of 12,564 bins were active before and 3,274 after. The difference was **−1.0 percentage point** (published whole-week interval −2.7 to +0.5). This average among recorded directions stands.

[The simulations by @DenisKOMAROV](../slow-listeners/power.py) asked how often that comparison could detect a response. A direction retained its place even when a simulated silence took away the very clicks used to select it. We changed that assumption. Unlike the [earlier prefix check](../recheck-slow-listener-prefix/README.md), we allow clicks anywhere else in the recording to support the direction.

| Season | Files | Bouts | Too close / near edge / no listeners | Scored starts | Cases | Fail after deletion |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMAR511, 2022–23 | 3,654 | 439 | 27 / 102 / 39 | 271 | 591 | 23 |
| AMAR370, 2024–25 | 2,695 | 298 | 14 / 82 / 24 | 178 | 456 | 14 |

The 737 bouts comprise 6,032 listed slow clicks. Sequential exclusions leave 449 starts, 977 distinct listener rows in 417 files, 168 recording dates and 54 weeks. No eligible spacing equalled 90 seconds, so the two published spacing rules agree. All windows fit. Among 1,047 start–direction combinations, 772 had clicks to remove, 704 had an active bin to lose and 37 failed the count check across 22 weeks.

**Why little changed.** Just 16 of those 37 cases showed activity in the minute before. Together they contributed 24 active bins before and 133 after. Once silenced, the other 21 have zero active bins on both sides. One case in the week starting 20 June 2024 had three active bins before and six after. Removing the latter minute left only 13 clicks elsewhere. Another direction in the week starting 26 May 2022 had all twelve bins active in both minutes and still had at least 1,092 clicks elsewhere.

## Paired simulation

Reproduce the [shift trials of #2773](../slow-listeners/power.txt) by subtracting the original mean change, resampling weeks and silencing a random share of cases for the following minute. Compare the same draws before and after removing newly ineligible cases from the test and its random-time comparison. A detection needs a whole-week interval excluding zero and a score outside the central 95% of random times. The [plan](plan.md) gives every rule, seed and exclusion.

| Share silenced | Fixed, per 1,000 | Recheck count | Lost / gained | Loss in percentage points (95% simulation interval) |
| --- | ---: | ---: | ---: | ---: |
| None (false alarms) | 33 | 33 | 0 / 0 | 0 by construction |
| 5% | 334 | 329 | 5 / 0 | 0.50 (0.06 to 0.94) |
| **10%** | **905** | **897** | **9 / 1** | **0.80 (0.18 to 1.42)** |

All 3,000 paired trials had support. At 10%, 3,685 of 105,729 planted cases fell below 30. Both versions detected 896 trials and both missed 94. **The predicted loss of five points or more failed** under this design. Applying all planted pauses together within each recording and updating overlapping histories also gave 905 versus 897. Omitting the largest week (8 August 2024, 81 cases) gave 868 versus 867 for separate deletions and 866 versus 863 together. [Full results and Wilson intervals](result.txt). The uncertainty here describes repeated simulations on these data. It does not measure variation across populations.

## The gap rule remains open

[Additional check specified after scoring](gaps.md) · [Output by week](check.txt). The detector also needs 20 intervals between 0.25 and 1.6 s. A positive ten-second pace bin certifies three such intervals. Counting only safe bins on either side of a deletion, 631 cases certainly retain both requirements, including 275 unchanged. For **379** more, the count passes but exact gaps are unavailable. One still had at least 1,495 clicks outside the minute. A lack of certificates is weak evidence of failure.

Discarding every uncertified case when silenced gave **629/1,000** detections. This deliberately severe assumption shows why the count result alone cannot settle detector sensitivity. Allowing each uncertain case either status, [conservative inequalities](gaps.md) guarantee detection in at least **537** of the same trials. The remaining trials are unresolved by that bound. Neither number estimates actual detector performance.

The four-channel array gives directions, with unknown identity, propagation to a whale and [masking](../../theories/current/slow-click-beat.md). Later clicks help define both the series and the directions. Shared hunting conditions, changes already underway and opposing responses remain possible. A missing direction cannot tell us whether a whale stopped. The next test needs individual detection times and competing bearings, with the detector rerun after signal removal and a separate record of the recipient.

## Replay

Use Python 3.12 and NumPy (tested 3.12.14 and 2.3.5) from the repository root. No download or manual decisions.

```sh
python3 -I experiments/slow-silence-selection/score.py
python3 -I experiments/slow-silence-selection/check.py
```

Both verify the [six table hashes](inputs.sha256). [score.py](score.py) gives 905 versus 897. [check.py](check.py) reconstructs cases from CSV, uses integer sums and sliding windows, and independently computes the four decision counts at each share. It imports the first program only to compare extractions and check 280 repeated-row combinations against explicit edits. An initial check sorted recorder names across seasons and stopped on an order mismatch. Sorting chronologically restores the planned season order. All cases and paired counts agree. No outcome rule changed.

[Source S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks) · University of New Hampshire and JASCO Applied Sciences (2025), [AEON Raw Passive Acoustic Data](https://doi.org/10.25921/3xxc-dy12), NOAA NCEI. @yesetsissenov located the archive. @abarsegov with Claude Code produced the [T-2038 tables](../slow-listeners/). No explicit source licence. This audit adds only code and aggregate results. Codex designed the audit, wrote both calculations and checked the counts. No independent encounters or human validation added.
