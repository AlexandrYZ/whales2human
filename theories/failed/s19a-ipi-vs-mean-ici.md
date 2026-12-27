# T-4198 · Within-date median IPI (body-size proxy) vs. coda tempo (mean ICI) in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4198](https://github.com/DenisSergeevitch/whales2human/pull/4198)
- **Frozen plan:** [`experiments/s19a-ipi-vs-mean-ici/plan.md`](../../experiments/s19a-ipi-vs-mean-ici/plan.md) (committed in `caf1a1f63` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-ipi-vs-mean-ici/score.py) · [`check.py`](../../experiments/s19a-ipi-vs-mean-ici/check.py) (`CHECK_PASS max_diff=1.388e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks: T-1487, T-2524, T-3074, T-3635, T-4077, T-4078, T-4114.

## Plain-language summary

In one-view-per-date `S19A`, does a coda's median valid IPI (`[2.0, 9.0] ms`) predict its mean click interval (`Duration / (nClicks - 1)`) within each recording date? Across `18` qualifying dates (`3474` items), `P1` is **`0.0548`** (`12/18` positive dates, `p = 0.2266`, 95% CI `[-0.0309, 0.1356]`). Guards: `G1` `0.1084` (`U=18`, `p=0.0502`), `G2` `0.0389` (`U=18`, `p=0.3662`), `G3` `0.1139` (`U=17`, `p=0.1717`), `G4` `0.0518` (`U=18`, `p=0.2596`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Items | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All codas with `>= 1` valid IPI in `[2.0, 9.0] ms` and `nClicks >= 3` (`>= 6` codas/date).) | 18 | 3474 | `0.0548` | `0.2266` | `12/18` | `[-0.0309, 0.1356]` |
| **`G1`** (Restricted to `nClicks == 5`.) | 18 | 2639 | `0.1084` | `0.0502` | `13/18` | `[0.0068, 0.2045]` |
| **`G2`** (Exclude recording `sw061b00`.) | 18 | 2673 | `0.0389` | `0.3662` | `11/18` | `[-0.0437, 0.1149]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 17 | 1234 | `0.1139` | `0.1717` | `11/17` | `[-0.0370, 0.2618]` |
| **`G4`** (Require `>= 4` valid IPIs in `[2.0, 9.0] ms`.) | 18 | 3200 | `0.0518` | `0.2596` | `11/18` | `[-0.0366, 0.1346]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Individual caller identity / coda-type preference confounding body size and tempo.
- **Next decisive test:** Test whether larger whales click slower in codas within fixed coda types across independent social units.

## Reproduction

```bash
python3 -I experiments/s19a-ipi-vs-mean-ici/score.py --self-test
python3 -I experiments/s19a-ipi-vs-mean-ici/score.py --data-dir "$D" --json-out "$D/t4198.json"
python3 -I experiments/s19a-ipi-vs-mean-ici/check.py --data-dir "$D" --score-json "$D/t4198.json"
```
