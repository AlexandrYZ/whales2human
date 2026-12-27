# T-4200 · Overlapping vs. non-overlapping exchange coda median IPI in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4200](https://github.com/DenisSergeevitch/whales2human/pull/4200)
- **Frozen plan:** [`experiments/s19a-overlap-vs-nonoverlap-ipi/plan.md`](../../experiments/s19a-overlap-vs-nonoverlap-ipi/plan.md) (committed in `22343aebd` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-overlap-vs-nonoverlap-ipi/score.py) · [`check.py`](../../experiments/s19a-overlap-vs-nonoverlap-ipi/check.py) (`CHECK_PASS max_diff=3.469e-18`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks: T-1487, T-2524, T-3074, T-3635, T-4077, T-4078, T-4114.

## Plain-language summary

In one-view-per-date `S19A`, do codas in overlapping pairs (`overlap_pair` / `reverse_overlap_pair`) differ systematically in median valid IPI (`[2.0, 9.0] ms`) from non-overlapping pair codas (`ln(median_IPI_overlap / median_IPI_nonoverlap)`)? Across `16` qualifying dates (`1327` items), `P1` is **`0.0237`** (`13/16` positive dates, `p = 0.0020`, 95% CI `[0.0086, 0.0427]`). Guards: `G1` `0.0242` (`U=16`, `p=0.0016`), `G2` `0.0241` (`U=16`, `p=0.0010`), `G3` `-0.0038` (`U=13`, `p=0.7906`), `G4` `0.0241` (`U=16`, `p=0.0041`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Items | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Paired codas with `>= 1` valid IPI in `[2.0, 9.0] ms` (`>= 3` overlap & `>= 3` non-overlap per date).) | 16 | 1327 | `0.0237` | `0.0020` | `13/16` | `[0.0086, 0.0427]` |
| **`G1`** (Restricted to `nClicks >= 4`.) | 16 | 1305 | `0.0242` | `0.0016` | `13/16` | `[0.0086, 0.0421]` |
| **`G2`** (Exclude recording `sw061b00`.) | 16 | 1018 | `0.0241` | `0.0010` | `13/16` | `[0.0092, 0.0422]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 13 | 640 | `-0.0038` | `0.7906` | `9/13` | `[-0.0154, 0.0034]` |
| **`G4`** (Require `>= 4` valid IPIs in `[2.0, 9.0] ms`.) | 16 | 1214 | `0.0241` | `0.0041` | `13/16` | `[0.0084, 0.0430]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Overlapping clicks corrupting automated IPI extraction (`T-2524`) or larger/smaller individuals overlapping at different rates.
- **Next decisive test:** Compare IPI extraction accuracy on overlapping vs. isolated codas using raw DTAG waveforms.

## Reproduction

```bash
python3 -I experiments/s19a-overlap-vs-nonoverlap-ipi/score.py --self-test
python3 -I experiments/s19a-overlap-vs-nonoverlap-ipi/score.py --data-dir "$D" --json-out "$D/t4200.json"
python3 -I experiments/s19a-overlap-vs-nonoverlap-ipi/check.py --data-dir "$D" --score-json "$D/t4200.json"
```
