# T-4201 · Fixed-type lag-1 duration persistence in Dominica 1+1+3 codas (S01) (Exploratory)

- **Status:** **Exploratory descriptive pattern on reused `S01` data** (Stage 2; fixed-type `1+1+3` excess lag-1 persistence met `p < 0.01` across `P1` and `G1`–`G4` incl. social-unit clustering; zero listener or causation claim)
- **PR:** [#4201](https://github.com/DenisSergeevitch/whales2human/pull/4201)
- **Frozen plan:** [`experiments/s01-113-duration-lag1-perm/plan.md`](../../experiments/s01-113-duration-lag1-perm/plan.md) (committed in `b0588aff1` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s01-113-duration-lag1-perm/score.py) · [`check.py`](../../experiments/s01-113-duration-lag1-perm/check.py) (`CHECK_PASS counts_exact=True`)
- **Dataset & earlier looks:** Reused `S01` (`DominicaCodas.csv`, SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, `1+1+3` subset; Sharma et al. 2024, Project CETI / Dominica Sperm Whale Project). Earlier looks: W01, W04, T-2631, T-3074, T-4158–T-4162, T-4179–T-4183.

## Plain-language summary

Strictly within `1+1+3` codas in `S01`, does total duration (`Duration`) show positive lag-1 Spearman persistence above 200 within-date permutations? Across `57` qualifying dates (`3478` lag-1 pairs), `P1` is **`0.5544`** (`54/57` positive dates, `p = 0.0001`, 95% CI `[0.4846, 0.6204]`). Guards: `G1` `0.5891` (`U=41`, `p=0.0001`), `G2` (`Unit`) `0.5018` (`U=11`, `p=0.0027`), `G3` `0.5544` (`U=57`, `p=0.0001`), `G4` `0.5544` (`U=57`, `p=0.0001`). Outcome: **`Exploratory`**.

## Observed results vs. pre-registered guards

| Spec | Units | Lag-1 pairs | `mean_excess_rho` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All `1+1+3` codas (`nClicks == 5`, 4 positive ICIs), ordered by `codaNUM2018` within `Date` (`>= 8` codas/date).) | 57 | 3478 | `0.5544` | `0.0001` | `54/57` | `[0.4846, 0.6204]` |
| **`G1`** (High-sample dates (`>= 15` codas/date).) | 41 | 3327 | `0.5891` | `0.0001` | `40/41` | `[0.5074, 0.6641]` |
| **`G2`** (Clustered by social `Unit` (mean of per-date excess lag-1 Spearman per `Unit`, excluding empty/`UNK`).) | 11 | 3478 | `0.5018` | `0.0027` | `10/11` | `[0.3616, 0.6121]` |
| **`G3`** (Trimmed duration `0.5 <= Duration <= 2.0` s (`>= 8` codas/date).) | 57 | 3478 | `0.5544` | `0.0001` | `54/57` | `[0.4819, 0.6228]` |
| **`G4`** (Known social units only (`Unit` non-empty and `!= 'UNK'`, by `Date`).) | 57 | 3478 | `0.5544` | `0.0001` | `54/57` | `[0.4844, 0.6197]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Single-caller bout repetition or shared behavioral state over consecutive `1+1+3` codas.
- **Next decisive test:** Decompose fixed-type `1+1+3` duration persistence into same-caller vs. cross-caller transitions on independent deployments.

## Reproduction

```bash
python3 -I experiments/s01-113-duration-lag1-perm/score.py --self-test
python3 -I experiments/s01-113-duration-lag1-perm/score.py --data-dir "$D" --json-out "$D/t4201.json"
python3 -I experiments/s01-113-duration-lag1-perm/check.py --data-dir "$D" --score-json "$D/t4201.json"
```
