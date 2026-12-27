# T-4110 · Partner coda duration vs. recipient next-turn duration change in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4110](https://github.com/DenisSergeevitch/whales2human/pull/4110)
- **Frozen plan:** [`experiments/s19a-turn-duration-change-from-partner/plan.md`](../../experiments/s19a-turn-duration-change-from-partner/plan.md) (committed in `5daf86842` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-duration-change-from-partner/score.py) · [`check.py`](../../experiments/s19a-turn-duration-change-from-partner/check.py) (`CHECK_PASS max_diff=2.776e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, 3,933 rows across 18 dates / 23 tags; Dominica Sperm Whale Project via Assayag et al.; one tag view per date to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks on `S19A`: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < t_B_start - t_A_end <= 5.0 s`, same `REC` & `Bout`, `Whale_A != Whale_B`), does partner `A`'s duration relative to recipient `B`'s prior coda (`ln(dur_A / dur_B_prev)`) predict `B`'s next duration change (`ln(dur_B_next / dur_B_prev)`)? Across `17` qualifying dates (`1037` turns), `P1` is **`0.2788`** (`15/17` positive dates, `p = 0.0002`, 95% CI `[0.2025, 0.3529]`). Guards: `G1` `0.3074` (`U=14`, `p=0.0008`), `G2` `0.2679` (`U=17`, `p=0.0001`), `G3` `0.1960` (`U=12`, `p=0.0603`), `G4` `0.0947` (`U=17`, `p=0.0066`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All non-overlapping turns (`0 < gap <= 5.0 s`) with `B` having a prior coda in the same `REC` & `Bout` (`>= 6` turns/date).) | 17 | 1037 | `0.2788` | `0.0002` | `15/17` | `[0.2025, 0.3529]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 6` turns/date).) | 14 | 412 | `0.3074` | `0.0008` | `12/14` | `[0.1774, 0.4375]` |
| **`G2`** (Exclude recording `sw061b00` (`T-2524` ambiguous label 2) (`>= 6` turns/date).) | 17 | 753 | `0.2679` | `0.0001` | `15/17` | `[0.1908, 0.3436]` |
| **`G3`** (Restricted to focal tag wearer as recipient (`Focal_B == 1`) (`>= 6` turns/date).) | 12 | 347 | `0.1960` | `0.0603` | `9/12` | `[0.0156, 0.3518]` |
| **`G4`** (Partner-permutation baseline: within each date, subtract the mean `rho` across 200 deterministic shuffles of `dur_A` (removes mechanical `1/dur_B_prev` shared-denominator coupling) (`>= 6` turns/date).) | 17 | 1037 | `0.0947` | `0.0066` | `14/17` | `[0.0385, 0.1461]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Shared bout-level tempo drift, regression to the mean via `dur_B_prev` appearing in both numerator/denominator (explicitly checked against a within-date partner-shuffle null in `G4`), or misassigned local whale roles.
- **Next decisive test:** Test partner-driven duration adjustment on new multi-tag exchanges with verified caller separation and direct-path acoustic arrival checks.

## Reproduction

```bash
python3 -I experiments/s19a-turn-duration-change-from-partner/score.py --self-test
python3 -I experiments/s19a-turn-duration-change-from-partner/score.py --data-dir "$D" --json-out "$D/t4110.json"
python3 -I experiments/s19a-turn-duration-change-from-partner/check.py --data-dir "$D" --score-json "$D/t4110.json"
```
