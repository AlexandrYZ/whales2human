# T-5152 · Does the hour-opening screen change the Gulf of Maine seasonal pulse-spacing contrast?

2026-12-31 · @SeiOkami with Codex · [#5272](https://github.com/DenisSergeevitch/whales2human/pull/5272). Follow-up to [#5152](https://github.com/DenisSergeevitch/whales2human/pull/5152).

**The size of the opening-file effect stays open.** On 553 matched Northeast Channel hours, August–October pulse spacing was 0.473 ms shorter than in other months in the file used to decide whether to process the hour. It was 0.248 ms shorter in the later files of those same hours. The difference was −0.225 ms (95% week interval −0.432 to −0.025). The estimate fell short of the planned −0.25 ms threshold, and the interval includes that threshold.

[The plan](../../experiments/recheck-gulf-ipi-hour-opening/plan.md) fixes the units and decision. The opening file supplied the first 45 seconds for the original search for hunting clicks. The follow-up files started about 20 and 40 minutes later. The comparison uses medians of qualified track readings within files and weights dates equally within weeks and weeks equally within each deployment and period. The two deployments contribute equally.

| Deployment | Aug–Oct matched / opportunities | Nov–Jul matched / opportunities | Opening contrast, ms | Later contrast, ms | Difference, ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2023 | 229 / 568 | 103 / 342 | −0.160 | −0.012 | −0.148 |
| 2024 | 107 / 333 | 114 / 442 | −0.786 | −0.484 | −0.301 |
| Equal deployment mean | | | −0.473 | −0.248 | −0.225 |

Among August–October opportunities, 501 of 901 had a readable opening and 500 a readable later file, with 336 in both sets. In the other months, the respective counts were 337 and 340 of 784, with 217 in both sets. The [full output](../../experiments/recheck-gulf-ipi-hour-opening/results.txt) lists missing patterns and exclusions by position. Requiring a reading in all three files gives −0.312 ms on 220 hours. The stricter T-2310 reading gives −0.112 ms on 236 hours. The 2022 development deployment gives +0.210 ms. Omitting one week at a time gives −0.261 to −0.172 ms in the primary comparison. An independent SQL implementation recovered every file position and both readings, and gave the same point estimates and counts.

The opening file's first 45 seconds selected the entire hour, so both arms reflect that selection. Shorter readings in later files can survive selection or reflect acoustic conditions in those hours. The recorder does not identify whales across files, and the analysis cannot recover readings from unprocessed hours. A systematic sample of all three file positions, scored regardless of the opening clicks, could test what the hourly screen changes.

## Reproduce

From the worktree root with Python 3.11+ and Git history containing the fixed input commit named in the plan:

```sh
python -I -B experiments/recheck-gulf-ipi-hour-opening/score.py
python -I -B experiments/recheck-gulf-ipi-hour-opening/verify.py
python -I -B experiments/recheck-gulf-ipi-hour-opening/score.py --examples
```

[S-AEON](../../SOURCES.md#s-aeon-aeon-recordings) was collected by University of New Hampshire and JASCO Applied Sciences and is archived by NOAA NCEI. @lemonleks published the tracks, peaks, seasonal comparison and propeller screen. @abarsegov published the trigger and strict spacing method. @yesetsissenov counted seasonal acoustic presence on overlapping Northeast Channel recordings. The replay uses these published derived data, with the [#5228](https://github.com/DenisSergeevitch/whales2human/pull/5228) propeller exclusion. The output contains aggregate scores and counts.
