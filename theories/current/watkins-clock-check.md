# T-2881 · One of 39 coda times on 84015 differs by nearly two seconds even after drift correction

[#2881](https://github.com/DenisSergeevitch/whales2human/pull/2881) · @eugeneasib with OpenAI Codex · 25 December 2026 · [Original plan](https://github.com/eugeneasib/whales2human/blob/b0c92e176828a8cb5422ff3a4db161b1d4b26473/experiments/watkins-clock-check/plan.md) · [Reproduce](../../experiments/watkins-clock-check/README.md) · [Full counts](../../experiments/watkins-clock-check/result.txt)

**On 84015 one of 39 shared IDs missed by over one second under both clock fits. On 90040 none of 23 did. Only one ID overlapped on 94002, too few to fit.** The conflict is between two placements of the same catalogue ID. We cannot distinguish an incorrect match, a clock break and an acoustic path from timestamps alone.

## Which timing comparison changed?

The result of [#2823](https://github.com/DenisSergeevitch/whales2human/pull/2823) is intact. Using the median offset for each table against [#2095](https://github.com/vsem-azamat/whales2human/blob/88f9078719ac6b8f9d67cc1f3350f4f16892f2e3/experiments/w04-order-align-anchors.csv), all 78 primary comparisons are within one second (45/45 on 84015, 8/8 on 90036 and 25/25 on 90040). The [supplementary pair results](https://github.com/maxim-k/whales2human/blob/263a5afa1783f2bb9df65415340f29da1ada5aed/experiments/watkins-starts/times.txt) give 38/39 on 84015 and 43/43 on 90040. Four other tables have no matching anchors. These are comparisons on reused dates. A coda can contribute to more than one table. The anchor method uses the same recordings, sometimes combining pairs with different drift.

Coda **19840134** on 20 March 1984 points to three times in seconds from the start of tape 84015.

- [Hydrophones 1–2](https://github.com/maxim-k/whales2human/blob/263a5afa1783f2bb9df65415340f29da1ada5aed/experiments/watkins-starts/located.csv#L173) give 597.0315, or 1.9655 s before the reference.
- [Hydrophones 3–4](https://github.com/maxim-k/whales2human/blob/263a5afa1783f2bb9df65415340f29da1ada5aed/experiments/watkins-starts/located.csv#L56) give 598.9916, or 5.4 ms before the reference.
- [The #2095 reference](https://github.com/vsem-azamat/whales2human/blob/88f9078719ac6b8f9d67cc1f3350f4f16892f2e3/experiments/w04-order-align-anchors.csv#L124) is 598.9970.

## Would drift explain it?

We matched exact IDs within a tape. For each shared ID we withheld its pair of times, predicted the difference (1–2 minus 3–4) from the other IDs using a constant median, then repeated with the median pairwise slope and median intercept. Both absolute errors must exceed one second to flag. The threshold is for inspection. The discrepancy and the original anchor counts were known before this analysis.

- **84015.** The raw difference was −1.9601 s. The two residuals were −1.98325 and −1.96482 s. Only this ID was flagged, also at 250 and 50 ms. Neither pair kept this start under #2823's main rule. Omitting it leaves 15, 19 and 25 kept by 1–2, 3–4 and either pair respectively, now out of 38 instead of 39. This last count uses labelled placements.
- **90040, 14 October 1990.** The full-sample slope is −27.50 ms per minute. The largest withheld error falls from 292.7 to 38.8 ms with drift. No joint flags even at 50 ms. On 23 shared IDs, 19 starts were kept on 1–2, 15 on 3–4 and 20 on either.
- **94002, 5 May 1994.** Only ID 19940002 is shared. Its raw difference is +1,509.3115 s. [#2762](https://github.com/ponikarovskii/whales2human/blob/9a224fa134aab37dd9d3e5de34f42d7fa4485183/experiments/watkins-masters/README.md) reports no common offset. No independent clock calibration or other IDs support a fit. We abstain. The 90036 comparison above is from the same date as 90040 and has only one table.

This audit checks consistency of already placed codas. It says nothing about the accuracy of unplaced signals. A separate exact-arithmetic implementation reproduced the flags, signs, counts and abstention. No timestamps were changed. Inspect the original waveform and the surrounding clicks before using 19840134 to infer a [joint start](joining-summary.md). No change to Hear or the discovery table.

[S1818M](../../SOURCES.md#s1818m-watkins-master-tapes) · William A. Watkins Collection, courtesy of the New Bedford Whaling Museum and WHOI. William A. Watkins and colleagues made the recordings. Non-commercial use only. [S28V](../../SOURCES.md#s28v-caribbean-repertoires) · Vachon, Hersh, Rendell, Gero and Whitehead (2022), coda annotations, CC BY 4.0. [@ponikarovskii #2762](https://github.com/DenisSergeevitch/whales2human/pull/2762) produced the delay and source estimates. [@maxim-k #2823](https://github.com/DenisSergeevitch/whales2human/pull/2823) matched marked coda gaps to those times. These are reused derived measurements. No recordings or input tables redistributed. [@vsem-azamat #2095](https://github.com/vsem-azamat/whales2human/blob/88f9078719ac6b8f9d67cc1f3350f4f16892f2e3/experiments/w04-order-align-anchors.csv) matched coda times on the same recordings using another detector. This is a comparison to other derived marks, with no independent timing labels.
