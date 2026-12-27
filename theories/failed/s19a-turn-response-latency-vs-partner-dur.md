# T-4112 · Partner coda duration vs. recipient non-overlapping response latency in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4112](https://github.com/DenisSergeevitch/whales2human/pull/4112)
- **Frozen plan:** [`experiments/s19a-turn-response-latency-vs-partner-dur/plan.md`](../../experiments/s19a-turn-response-latency-vs-partner-dur/plan.md) (committed in `85e03c467` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-response-latency-vs-partner-dur/score.py) · [`check.py`](../../experiments/s19a-turn-response-latency-vs-partner-dur/check.py) (`CHECK_PASS max_diff=1.388e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, 3,933 rows across 18 dates / 23 tags; Dominica Sperm Whale Project via Assayag et al.; one tag view per date to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks on `S19A`: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < t_B_start - t_A_end <= 5.0 s`, same `REC` & `Bout`, `Whale_A != Whale_B`), does partner `A`'s coda duration (`dur_A`) predict recipient `B`'s response latency (`t_B_start - t_A_end`)? Across `17` qualifying dates (`1149` turns), `P1` is **`-0.1977`** (`4/17` positive dates, `p = 0.0052`, 95% CI `[-0.3168, -0.0847]`). Guards: `G1` `0.1250` (`U=15`, `p=0.1873`), `G2` `-0.1989` (`U=17`, `p=0.0045`), `G3` `-0.2160` (`U=13`, `p=0.0141`), `G4` `-0.2025` (`U=17`, `p=0.0017`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All non-overlapping turns (`0 < gap <= 5.0 s`) (`>= 6` turns/date).) | 17 | 1149 | `-0.1977` | `0.0052` | `4/17` | `[-0.3168, -0.0847]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 6` turns/date).) | 15 | 462 | `0.1250` | `0.1873` | `11/15` | `[-0.0617, 0.2863]` |
| **`G2`** (Exclude recording `sw061b00` (`>= 6` turns/date).) | 17 | 834 | `-0.1989` | `0.0045` | `4/17` | `[-0.3115, -0.0850]` |
| **`G3`** (Restricted to focal tag wearer as recipient (`Focal_B == 1`) (`>= 6` turns/date).) | 13 | 382 | `-0.2160` | `0.0141` | `3/13` | `[-0.3553, -0.0714]` |
| **`G4`** (Restricted to `nClicks_A >= 5` (`>= 6` turns/date).) | 17 | 1018 | `-0.2025` | `0.0017` | `4/17` | `[-0.3065, -0.0992]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Fixed-rhythm call-start periodicity (if `B` calls on its own clock, longer `dur_A` mechanically shortens `t_B_start - t_A_end`), or shared bout tempo.
- **Next decisive test:** Compare response latency against a start-to-start periodic clock model for `B` on new paired-tag recordings.

## Reproduction

```bash
python3 -I experiments/s19a-turn-response-latency-vs-partner-dur/score.py --self-test
python3 -I experiments/s19a-turn-response-latency-vs-partner-dur/score.py --data-dir "$D" --json-out "$D/t4112.json"
python3 -I experiments/s19a-turn-response-latency-vs-partner-dur/check.py --data-dir "$D" --score-json "$D/t4112.json"
```
