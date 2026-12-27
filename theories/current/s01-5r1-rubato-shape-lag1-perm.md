# T-4206 · Fixed-type lag-1 rubato-shape persistence ln(ICI4 / ICI1) in Dominica 5R1 codas (S01) (Exploratory)

- **Status:** **Exploratory descriptive pattern on reused `S01` data** (Stage 2; fixed-type `5R1` excess lag-1 persistence met `p < 0.01` across `P1` and `G1`–`G4` incl. social-unit clustering; zero listener or causation claim)
- **PR:** [#4206](https://github.com/DenisSergeevitch/whales2human/pull/4206)
- **Frozen plan:** [`experiments/s01-5r1-rubato-shape-lag1-perm/plan.md`](../../experiments/s01-5r1-rubato-shape-lag1-perm/plan.md) (committed in `99374df98` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s01-5r1-rubato-shape-lag1-perm/score.py) · [`check.py`](../../experiments/s01-5r1-rubato-shape-lag1-perm/check.py) (`CHECK_PASS counts_exact=True`)
- **Dataset & earlier looks:** Reused `S01` (`DominicaCodas.csv`, SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, `5R1` subset; Sharma et al. 2024, Project CETI / Dominica Sperm Whale Project). Earlier looks: W01, W04, T-2631, T-3074, T-4158–T-4162, T-4179–T-4183.

## Plain-language summary

Strictly within `5R1` codas in `S01`, does final-to-opening ratio `ln(ICI4 / ICI1)` show positive lag-1 Spearman persistence above 200 within-date permutations? Across `51` qualifying dates (`1361` lag-1 pairs), `P1` is **`0.2426`** (`38/51` positive dates, `p = 0.0001`, 95% CI `[0.1662, 0.3179]`). Guards: `G1` `0.2628` (`U=46`, `p=0.0001`), `G2` (`Unit`) `0.2749` (`U=10`, `p=0.0013`), `G3` `0.2429` (`U=49`, `p=0.0001`), `G4` `0.2426` (`U=51`, `p=0.0001`). Outcome: **`Exploratory`**.

## Observed results vs. pre-registered guards

| Spec | Units | Lag-1 pairs | `mean_excess_rho` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All `5R1` codas (`nClicks == 5`, 4 positive ICIs), ordered by `codaNUM2018` within `Date` (`>= 8` codas/date).) | 51 | 1361 | `0.2426` | `0.0001` | `38/51` | `[0.1662, 0.3179]` |
| **`G1`** (High-sample dates (`>= 10` codas/date).) | 46 | 1323 | `0.2628` | `0.0001` | `36/46` | `[0.1866, 0.3378]` |
| **`G2`** (Clustered by social `Unit` (mean of per-date excess lag-1 Spearman per `Unit`, excluding empty/`UNK`).) | 10 | 1361 | `0.2749` | `0.0013` | `10/10` | `[0.2023, 0.3534]` |
| **`G3`** (Trimmed duration `0.3 <= Duration <= 1.5` s (`>= 8` codas/date).) | 49 | 1295 | `0.2429` | `0.0001` | `38/49` | `[0.1657, 0.3170]` |
| **`G4`** (Known social units only (`Unit` non-empty and `!= 'UNK'`, by `Date`).) | 51 | 1361 | `0.2426` | `0.0001` | `38/51` | `[0.1663, 0.3187]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Individual caller rubato style or bout-level behavioral state.
- **Next decisive test:** Test whether `5R1` rubato shape persists across distinct callers on independent deployments.

## Reproduction

```bash
python3 -I experiments/s01-5r1-rubato-shape-lag1-perm/score.py --self-test
python3 -I experiments/s01-5r1-rubato-shape-lag1-perm/score.py --data-dir "$D" --json-out "$D/t4206.json"
python3 -I experiments/s01-5r1-rubato-shape-lag1-perm/check.py --data-dir "$D" --score-json "$D/t4206.json"
```
