# T-4134 · Partner closing interval (ICI_last) vs. recipient response latency in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4134](https://github.com/DenisSergeevitch/whales2human/pull/4134)
- **Frozen plan:** [`experiments/s19a-turn-partner-last-ici-vs-response-latency/plan.md`](../../experiments/s19a-turn-partner-last-ici-vs-response-latency/plan.md) (committed in `b9f14c658` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-partner-last-ici-vs-response-latency/score.py) · [`check.py`](../../experiments/s19a-turn-partner-last-ici-vs-response-latency/check.py) (`CHECK_PASS max_diff=2.776e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, one tag view per date across 18 dates to avoid `T-3074` dual-tag duplicates). Earlier looks: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078, T-4110–T-4114.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < gap <= 5.0 s`), does partner `A`'s final inter-click interval (`ICI_last_A`) predict recipient `B`'s response latency (`t_B_start - t_A_end`)? Across `17` qualifying dates (`1149` turns), `P1` is **`-0.2067`** (`3/17` positive dates, `p = 0.0045`, 95% CI `[-0.3263, -0.0906]`). Guards: `G1` `-0.0416` (`U=15`, `p=0.6901`), `G2` `-0.1962` (`U=17`, `p=0.0050`), `G3` `-0.2517` (`U=13`, `p=0.0015`), `G4` `-0.2239` (`U=17`, `p=0.0065`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (Non-overlapping turns (`0 < gap <= 5.0 s`, `ICI_last_A > 0`, `>= 6` turns/date).) | 17 | 1149 | `-0.2067` | `0.0045` | `3/17` | `[-0.3263, -0.0906]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 6` turns/date).) | 15 | 462 | `-0.0416` | `0.6901` | `8/15` | `[-0.2444, 0.1407]` |
| **`G2`** (Exclude recording `sw061b00` (`>= 6` turns/date).) | 17 | 834 | `-0.1962` | `0.0050` | `4/17` | `[-0.3186, -0.0817]` |
| **`G3`** (Restricted to `Focal_B == 1` (`>= 6` turns/date).) | 13 | 382 | `-0.2517` | `0.0015` | `2/13` | `[-0.3531, -0.1463]` |
| **`G4`** (Restricted to `nClicks_A >= 5` (`>= 6` turns/date).) | 17 | 1018 | `-0.2239` | `0.0065` | `4/17` | `[-0.3472, -0.0934]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Shared bout tempo (both `A`'s intervals and turn gaps slowing together during relaxed exchanges).
- **Next decisive test:** Test closing-interval vs. handover-latency coupling after subtracting bout-level mean tempo on new encounters.

## Reproduction

```bash
python3 -I experiments/s19a-turn-partner-last-ici-vs-response-latency/score.py --self-test
python3 -I experiments/s19a-turn-partner-last-ici-vs-response-latency/score.py --data-dir "$D" --json-out "$D/t4134.json"
python3 -I experiments/s19a-turn-partner-last-ici-vs-response-latency/check.py --data-dir "$D" --score-json "$D/t4134.json"
```
