# T-4144 · Overlapping vs. non-overlapping exchange coda click count in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4144](https://github.com/DenisSergeevitch/whales2human/pull/4144)
- **Frozen plan:** [`experiments/s19a-overlap-vs-nonoverlap-nclicks/plan.md`](../../experiments/s19a-overlap-vs-nonoverlap-nclicks/plan.md) (committed in `087fe4e2d` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-overlap-vs-nonoverlap-nclicks/score.py) · [`check.py`](../../experiments/s19a-overlap-vs-nonoverlap-nclicks/check.py) (`CHECK_PASS max_diff=0.000e+00`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114, T-4131–T-4135.

## Plain-language summary

In one-view-per-date `S19A`, do codas in overlapping pairs differ systematically in click count (`mean_nClicks_overlap - mean_nClicks_nonoverlap`) from codas in non-overlapping pairs? Across `16` qualifying dates (`1357` codas), `P1` is **`0.1269`** (`9/16` positive dates, `p = 0.6207`, 95% CI `[-0.3563, 0.5632]`). Guards: `G1` `0.0787` (`U=16`, `p=0.7388`), `G2` `-0.0046` (`U=16`, `p=0.9862`), `G3` `0.2463` (`U=13`, `p=0.3778`), `G4` `0.2463` (`U=13`, `p=0.3661`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Codas | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All paired codas (`nClicks >= 3`; `>= 3` per group per date).) | 16 | 1357 | `0.1269` | `0.6207` | `9/16` | `[-0.3563, 0.5632]` |
| **`G1`** (Restricted to `nClicks >= 4`.) | 16 | 1332 | `0.0787` | `0.7388` | `8/16` | `[-0.3825, 0.5129]` |
| **`G2`** (Exclude recording `sw061b00`.) | 16 | 1041 | `-0.0046` | `0.9862` | `9/16` | `[-0.5636, 0.5180]` |
| **`G3`** (Restricted to focal tag wearer (`Focal == 1`).) | 13 | 646 | `0.2463` | `0.3778` | `8/13` | `[-0.2882, 0.7025]` |
| **`G4`** (Initiator-only categories (`overlap_pair` vs. `non_overlap_pair`, excluding `reverse_*`).) | 13 | 646 | `0.2463` | `0.3661` | `8/13` | `[-0.2634, 0.7241]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Longer codas (more clicks) mechanically overlapping neighbors more often, or shared-click annotation artifacts (`T-2524`).
- **Next decisive test:** Test click-count differences between overlapping and non-overlapping codas after controlling for coda duration.

## Reproduction

```bash
python3 -I experiments/s19a-overlap-vs-nonoverlap-nclicks/score.py --self-test
python3 -I experiments/s19a-overlap-vs-nonoverlap-nclicks/score.py --data-dir "$D" --json-out "$D/t4144.json"
python3 -I experiments/s19a-overlap-vs-nonoverlap-nclicks/check.py --data-dir "$D" --score-json "$D/t4144.json"
```
