# T-4168 · Same-caller vs. cross-caller lag-1 coda duration persistence in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4168](https://github.com/DenisSergeevitch/whales2human/pull/4168) (follows up `T-4158`)
- **Frozen plan:** [`experiments/s19a-same-vs-cross-caller-duration-lag1/plan.md`](../../experiments/s19a-same-vs-cross-caller-duration-lag1/plan.md) (committed in `413396f2a` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-same-vs-cross-caller-duration-lag1/score.py) · [`check.py`](../../experiments/s19a-same-vs-cross-caller-duration-lag1/check.py) (`CHECK_PASS max_diff=5.551e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135, T-4143–T-4147, T-4158–T-4162.

## Plain-language summary

Following up `T-4158`, does same-caller lag-1 Spearman persistence of coda duration (`Duration`) exceed cross-caller lag-1 persistence (`rho_same - rho_cross`) in one-view-per-date `S19A`? Across `17` qualifying dates (`2192` pairs), `P1` is **`0.3459`** (`16/17` positive dates, `p = 0.0006`, 95% CI `[0.2177, 0.4771]`). Guards: `G1` `0.0706` (`U=3`, `p=0.7460`), `G2` `0.3416` (`U=16`, `p=0.0004`), `G3` `0.3531` (`U=11`, `p=0.0055`), `G4` `0.3239` (`U=17`, `p=0.0007`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Pairs | `mean(rho_same - rho_cross)` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Non-overlapping consecutive pairs (`0 < gap <= 5.0 s`, same `REC` & `Bout`, `>= 6` same-caller & `>= 6` cross-caller pairs per date).) | 17 | 2192 | `0.3459` | `0.0006` | `16/17` | `[0.2177, 0.4771]` |
| **`G1`** (Tighter inter-coda window `0 < gap <= 2.0 s`.) | 3 | 344 | `0.0706` | `0.7460` | `2/3` | `[-0.1752, 0.2682]` |
| **`G2`** (Exclude recording `sw061b00` (`T-2524`).) | 16 | 1592 | `0.3416` | `0.0004` | `15/16` | `[0.2014, 0.4793]` |
| **`G3`** (Restricted to focal tag wearer as second caller (`Focal_cur == 1`).) | 11 | 695 | `0.3531` | `0.0055` | `10/11` | `[0.1729, 0.5220]` |
| **`G4`** (Restricted to `nClicks >= 4` on both calls.) | 17 | 2133 | `0.3239` | `0.0007` | `16/17` | `[0.1647, 0.4655]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Misassigned local whale role numbers (`T-2524`), or bout-level coda-type uniformity shared equally by all callers in a bout.
- **Next decisive test:** Decompose cross-caller duration correlation beyond bout-level tempo on independent paired-tag encounters.

## Reproduction

```bash
python3 -I experiments/s19a-same-vs-cross-caller-duration-lag1/score.py --self-test
python3 -I experiments/s19a-same-vs-cross-caller-duration-lag1/score.py --data-dir "$D" --json-out "$D/t4168.json"
python3 -I experiments/s19a-same-vs-cross-caller-duration-lag1/check.py --data-dir "$D" --score-json "$D/t4168.json"
```
