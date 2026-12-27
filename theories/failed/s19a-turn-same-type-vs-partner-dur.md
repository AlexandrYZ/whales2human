# T-4132 · Partner coda duration on same-type vs. different-type turns in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4132](https://github.com/DenisSergeevitch/whales2human/pull/4132)
- **Frozen plan:** [`experiments/s19a-turn-same-type-vs-partner-dur/plan.md`](../../experiments/s19a-turn-same-type-vs-partner-dur/plan.md) (committed in `005ab707f` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-same-type-vs-partner-dur/score.py) · [`check.py`](../../experiments/s19a-turn-same-type-vs-partner-dur/check.py) (`CHECK_PASS max_diff=2.776e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < gap <= 5.0 s`), does partner `A`'s coda duration differ between same-type and different-type responses (`ln(median_durA_same / median_durA_diff)`)? Across `14` qualifying dates (`1093` turns), `P1` is **`0.1846`** (`11/14` positive dates, `p = 0.1372`, 95% CI `[-0.0492, 0.3970]`). Guards: `G1` `0.1733` (`U=9`, `p=0.3503`), `G2` `0.1852` (`U=14`, `p=0.1317`), `G3` `0.0874` (`U=9`, `p=0.6718`), `G4` `0.1888` (`U=14`, `p=0.1308`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Non-overlapping turns (`0 < gap <= 5.0 s`, `guy_coda_type`, `>= 3` same & `>= 3` diff per date).) | 14 | 1093 | `0.1846` | `0.1372` | `11/14` | `[-0.0492, 0.3970]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s`.) | 9 | 415 | `0.1733` | `0.3503` | `7/9` | `[-0.1914, 0.5062]` |
| **`G2`** (Exclude recording `sw061b00`.) | 14 | 778 | `0.1852` | `0.1317` | `11/14` | `[-0.0409, 0.3848]` |
| **`G3`** (Restricted to `Focal_B == 1`.) | 9 | 347 | `0.0874` | `0.6718` | `7/9` | `[-0.2985, 0.4448]` |
| **`G4`** (Use `decision_tree_coda_type` instead of `guy_coda_type`.) | 14 | 1093 | `0.1888` | `0.1308` | `11/14` | `[-0.0408, 0.3866]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Frequency-weighted coda-type durations (the most common coda type in a bout having both higher match probability and a characteristic duration).
- **Next decisive test:** Test whether partner duration predicts type-switching within fixed partner coda types on new encounters.

## Reproduction

```bash
python3 -I experiments/s19a-turn-same-type-vs-partner-dur/score.py --self-test
python3 -I experiments/s19a-turn-same-type-vs-partner-dur/score.py --data-dir "$D" --json-out "$D/t4132.json"
python3 -I experiments/s19a-turn-same-type-vs-partner-dur/check.py --data-dir "$D" --score-json "$D/t4132.json"
```
