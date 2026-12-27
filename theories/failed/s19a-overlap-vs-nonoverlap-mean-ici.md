# T-4145 · Overlapping vs. non-overlapping exchange coda tempo (mean ICI) in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4145](https://github.com/DenisSergeevitch/whales2human/pull/4145)
- **Frozen plan:** [`experiments/s19a-overlap-vs-nonoverlap-mean-ici/plan.md`](../../experiments/s19a-overlap-vs-nonoverlap-mean-ici/plan.md) (committed in `9bfc3334f` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-overlap-vs-nonoverlap-mean-ici/score.py) · [`check.py`](../../experiments/s19a-overlap-vs-nonoverlap-mean-ici/check.py) (`CHECK_PASS max_diff=1.388e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135.

## Plain-language summary

In one-view-per-date `S19A`, do codas in overlapping pairs differ systematically in mean inter-click interval (`Duration / (nClicks - 1)`) from codas in non-overlapping pairs (`ln(median_meanICI_overlap / median_meanICI_nonoverlap)`)? Across `16` qualifying dates (`1357` codas), `P1` is **`0.0504`** (`10/16` positive dates, `p = 0.7064`, 95% CI `[-0.1592, 0.2983]`). Guards: `G1` `0.0256` (`U=16`, `p=0.7780`), `G2` `0.0494` (`U=16`, `p=0.7268`), `G3` `0.1155` (`U=13`, `p=0.6035`), `G4` `-0.0598` (`U=15`, `p=0.4933`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Codas | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All paired codas (`nClicks >= 3`, `Duration > 0`; `>= 3` per group per date).) | 16 | 1357 | `0.0504` | `0.7064` | `10/16` | `[-0.1592, 0.2983]` |
| **`G1`** (Restricted to `nClicks >= 4`.) | 16 | 1332 | `0.0256` | `0.7780` | `10/16` | `[-0.1708, 0.2787]` |
| **`G2`** (Exclude recording `sw061b00`.) | 16 | 1041 | `0.0494` | `0.7268` | `10/16` | `[-0.1606, 0.3023]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 13 | 646 | `0.1155` | `0.6035` | `6/13` | `[-0.0602, 0.3967]` |
| **`G4`** (Fixed click count `nClicks == 5`.) | 15 | 1051 | `-0.0598` | `0.4933` | `11/15` | `[-0.2062, 0.0503]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Slower codas having longer duration (hence higher chance of overlap) or shared-click annotation artifacts (`T-2524`).
- **Next decisive test:** Compare tempo of overlapping vs. non-overlapping codas on independent dual-tag recordings with verified click attribution.

## Reproduction

```bash
python3 -I experiments/s19a-overlap-vs-nonoverlap-mean-ici/score.py --self-test
python3 -I experiments/s19a-overlap-vs-nonoverlap-mean-ici/score.py --data-dir "$D" --json-out "$D/t4145.json"
python3 -I experiments/s19a-overlap-vs-nonoverlap-mean-ici/check.py --data-dir "$D" --score-json "$D/t4145.json"
```
