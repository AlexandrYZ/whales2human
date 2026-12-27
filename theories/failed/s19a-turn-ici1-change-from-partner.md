# T-4113 · Partner opening interval (ICI1) vs. recipient next-turn ICI1 change in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4113](https://github.com/DenisSergeevitch/whales2human/pull/4113)
- **Frozen plan:** [`experiments/s19a-turn-ici1-change-from-partner/plan.md`](../../experiments/s19a-turn-ici1-change-from-partner/plan.md) (committed in `751ce6d2c` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-ici1-change-from-partner/score.py) · [`check.py`](../../experiments/s19a-turn-ici1-change-from-partner/check.py) (`CHECK_PASS max_diff=0.000e+00`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, 3,933 rows across 18 dates / 23 tags; Dominica Sperm Whale Project via Assayag et al.; one tag view per date to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks on `S19A`: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < t_B_start - t_A_end <= 5.0 s`, same `REC` & `Bout`, `Whale_A != Whale_B`), does partner `A`'s opening interval relative to `B`'s prior opening interval (`ln(ICI1_A / ICI1_B_prev)`) predict `B`'s next opening-interval change (`ln(ICI1_B_next / ICI1_B_prev)`) beyond partner-permutation expectation? Across `17` qualifying dates (`1037` turns), `P1` is **`0.3000`** (`14/17` positive dates, `p = 0.0006`, 95% CI `[0.1693, 0.4406]`). Guards: `G1` `0.3613` (`U=14`, `p=0.0024`), `G2` `0.2992` (`U=17`, `p=0.0005`), `G3` `0.3611` (`U=12`, `p=0.0005`), `G4` `0.0825` (`U=17`, `p=0.2202`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All non-overlapping turns (`0 < gap <= 5.0 s`) with `B` having a prior coda in the same `REC` & `Bout` (`>= 6` turns/date).) | 17 | 1037 | `0.3000` | `0.0006` | `14/17` | `[0.1693, 0.4406]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 6` turns/date).) | 14 | 412 | `0.3613` | `0.0024` | `11/14` | `[0.1825, 0.5202]` |
| **`G2`** (Exclude recording `sw061b00` (`>= 6` turns/date).) | 17 | 753 | `0.2992` | `0.0005` | `14/17` | `[0.1617, 0.4414]` |
| **`G3`** (Restricted to focal tag wearer as recipient (`Focal_B == 1`) (`>= 6` turns/date).) | 12 | 347 | `0.3611` | `0.0005` | `12/12` | `[0.2562, 0.4693]` |
| **`G4`** (Partner-permutation baseline: subtract within-date mean `rho` across 200 deterministic shuffles of `ICI1_A` (`>= 6` turns/date).) | 17 | 1037 | `0.0825` | `0.2202` | `11/17` | `[-0.0449, 0.2042]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Mechanical shared-denominator `ICI1_B_prev` coupling (explicitly subtracted in `G4` via 200 within-date partner shuffles) or shared bout rhythm.
- **Next decisive test:** Test partner-induced tempo shift on independent multi-whale exchanges with verified caller separation.

## Reproduction

```bash
python3 -I experiments/s19a-turn-ici1-change-from-partner/score.py --self-test
python3 -I experiments/s19a-turn-ici1-change-from-partner/score.py --data-dir "$D" --json-out "$D/t4113.json"
python3 -I experiments/s19a-turn-ici1-change-from-partner/check.py --data-dir "$D" --score-json "$D/t4113.json"
```
