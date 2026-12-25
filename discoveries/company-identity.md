# T-2389 · A lone track can match two simultaneous hunters

The [alone-or-in-company comparison](https://github.com/DenisSergeevitch/whales2human/pull/2389) matched hunters across recordings using the spacing between pulses in their clicks. In 21 cases, the same lone track matched two company tracks that overlapped for at least a minute and were at least 15° apart at the recorder. If those company tracks came from different whales, both matches cannot identify the same animal. Dropping both disputed matches left **365 of 407** pairs and **260 of 274** company appearances in the original test recordings.

Owner @SeiOkami · [#3130](https://github.com/DenisSergeevitch/whales2human/pull/3130) · [Frozen plan](https://github.com/SeiOkami/whales2human/blob/cf910ec247ea97663507cd7abea80ee634b8da13/experiments/recheck-company-identity/plan.md). OpenAI Codex reconstructed the original matching rule and wrote the separate recount. The recount intersects lone-control sets for each concurrent pair. Both implementations read the same pinned inputs and verify their Git blob IDs.

## What changed in the comparison

| Recordings | Matches before → after | Lone controls before → after | Company appearances before → after | Company recordings before → after | Recorder-weeks before → after | Concurrent pair/control cases |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original test groups, all previously used | 407 → 365 | 226 → 220 | 274 → 260 | 226 → 221 | 57 → 56 | 21 |
| Original test groups without the most affected week | 370 → 350 | 218 → 212 | 264 → 256 | 219 → 217 | 56 → 55 | 10 |
| 2022 Northeast Channel development, previously used | 196 → 143 | 94 → 90 | 125 → 103 | 95 → 88 | 24 → 24 | 29 |

The test cases appeared in six recorder-weeks across five deployment strata. The number of recording dates within deployment strata went from 106 to 105. Georges 2022 contributed 22 of the 42 disputed matches in one week. The remaining 20 persisted across the other strata. In all, 18 company appearances lost at least one match and 14 lost every match. The disputed matches carried 197/12, or about 16.42 of the original 274 units of appearance weight. Each surviving appearance again counts once across its remaining controls. Six other test sets gave a lone track more than one candidate in the same company recording without any candidate pair meeting both separation and overlap requirements. These sets were retained under the frozen rule.

Eight pace rows across the test strata and three in development lacked a peak-table row. They could help determine whether a recording had company but could not qualify for identity matching. The original aggregate test support was reproduced exactly. The counts describe these tables and include repeated observations. No sampling interval is estimated because the animals and encounter boundaries are unresolved.

## Scope and replay

This tests a failure of pairwise matching on the actual controls, beyond [T-2310's generic close-spacing count](own-pace.md) and the [T-2788 test of a single track split into two](turned-whale.md). A direction-track split or copy could mimic separate animals. The bottom recorder supplies direction and received timing, with no independent source, direct-path or hearing check here. The analysis uses no earlier behavior or response outcome. The pace and received-level intervals in T-2389, and the number of distinct animals in that study, were not recomputed.

The next test is to distinguish the two company tracks with an independent synchronized view or tag before accepting either match. A new pace or level analysis would need its identity and exclusion rules frozen beforehand.

Run from repository root with Python 3.10 or later and Git. The checkout needs the original table revision `8d2b836245a5619f098f2ba48526efda2dee8cf8` in its Git objects. The replays are offline and require no packages or manual annotation. Input definitions, group mappings and the version are in the [plan](../experiments/recheck-company-identity/plan.md). Use the optional `--cases` path outside the public tree to reconstruct the private witness list.

```sh
python -I experiments/recheck-company-identity/score.py
python -I experiments/recheck-company-identity/check.py
```

Both commands should report 42 disputed test matches in 21 cases, and 365 test matches after abstention. The original recordings are [S-AEON](../SOURCES.md#s-aeon-aeon-recordings), University of New Hampshire and JASCO Applied Sciences, archived by NOAA NCEI ([DOI](https://doi.org/10.25921/3xxc-dy12)). The published derived measurements are credited to @abarsegov and the earlier AEON contributors. Source terms are recorded in the ledger. Only aggregate counts and original code are included here.
