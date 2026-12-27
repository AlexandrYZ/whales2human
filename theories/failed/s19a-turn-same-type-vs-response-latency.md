# T-4131 · Same-type vs. different-type non-overlapping response latency in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4131](https://github.com/DenisSergeevitch/whales2human/pull/4131)
- **Frozen plan:** [`experiments/s19a-turn-same-type-vs-response-latency/plan.md`](../../experiments/s19a-turn-same-type-vs-response-latency/plan.md) (committed in `fdc92d3a3` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-same-type-vs-response-latency/score.py) · [`check.py`](../../experiments/s19a-turn-same-type-vs-response-latency/check.py) (`CHECK_PASS max_diff=2.776e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < t_B_start - t_A_end <= 5.0 s`, same `REC` & `Bout`, `Whale_A != Whale_B`), does `ln(median_gap_same_type / median_gap_diff_type)` (comparing `guy_coda_type_B == guy_coda_type_A` vs. different) differ systematically from zero across recording dates? Across `14` qualifying dates (`1093` turns), `P1` is **`-0.0757`** (`4/14` positive dates, `p = 0.3663`, 95% CI `[-0.2252, 0.0733]`). Guards: `G1` `-0.2137` (`U=9`, `p=0.5557`), `G2` `-0.0866` (`U=14`, `p=0.2779`), `G3` `0.0512` (`U=9`, `p=0.6868`), `G4` `-0.0513` (`U=13`, `p=0.5404`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Non-overlapping turns (`0 < gap <= 5.0 s`, non-empty `guy_coda_type`, `>= 3` same & `>= 3` diff per date).) | 14 | 1093 | `-0.0757` | `0.3663` | `4/14` | `[-0.2252, 0.0733]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 3` same & `>= 3` diff per date).) | 9 | 415 | `-0.2137` | `0.5557` | `5/9` | `[-0.8833, 0.4419]` |
| **`G2`** (Exclude recording `sw061b00` (`>= 3` same & `>= 3` diff per date).) | 14 | 778 | `-0.0866` | `0.2779` | `3/14` | `[-0.2316, 0.0609]` |
| **`G3`** (Restricted to focal tag wearer as recipient (`Focal_B == 1`) (`>= 3` same & `>= 3` diff per date).) | 9 | 347 | `0.0512` | `0.6868` | `4/9` | `[-0.1619, 0.2750]` |
| **`G4`** (Restricted to `nClicks_A >= 4` and `nClicks_B >= 4` (`>= 3` same & `>= 3` diff per date).) | 13 | 1037 | `-0.0513` | `0.5404` | `4/13` | `[-0.1992, 0.0993]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Common coda types occurring in denser, faster-paced bouts regardless of active type matching.
- **Next decisive test:** Compare same-type vs. different-type response latency within fixed bout call-rate bins on independent paired deployments.

## Reproduction

```bash
python3 -I experiments/s19a-turn-same-type-vs-response-latency/score.py --self-test
python3 -I experiments/s19a-turn-same-type-vs-response-latency/score.py --data-dir "$D" --json-out "$D/t4131.json"
python3 -I experiments/s19a-turn-same-type-vs-response-latency/check.py --data-dir "$D" --score-json "$D/t4131.json"
```
