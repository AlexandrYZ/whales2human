# T-4170 · Same-caller vs. cross-caller lag-1 mean-ICI persistence in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4170](https://github.com/DenisSergeevitch/whales2human/pull/4170) (follows up `T-4160`)
- **Frozen plan:** [`experiments/s19a-same-vs-cross-caller-mean-ici-lag1/plan.md`](../../experiments/s19a-same-vs-cross-caller-mean-ici-lag1/plan.md) (committed in `5a9974f37` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-same-vs-cross-caller-mean-ici-lag1/score.py) · [`check.py`](../../experiments/s19a-same-vs-cross-caller-mean-ici-lag1/check.py) (`CHECK_PASS max_diff=1.110e-16`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135, T-4143–T-4147, T-4158–T-4162.

## Plain-language summary

Following up `T-4160`, does same-caller lag-1 Spearman persistence of mean click interval (`Duration / (nClicks - 1)`) exceed cross-caller lag-1 persistence (`rho_same - rho_cross`) in one-view-per-date `S19A`? Across `17` qualifying dates (`2192` pairs), `P1` is **`0.4662`** (`16/17` positive dates, `p = 0.0001`, 95% CI `[0.3299, 0.6054]`). Guards: `G1` `0.3096` (`U=3`, `p=0.2499`), `G2` `0.4532` (`U=16`, `p=0.0002`), `G3` `0.3891` (`U=11`, `p=0.0042`), `G4` `0.5021` (`U=17`, `p=0.0001`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Pairs | `mean(rho_same - rho_cross)` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Non-overlapping consecutive pairs (`0 < gap <= 5.0 s`, same `REC` & `Bout`, `>= 6` same-caller & `>= 6` cross-caller pairs per date).) | 17 | 2192 | `0.4662` | `0.0001` | `16/17` | `[0.3299, 0.6054]` |
| **`G1`** (Tighter inter-coda window `0 < gap <= 2.0 s`.) | 3 | 344 | `0.3096` | `0.2499` | `3/3` | `[0.2002, 0.4249]` |
| **`G2`** (Exclude recording `sw061b00` (`T-2524`).) | 16 | 1592 | `0.4532` | `0.0002` | `15/16` | `[0.3094, 0.5964]` |
| **`G3`** (Restricted to focal tag wearer as second caller (`Focal_cur == 1`).) | 11 | 695 | `0.3891` | `0.0042` | `10/11` | `[0.2003, 0.5743]` |
| **`G4`** (Restricted to `nClicks >= 4` on both calls.) | 17 | 2133 | `0.5021` | `0.0001` | `16/17` | `[0.3393, 0.6806]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Misassigned local whale role numbers (`T-2524`), or bout-level coda-type uniformity shared equally by all callers in a bout.
- **Next decisive test:** Compare same-caller vs. cross-caller tempo persistence within identical coda types on independent recordings.

## Reproduction

```bash
python3 -I experiments/s19a-same-vs-cross-caller-mean-ici-lag1/score.py --self-test
python3 -I experiments/s19a-same-vs-cross-caller-mean-ici-lag1/score.py --data-dir "$D" --json-out "$D/t4170.json"
python3 -I experiments/s19a-same-vs-cross-caller-mean-ici-lag1/check.py --data-dir "$D" --score-json "$D/t4170.json"
```
