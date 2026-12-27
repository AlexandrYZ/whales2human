# T-4114 · Partner inter-pulse interval (IPI size proxy) vs. recipient response latency in S19A (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 4; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; reused `S19A`)
- **PR:** [#4114](https://github.com/DenisSergeevitch/whales2human/pull/4114)
- **Frozen plan:** [`experiments/s19a-turn-partner-ipi-vs-response-latency/plan.md`](../../experiments/s19a-turn-partner-ipi-vs-response-latency/plan.md) (committed in `ed9b0f4d5` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s19a-turn-partner-ipi-vs-response-latency/score.py) · [`check.py`](../../experiments/s19a-turn-partner-ipi-vs-response-latency/check.py) (`CHECK_PASS max_diff=1.388e-17`)
- **Dataset & earlier looks:** Reused `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, 3,933 rows across 18 dates / 23 tags; Dominica Sperm Whale Project via Assayag et al.; one tag view per date to avoid `T-3074` dual-tag duplicates; `65535` IPI filler excluded). Earlier looks on `S19A`: T-1487, T-2524, T-3074, T-3388, T-3549, T-3572, T-3597, T-3635, T-4077, T-4078.

## Plain-language summary

In one-view-per-date `S19A` non-overlapping turns (`0 < t_B_start - t_A_end <= 5.0 s`, same `REC` & `Bout`, `Whale_A != Whale_B`), does partner `A`'s median valid inter-pulse interval (`IPI` in `[2.0, 9.0] ms`, excluding `65535` filler codes) predict recipient `B`'s response latency (`t_B_start - t_A_end`)? Across `17` qualifying dates (`1118` turns), `P1` is **`-0.0602`** (`8/17` positive dates, `p = 0.2736`, 95% CI `[-0.1626, 0.0389]`). Guards: `G1` `-0.1426` (`U=15`, `p=0.1550`), `G2` `-0.0663` (`U=17`, `p=0.2246`), `G3` `0.0581` (`U=13`, `p=0.5145`), `G4` `-0.0611` (`U=17`, `p=0.2652`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units (dates) | Turns | `mean_stat` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All non-overlapping turns (`0 < gap <= 5.0 s`) where `A` has `>= 1` valid `IPI` in `[2.0, 9.0] ms` (`>= 6` turns/date).) | 17 | 1118 | `-0.0602` | `0.2736` | `8/17` | `[-0.1626, 0.0389]` |
| **`G1`** (Tighter response window `0 < gap <= 2.0 s` (`>= 6` turns/date).) | 15 | 442 | `-0.1426` | `0.1550` | `8/15` | `[-0.3245, 0.0335]` |
| **`G2`** (Exclude recording `sw061b00` (`>= 6` turns/date).) | 17 | 813 | `-0.0663` | `0.2246` | `8/17` | `[-0.1695, 0.0305]` |
| **`G3`** (Restricted to focal tag wearer as recipient (`Focal_B == 1`) (`>= 6` turns/date).) | 13 | 370 | `0.0581` | `0.5145` | `9/13` | `[-0.1200, 0.2105]` |
| **`G4`** (Require `A` to have `>= 4` valid `IPI`s in `[2.0, 9.0] ms` (`>= 6` turns/date).) | 17 | 1011 | `-0.0611` | `0.2652` | `9/17` | `[-0.1642, 0.0396]` |

## Strongest competing explanation, scope note & next decisive test

- **Scope & plan-wording note (per independent check by `@abarsegov`):** Frozen `plan.md` mentions `B`'s prior coda and partner shuffling in the general background sentence; those two controls are **outside** the five-row test above (`score.py` and `check.py` retain `b_prev` in the loader but the five correlations `P1` and `G1`–`G4` leave it unused, and `G4` instead requires `>= 4` valid IPIs on `A`). Independent reproduction by `@abarsegov` confirmed all five rows and also tested within-date / fixed-role partner shuffles and `B`-history conditioning separately, likewise finding no reliable signal. Interpretation is limited to annotated short non-overlapping transitions (`0 < gap <= 5.0 s`).
- **Strongest competing explanation:** Individual caller identity / social-unit role differences in turn spacing, or off-axis IPI measurement noise.
- **Next decisive test:** Test whether caller body size predicts recipient turn latency across independent social units with known individual identities.

## Reproduction

```bash
python3 -I experiments/s19a-turn-partner-ipi-vs-response-latency/score.py --self-test
python3 -I experiments/s19a-turn-partner-ipi-vs-response-latency/score.py --data-dir "$D" --json-out "$D/t4114.json"
python3 -I experiments/s19a-turn-partner-ipi-vs-response-latency/check.py --data-dir "$D" --score-json "$D/t4114.json"
```
