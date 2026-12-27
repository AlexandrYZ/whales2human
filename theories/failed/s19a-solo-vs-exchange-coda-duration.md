# T-4146 · Exchange vs. solo coda duration in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4146](https://github.com/DenisSergeevitch/whales2human/pull/4146)
- **Frozen plan:** [`experiments/s19a-solo-vs-exchange-coda-duration/plan.md`](../../experiments/s19a-solo-vs-exchange-coda-duration/plan.md) (committed in `9e2771078` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-solo-vs-exchange-coda-duration/score.py) · [`check.py`](../../experiments/s19a-solo-vs-exchange-coda-duration/check.py) (`CHECK_PASS max_diff=1.388e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135.

## Plain-language summary

In one-view-per-date `S19A`, do codas inside labeled exchanges (`pair_category != ''`) differ systematically in duration from unlabeled solo codas (`pair_category == ''`), measured by within-date `ln(median_dur_exchange / median_dur_solo)`? Across `17` qualifying dates (`3433` codas), `P1` is **`-0.1034`** (`7/17` positive dates, `p = 0.1702`, 95% CI `[-0.2459, 0.0257]`). Guards: `G1` `-0.0997` (`U=17`, `p=0.1918`), `G2` `-0.1023` (`U=17`, `p=0.1777`), `G3` `-0.0255` (`U=16`, `p=0.8353`), `G4` `-0.0683` (`U=17`, `p=0.4878`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Codas | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All codas (`nClicks >= 3`, `Duration > 0`; `>= 3` exchange & `>= 3` solo per date).) | 17 | 3433 | `-0.1034` | `0.1702` | `7/17` | `[-0.2459, 0.0257]` |
| **`G1`** (Restricted to `nClicks >= 4`.) | 17 | 3385 | `-0.0997` | `0.1918` | `7/17` | `[-0.2399, 0.0291]` |
| **`G2`** (Exclude recording `sw061b00`.) | 17 | 2595 | `-0.1023` | `0.1777` | `7/17` | `[-0.2440, 0.0273]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 16 | 1236 | `-0.0255` | `0.8353` | `8/16` | `[-0.2637, 0.1971]` |
| **`G4`** (Fixed click count `nClicks == 5`.) | 17 | 2586 | `-0.0683` | `0.4878` | `7/17` | `[-0.2531, 0.1145]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Different behavioral contexts (socializing at surface vs. diving/isolated calling) or click-count composition between solo and exchange bouts.
- **Next decisive test:** Compare exchange vs. solo coda duration within fixed coda types and matched dive depths on independent deployments.

## Reproduction

```bash
python3 -I experiments/s19a-solo-vs-exchange-coda-duration/score.py --self-test
python3 -I experiments/s19a-solo-vs-exchange-coda-duration/score.py --data-dir "$D" --json-out "$D/t4146.json"
python3 -I experiments/s19a-solo-vs-exchange-coda-duration/check.py --data-dir "$D" --score-json "$D/t4146.json"
```
