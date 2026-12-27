# T-4197 · Within-date median IPI (body-size proxy) vs. coda duration in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4197](https://github.com/DenisSergeevitch/whales2human/pull/4197)
- **Frozen plan:** [`experiments/s19a-ipi-vs-coda-duration/plan.md`](../../experiments/s19a-ipi-vs-coda-duration/plan.md) (committed in `8f38b3be8` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-ipi-vs-coda-duration/score.py) · [`check.py`](../../experiments/s19a-ipi-vs-coda-duration/check.py) (`CHECK_PASS max_diff=2.776e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks: T-1487, T-2524, T-3074, T-3635, T-4077, T-4078, T-4114.

## Plain-language summary

In one-view-per-date `S19A`, does a coda's median valid IPI (`[2.0, 9.0] ms`, excluding `65535` filler) predict its total duration (`Duration`) within each recording date? Across `18` qualifying dates (`3474` items), `P1` is **`0.0637`** (`11/18` positive dates, `p = 0.2646`, 95% CI `[-0.0466, 0.1677]`). Guards: `G1` `0.1084` (`U=18`, `p=0.0512`), `G2` `0.0486` (`U=18`, `p=0.3832`), `G3` `0.1720` (`U=17`, `p=0.0285`), `G4` `0.1015` (`U=18`, `p=0.0828`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Items | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All codas with `>= 1` valid IPI in `[2.0, 9.0] ms` and `Duration > 0` (`>= 6` codas/date).) | 18 | 3474 | `0.0637` | `0.2646` | `11/18` | `[-0.0466, 0.1677]` |
| **`G1`** (Restricted to `nClicks == 5` (fixed click count).) | 18 | 2639 | `0.1084` | `0.0512` | `13/18` | `[0.0040, 0.2036]` |
| **`G2`** (Exclude recording `sw061b00`.) | 18 | 2673 | `0.0486` | `0.3832` | `11/18` | `[-0.0547, 0.1497]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 17 | 1234 | `0.1720` | `0.0285` | `12/17` | `[0.0331, 0.3000]` |
| **`G4`** (Require `>= 4` valid IPIs in `[2.0, 9.0] ms`.) | 18 | 3200 | `0.1015` | `0.0828` | `13/18` | `[-0.0066, 0.1991]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Individual callers of different sizes preferring different coda types on the same date.
- **Next decisive test:** Test body-size (IPI) vs. coda duration across known individuals producing the same coda type on independent deployments.

## Reproduction

```bash
python3 -I experiments/s19a-ipi-vs-coda-duration/score.py --self-test
python3 -I experiments/s19a-ipi-vs-coda-duration/score.py --data-dir "$D" --json-out "$D/t4197.json"
python3 -I experiments/s19a-ipi-vs-coda-duration/check.py --data-dir "$D" --score-json "$D/t4197.json"
```
