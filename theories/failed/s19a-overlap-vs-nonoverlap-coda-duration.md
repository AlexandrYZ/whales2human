# T-4143 · Overlapping vs. non-overlapping exchange coda duration in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4143](https://github.com/DenisSergeevitch/whales2human/pull/4143)
- **Frozen plan:** [`experiments/s19a-overlap-vs-nonoverlap-coda-duration/plan.md`](../../experiments/s19a-overlap-vs-nonoverlap-coda-duration/plan.md) (committed in `37ee37644` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-overlap-vs-nonoverlap-coda-duration/score.py) · [`check.py`](../../experiments/s19a-overlap-vs-nonoverlap-coda-duration/check.py) (`CHECK_PASS max_diff=0.000e+00`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135.

## Plain-language summary

In one-view-per-date `S19A`, do codas labeled in overlapping pairs (`overlap_pair` / `reverse_overlap_pair`) differ systematically in duration from non-overlapping pair codas (`non_overlap_pair` / `reverse_non_overlap_pair`), measured by within-date `ln(median_dur_overlap / median_dur_nonoverlap)`? Across `16` qualifying dates (`1357` codas), `P1` is **`0.0646`** (`11/16` positive dates, `p = 0.5526`, 95% CI `[-0.1383, 0.2746]`). Guards: `G1` `0.0364` (`U=16`, `p=0.7685`), `G2` `0.0609` (`U=16`, `p=0.5730`), `G3` `0.1202` (`U=13`, `p=0.1131`), `G4` `-0.0598` (`U=15`, `p=0.4982`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Codas | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All paired codas (`nClicks >= 3`, `Duration > 0`; `>= 3` per group per date).) | 16 | 1357 | `0.0646` | `0.5526` | `11/16` | `[-0.1383, 0.2746]` |
| **`G1`** (Restricted to `nClicks >= 4` (`>= 3` per group per date).) | 16 | 1332 | `0.0364` | `0.7685` | `11/16` | `[-0.1448, 0.2470]` |
| **`G2`** (Exclude recording `sw061b00` (`T-2524`).) | 16 | 1041 | `0.0609` | `0.5730` | `11/16` | `[-0.1376, 0.2823]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 13 | 646 | `0.1202` | `0.1131` | `8/13` | `[0.0010, 0.3120]` |
| **`G4`** (Fixed click count `nClicks == 5`.) | 15 | 1051 | `-0.0598` | `0.4982` | `11/15` | `[-0.2068, 0.0513]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Mechanical duration bias (longer codas are more likely to overlap a neighbor's call by chance) and overlapping-click annotation artifacts (`T-2524`, ~1 in 5 overlapping pairs sharing a click).
- **Next decisive test:** Compare overlapping vs. non-overlapping coda durations against a time-shift null that accounts for duration-dependent overlap probability.

## Reproduction

```bash
python3 -I experiments/s19a-overlap-vs-nonoverlap-coda-duration/score.py --self-test
python3 -I experiments/s19a-overlap-vs-nonoverlap-coda-duration/score.py --data-dir "$D" --json-out "$D/t4143.json"
python3 -I experiments/s19a-overlap-vs-nonoverlap-coda-duration/check.py --data-dir "$D" --score-json "$D/t4143.json"
```
