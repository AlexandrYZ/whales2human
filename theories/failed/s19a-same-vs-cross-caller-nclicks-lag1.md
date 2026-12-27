# T-4169 · Same-caller vs. cross-caller lag-1 click-count persistence in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4169](https://github.com/DenisSergeevitch/whales2human/pull/4169) (follows up `T-4159`)
- **Frozen plan:** [`experiments/s19a-same-vs-cross-caller-nclicks-lag1/plan.md`](../../experiments/s19a-same-vs-cross-caller-nclicks-lag1/plan.md) (committed in `6bf4743d2` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-same-vs-cross-caller-nclicks-lag1/score.py) · [`check.py`](../../experiments/s19a-same-vs-cross-caller-nclicks-lag1/check.py) (`CHECK_PASS max_diff=2.776e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135, T-4143–T-4147, T-4158–T-4162.

## Plain-language summary

Following up `T-4159`, does same-caller lag-1 Spearman persistence of click count (`nClicks`) exceed cross-caller lag-1 persistence (`rho_same - rho_cross`) in one-view-per-date `S19A`? Across `14` qualifying dates (`2056` pairs), `P1` is **`0.6759`** (`14/14` positive dates, `p = 0.0002`, 95% CI `[0.5607, 0.8080]`). Guards: `G1` `0.2086` (`U=3`, `p=0.7545`), `G2` `0.6570` (`U=13`, `p=0.0005`), `G3` `0.7212` (`U=9`, `p=0.0035`), `G4` `0.5988` (`U=14`, `p=0.0003`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Pairs | `mean(rho_same - rho_cross)` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Non-overlapping consecutive pairs (`0 < gap <= 5.0 s`, same `REC` & `Bout`, `>= 6` same-caller & `>= 6` cross-caller pairs per date).) | 14 | 2056 | `0.6759` | `0.0002` | `14/14` | `[0.5607, 0.8080]` |
| **`G1`** (Tighter inter-coda window `0 < gap <= 2.0 s`.) | 3 | 344 | `0.2086` | `0.7545` | `2/3` | `[-0.7127, 0.9218]` |
| **`G2`** (Exclude recording `sw061b00` (`T-2524`).) | 13 | 1456 | `0.6570` | `0.0005` | `13/13` | `[0.5412, 0.8009]` |
| **`G3`** (Restricted to focal tag wearer as second caller (`Focal_cur == 1`).) | 9 | 646 | `0.7212` | `0.0035` | `9/9` | `[0.5214, 0.9049]` |
| **`G4`** (Restricted to `nClicks >= 4` on both calls.) | 14 | 1999 | `0.5988` | `0.0003` | `14/14` | `[0.4971, 0.6987]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Misassigned local whale role numbers (`T-2524`), or bout-level coda-type uniformity shared equally by all callers in a bout.
- **Next decisive test:** Test whether cross-caller click-count persistence exceeds bout-level coda-type frequencies on new deployments.

## Reproduction

```bash
python3 -I experiments/s19a-same-vs-cross-caller-nclicks-lag1/score.py --self-test
python3 -I experiments/s19a-same-vs-cross-caller-nclicks-lag1/score.py --data-dir "$D" --json-out "$D/t4169.json"
python3 -I experiments/s19a-same-vs-cross-caller-nclicks-lag1/check.py --data-dir "$D" --score-json "$D/t4169.json"
```
