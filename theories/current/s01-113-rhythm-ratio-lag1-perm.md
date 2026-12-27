# T-4204 · Fixed-type lag-1 rhythm-proportion persistence in Dominica 1+1+3 codas (S01) (Exploratory)

- **Status:** **Exploratory descriptive pattern on reused `S01` data** (Stage 2; fixed-type `1+1+3` excess lag-1 persistence met `p < 0.01` across `P1` and `G1`–`G4` incl. social-unit clustering; zero listener or causation claim)
- **PR:** [#4204](https://github.com/DenisSergeevitch/whales2human/pull/4204)
- **Frozen plan:** [`experiments/s01-113-rhythm-ratio-lag1-perm/plan.md`](../../experiments/s01-113-rhythm-ratio-lag1-perm/plan.md) (committed in `68822ed8e` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s01-113-rhythm-ratio-lag1-perm/score.py) · [`check.py`](../../experiments/s01-113-rhythm-ratio-lag1-perm/check.py) (`CHECK_PASS counts_exact=True`)
- **Dataset & earlier looks:** Reused `S01` (`DominicaCodas.csv`, SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, `1+1+3` subset; Sharma et al. 2024, Project CETI / Dominica Sperm Whale Project). Earlier looks: W01, W04, T-2631, T-3074, T-4158–T-4162, T-4179–T-4183.

## Plain-language summary

Strictly within `1+1+3` codas in `S01`, does opening-to-closing rhythm ratio `ln((ICI1 + ICI2) / (ICI3 + ICI4))` show positive lag-1 Spearman persistence above 200 within-date permutations? Across `57` qualifying dates (`3478` lag-1 pairs), `P1` is **`0.4340`** (`53/57` positive dates, `p = 0.0001`, 95% CI `[0.3590, 0.5035]`). Guards: `G1` `0.4667` (`U=41`, `p=0.0001`), `G2` (`Unit`) `0.4120` (`U=11`, `p=0.0004`), `G3` `0.4340` (`U=57`, `p=0.0001`), `G4` `0.4340` (`U=57`, `p=0.0001`). Outcome: **`Exploratory`**.

## Observed results vs. pre-registered guards

| Spec | Units | Lag-1 pairs | `mean_excess_rho` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All `1+1+3` codas (`nClicks == 5`, 4 positive ICIs), ordered by `codaNUM2018` within `Date` (`>= 8` codas/date).) | 57 | 3478 | `0.4340` | `0.0001` | `53/57` | `[0.3590, 0.5035]` |
| **`G1`** (High-sample dates (`>= 15` codas/date).) | 41 | 3327 | `0.4667` | `0.0001` | `38/41` | `[0.3858, 0.5434]` |
| **`G2`** (Clustered by social `Unit` (mean of per-date excess lag-1 Spearman per `Unit`, excluding empty/`UNK`).) | 11 | 3478 | `0.4120` | `0.0004` | `11/11` | `[0.3177, 0.4998]` |
| **`G3`** (Trimmed duration `0.5 <= Duration <= 2.0` s (`>= 8` codas/date).) | 57 | 3478 | `0.4340` | `0.0001` | `53/57` | `[0.3631, 0.5026]` |
| **`G4`** (Known social units only (`Unit` non-empty and `!= 'UNK'`, by `Date`).) | 57 | 3478 | `0.4340` | `0.0001` | `53/57` | `[0.3624, 0.5031]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Individual caller rhythmic signature across consecutive calls in a bout.
- **Next decisive test:** Test tempo-invariant rhythm-proportion persistence strictly across different callers on new dual-tag encounters.

## Reproduction

```bash
python3 -I experiments/s01-113-rhythm-ratio-lag1-perm/score.py --self-test
python3 -I experiments/s01-113-rhythm-ratio-lag1-perm/score.py --data-dir "$D" --json-out "$D/t4204.json"
python3 -I experiments/s01-113-rhythm-ratio-lag1-perm/check.py --data-dir "$D" --score-json "$D/t4204.json"
```
