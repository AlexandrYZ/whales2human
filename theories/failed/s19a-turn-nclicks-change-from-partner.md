# T-4111 · Partner click count vs. recipient next-turn click-count shift in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4111](https://github.com/DenisSergeevitch/whales2human/pull/4111)
- **Frozen plan:** [`experiments/s19a-turn-nclicks-change-from-partner/plan.md`](../../experiments/s19a-turn-nclicks-change-from-partner/plan.md) (committed in `8dab07483` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-nclicks-change-from-partner/score.py) · [`check.py`](../../experiments/s19a-turn-nclicks-change-from-partner/check.py) (`CHECK_PASS max_diff=5.551e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, 3,933 rows across 18 dates / 23 tags; Dominica Sperm Whale Project via Assayag et al.; one tag view per date to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks on `S19A`: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < t_B_start - t_A_end <= 5.0 s`, same `REC` & `Bout`, `Whale_A != Whale_B`), does partner `A`'s click count minus `B`'s prior click count (`nClicks_A - nClicks_B_prev`) predict `B`'s next click-count shift (`nClicks_B_next - nClicks_B_prev`) beyond within-date partner-permutation expectation? Across `17` qualifying dates (`1037` turns), `P1` is **`0.3771`** (`16/17` positive dates, `p = 0.0002`, 95% CI `[0.2419, 0.5128]`). Guards: `G1` `0.3787` (`U=12`, `p=0.0009`), `G2` `0.3705` (`U=17`, `p=0.0004`), `G3` `0.3221` (`U=11`, `p=0.0042`), `G4` `0.0001` (`U=17`, `p=0.9964`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All non-overlapping turns (`0 < gap <= 5.0 s`) with `B` having a prior coda in the same `REC` & `Bout` (`>= 6` turns/date).) | 17 | 1037 | `0.3771` | `0.0002` | `16/17` | `[0.2419, 0.5128]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 6` turns/date).) | 12 | 383 | `0.3787` | `0.0009` | `11/12` | `[0.2576, 0.4964]` |
| **`G2`** (Exclude recording `sw061b00` (`>= 6` turns/date).) | 17 | 753 | `0.3705` | `0.0004` | `16/17` | `[0.2345, 0.5117]` |
| **`G3`** (Restricted to focal tag wearer as recipient (`Focal_B == 1`) (`>= 6` turns/date).) | 11 | 339 | `0.3221` | `0.0042` | `9/11` | `[0.1534, 0.5113]` |
| **`G4`** (Partner-permutation baseline: subtract within-date mean `rho` across 200 deterministic shuffles of `nClicks_A` (`>= 6` turns/date).) | 17 | 1037 | `0.0001` | `0.9964` | `6/17` | `[-0.0525, 0.0582]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Mechanical shared-term correlation via `-nClicks_B_prev` (explicitly removed in `G4` via within-date partner shuffles) or shared bout coda-type uniformity.
- **Next decisive test:** Test whether a partner's coda length predicts a recipient's switch to a new coda type on independent paired deployments.

## Reproduction

```bash
python3 -I experiments/s19a-turn-nclicks-change-from-partner/score.py --self-test
python3 -I experiments/s19a-turn-nclicks-change-from-partner/score.py --data-dir "$D" --json-out "$D/t4111.json"
python3 -I experiments/s19a-turn-nclicks-change-from-partner/check.py --data-dir "$D" --score-json "$D/t4111.json"
```
