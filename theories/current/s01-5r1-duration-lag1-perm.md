# T-4205 · Fixed-type lag-1 duration persistence in Dominica 5R1 regular codas (S01) (Exploratory)

- **Status:** **Exploratory descriptive pattern on reused `S01` data** (Stage 2; fixed-type `5R1` excess lag-1 persistence met `p < 0.01` across `P1` and `G1`–`G4` incl. social-unit clustering; zero listener or causation claim)
- **PR:** [#4205](https://github.com/DenisSergeevitch/whales2human/pull/4205)
- **Frozen plan:** [`experiments/s01-5r1-duration-lag1-perm/plan.md`](../../experiments/s01-5r1-duration-lag1-perm/plan.md) (committed in `2bab07797` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s01-5r1-duration-lag1-perm/score.py) · [`check.py`](../../experiments/s01-5r1-duration-lag1-perm/check.py) (`CHECK_PASS counts_exact=True`)
- **Dataset & earlier looks:** Reused `S01` (`DominicaCodas.csv`, SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, `5R1` subset; Sharma et al. 2024, Project CETI / Dominica Sperm Whale Project). Earlier looks: W01, W04, T-2631, T-3074, T-4158–T-4162, T-4179–T-4183.

## Plain-language summary

Strictly within `5R1` codas in `S01`, does total duration (`Duration`) show positive lag-1 Spearman persistence above 200 within-date permutations? Across `51` qualifying dates (`1361` lag-1 pairs), `P1` is **`0.2818`** (`46/51` positive dates, `p = 0.0001`, 95% CI `[0.2176, 0.3459]`). Guards: `G1` `0.2989` (`U=46`, `p=0.0001`), `G2` (`Unit`) `0.2947` (`U=10`, `p=0.0017`), `G3` `0.2529` (`U=49`, `p=0.0001`), `G4` `0.2818` (`U=51`, `p=0.0001`). Outcome: **`Exploratory`**.

## Observed results vs. pre-registered guards

| Spec | Units | Lag-1 pairs | `mean_excess_rho` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All `5R1` codas (`nClicks == 5`, 4 positive ICIs), ordered by `codaNUM2018` within `Date` (`>= 8` codas/date).) | 51 | 1361 | `0.2818` | `0.0001` | `46/51` | `[0.2176, 0.3459]` |
| **`G1`** (High-sample dates (`>= 10` codas/date).) | 46 | 1323 | `0.2989` | `0.0001` | `42/46` | `[0.2346, 0.3634]` |
| **`G2`** (Clustered by social `Unit` (mean of per-date excess lag-1 Spearman per `Unit`, excluding empty/`UNK`).) | 10 | 1361 | `0.2947` | `0.0017` | `10/10` | `[0.2327, 0.3621]` |
| **`G3`** (Trimmed duration `0.3 <= Duration <= 1.5` s (`>= 8` codas/date).) | 49 | 1295 | `0.2529` | `0.0001` | `40/49` | `[0.1812, 0.3235]` |
| **`G4`** (Known social units only (`Unit` non-empty and `!= 'UNK'`, by `Date`).) | 51 | 1361 | `0.2818` | `0.0001` | `46/51` | `[0.2187, 0.3489]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Single-caller tempo persistence across consecutive `5R1` calls.
- **Next decisive test:** Separate same-caller vs. cross-caller `5R1` duration persistence on independent multi-tag encounters.

## Reproduction

```bash
python3 -I experiments/s01-5r1-duration-lag1-perm/score.py --self-test
python3 -I experiments/s01-5r1-duration-lag1-perm/score.py --data-dir "$D" --json-out "$D/t4205.json"
python3 -I experiments/s01-5r1-duration-lag1-perm/check.py --data-dir "$D" --score-json "$D/t4205.json"
```
