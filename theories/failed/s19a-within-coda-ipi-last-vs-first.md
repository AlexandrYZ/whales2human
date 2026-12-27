# T-4199 · Within-coda final vs. opening IPI ratio ln(IPI_last / IPI_first) in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4199](https://github.com/DenisSergeevitch/whales2human/pull/4199)
- **Frozen plan:** [`experiments/s19a-within-coda-ipi-last-vs-first/plan.md`](../../experiments/s19a-within-coda-ipi-last-vs-first/plan.md) (committed in `c05aece1c` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-within-coda-ipi-last-vs-first/score.py) · [`check.py`](../../experiments/s19a-within-coda-ipi-last-vs-first/check.py) (`CHECK_PASS max_diff=8.674e-19`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks: T-1487, T-2524, T-3074, T-3635, T-4077, T-4078, T-4114.

## Plain-language summary

In one-view-per-date `S19A`, for codas with `>= 3` valid IPIs in `[2.0, 9.0] ms` (excluding `65535` filler), does the last valid IPI differ systematically from the first valid IPI (`ln(IPI_last / IPI_first)`) across recording dates? Across `18` qualifying dates (`3333` items), `P1` is **`-0.0003`** (`7/18` positive dates, `p = 0.8945`, 95% CI `[-0.0050, 0.0047]`). Guards: `G1` `0.0013` (`U=18`, `p=0.6552`), `G2` `-0.0001` (`U=18`, `p=0.9638`), `G3` `-0.0035` (`U=17`, `p=0.0701`), `G4` `0.0001` (`U=18`, `p=0.9757`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Items | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All codas with `>= 3` valid IPIs in `[2.0, 9.0] ms` (`>= 6` codas/date).) | 18 | 3333 | `-0.0003` | `0.8945` | `7/18` | `[-0.0050, 0.0047]` |
| **`G1`** (Restricted to `nClicks == 5`.) | 18 | 2556 | `0.0013` | `0.6552` | `9/18` | `[-0.0032, 0.0065]` |
| **`G2`** (Exclude recording `sw061b00`.) | 18 | 2595 | `-0.0001` | `0.9638` | `7/18` | `[-0.0048, 0.0050]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 17 | 1228 | `-0.0035` | `0.0701` | `5/17` | `[-0.0078, -0.0001]` |
| **`G4`** (Require `>= 4` valid IPIs in `[2.0, 9.0] ms`.) | 18 | 3200 | `0.0001` | `0.9757` | `7/18` | `[-0.0049, 0.0056]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Systematic head rotation during a coda shifting off-axis pulse-interval appearance, or reverberation buildup across consecutive clicks.
- **Next decisive test:** Test click-position IPI stability on calibrated on-axis DTAG recordings with head-orientation control.

## Reproduction

```bash
python3 -I experiments/s19a-within-coda-ipi-last-vs-first/score.py --self-test
python3 -I experiments/s19a-within-coda-ipi-last-vs-first/score.py --data-dir "$D" --json-out "$D/t4199.json"
python3 -I experiments/s19a-within-coda-ipi-last-vs-first/check.py --data-dir "$D" --score-json "$D/t4199.json"
```
