# T-4147 · Exchange vs. solo coda tempo (mean ICI) in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4147](https://github.com/DenisSergeevitch/whales2human/pull/4147)
- **Frozen plan:** [`experiments/s19a-solo-vs-exchange-mean-ici/plan.md`](../../experiments/s19a-solo-vs-exchange-mean-ici/plan.md) (committed in `e89b27bbc` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-solo-vs-exchange-mean-ici/score.py) · [`check.py`](../../experiments/s19a-solo-vs-exchange-mean-ici/check.py) (`CHECK_PASS max_diff=1.388e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135.

## Plain-language summary

In one-view-per-date `S19A`, do codas inside labeled exchanges (`pair_category != ''`) differ systematically in mean click interval (`Duration / (nClicks - 1)`) from unlabeled solo codas (`pair_category == ''`), measured by within-date `ln(median_meanICI_exchange / median_meanICI_solo)`? Across `17` qualifying dates (`3433` codas), `P1` is **`-0.0392`** (`8/17` positive dates, `p = 0.6920`, 95% CI `[-0.2128, 0.1381]`). Guards: `G1` `-0.0567` (`U=17`, `p=0.5388`), `G2` `-0.0466` (`U=17`, `p=0.6410`), `G3` `0.0137` (`U=16`, `p=0.8969`), `G4` `-0.0683` (`U=17`, `p=0.4775`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Codas | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All codas (`nClicks >= 3`, `Duration > 0`; `>= 3` exchange & `>= 3` solo per date).) | 17 | 3433 | `-0.0392` | `0.6920` | `8/17` | `[-0.2128, 0.1381]` |
| **`G1`** (Restricted to `nClicks >= 4`.) | 17 | 3385 | `-0.0567` | `0.5388` | `8/17` | `[-0.2309, 0.1229]` |
| **`G2`** (Exclude recording `sw061b00`.) | 17 | 2595 | `-0.0466` | `0.6410` | `7/17` | `[-0.2257, 0.1424]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 16 | 1236 | `0.0137` | `0.8969` | `9/16` | `[-0.2017, 0.2139]` |
| **`G4`** (Fixed click count `nClicks == 5`.) | 17 | 2586 | `-0.0683` | `0.4775` | `7/17` | `[-0.2464, 0.1128]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Behavioral context (surface socializing vs. solo diving) or coda-type mixture differing between solo and exchange periods.
- **Next decisive test:** Compare exchange vs. solo tempo strictly within identical coda types on independent deployments.

## Reproduction

```bash
python3 -I experiments/s19a-solo-vs-exchange-mean-ici/score.py --self-test
python3 -I experiments/s19a-solo-vs-exchange-mean-ici/score.py --data-dir "$D" --json-out "$D/t4147.json"
python3 -I experiments/s19a-solo-vs-exchange-mean-ici/check.py --data-dir "$D" --score-json "$D/t4147.json"
```
