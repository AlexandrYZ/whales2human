# T-4180 · Second vs. first opening gap ratio ln(ICI2 / ICI1) in Dominica 1+1+3 codas (S01) (Exploratory)

- **Status:** **Exploratory descriptive pattern on reused `S01` data** (Stage 2; fixed-coda-type rhythm pattern met `p < 0.01` across `P1` and `G1`–`G4` incl. social-unit clustering; zero listener or next-move claim)
- **PR:** [#4180](https://github.com/DenisSergeevitch/whales2human/pull/4180)
- **Frozen plan:** [`experiments/s01-113-gap1-vs-gap2-symmetry/plan.md`](../../experiments/s01-113-gap1-vs-gap2-symmetry/plan.md) (committed in `0c349aa9a` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s01-113-gap1-vs-gap2-symmetry/score.py) · [`check.py`](../../experiments/s01-113-gap1-vs-gap2-symmetry/check.py) (`CHECK_PASS max_diff=0.000e+00`)
- **Dataset & earlier looks:** Reused `S01` (`DominicaCodas.csv`, SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, 8,719 codas; Sharma et al. 2024, Project CETI / Dominica Sperm Whale Project). Earlier looks: W01, W04, T-2631, T-3074, T-4080–T-4084, T-4126–T-4130, T-4158–T-4162.

## Plain-language summary

Within `1+1+3` codas (`nClicks == 5`) in reused `S01`, does `ln(ICI2 / ICI1)` differ systematically from zero across recording dates? Across `60` qualifying dates (`3553` `1+1+3` codas), `P1` is **`-0.0216`** (`16/60` positive dates, `p = 0.0003`, 95% CI `[-0.0319, -0.0115]`). Guards: `G1` `-0.0203` (`U=41`, `p=0.0007`), `G2` `-0.0225` (`U=11`, `p=0.0068`), `G3` `-0.0216` (`U=60`, `p=0.0004`), `G4` `-0.0216` (`U=60`, `p=0.0003`). Outcome: **`Exploratory`**.

## Observed results vs. pre-registered guards

| Spec | Units | Codas | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All `1+1+3` codas with 4 positive ICIs (`>= 6` codas/date).) | 60 | 3553 | `-0.0216` | `0.0003` | `16/60` | `[-0.0319, -0.0115]` |
| **`G1`** (High-sample dates only (`>= 15` codas/date).) | 41 | 3368 | `-0.0203` | `0.0007` | `9/41` | `[-0.0309, -0.0097]` |
| **`G2`** (Clustered by social `Unit` (excluding empty/`UNK`).) | 11 | 3589 | `-0.0225` | `0.0068` | `1/11` | `[-0.0331, -0.0106]` |
| **`G3`** (Trimmed duration `0.5 <= Duration <= 2.0` s (`>= 6` codas/date).) | 60 | 3553 | `-0.0216` | `0.0004` | `16/60` | `[-0.0319, -0.0110]` |
| **`G4`** (Known social units only (`Unit` non-empty and `!= 'UNK'`, by date).) | 60 | 3553 | `-0.0216` | `0.0003` | `16/60` | `[-0.0318, -0.0111]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Social-unit dialect differences (`Unit` clustering in `G2`) or automated coda-type classification boundaries.
- **Next decisive test:** Compare `ln(ICI2 / ICI1)` across independent eastern Caribbean deployments outside `S01`.

## Reproduction

```bash
python3 -I experiments/s01-113-gap1-vs-gap2-symmetry/score.py --self-test
python3 -I experiments/s01-113-gap1-vs-gap2-symmetry/score.py --data-dir "$D" --json-out "$D/t4180.json"
python3 -I experiments/s01-113-gap1-vs-gap2-symmetry/check.py --data-dir "$D" --score-json "$D/t4180.json"
```
