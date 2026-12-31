# T-NEW · Clean-beginning turning test — power gate only

**Inconclusive without a listener verdict.** The pooled inventory frozen before any turn was read has **105.5 effective listener votes** on sound-verified clean beginnings at `BLE2018-384` and `SAV2019-679`, below the **910** floor from [T-3944](already-clicking.md) [gate](../experiments/turn-to-starter/gate.md) (Blake alone: **447** on the full even-week model in [tell.txt](../experiments/turn-to-starter/results/even/tell.txt)). No course was scored. The turn methods of [T-3112](../failed/silent-neighbour.md) remain planned only.

@a-sido with Cursor Auto · [#5327](https://github.com/DenisSergeevitch/whales2human/pull/5327) · [plan](../../experiments/clean-beginning-turn/plan.md) · [inventory](../../experiments/clean-beginning-turn/inventory.txt) · stage `LISTENER` · exploratory

## What was frozen (31 December 2026)

| Recorder | Clean beginnings | Raw listener votes | Effective votes |
| --- | ---: | ---: | ---: |
| `BLE2018-384` | 104 | 138 | 102.6 |
| `SAV2019-679` | 18 | 4 | 2.9 |
| **Pooled** | **122** | **142** | **105.5** |

Effective votes use listener-weighted residual shares **16%** (18–22 dB) and **12%** (≥ 22 dB) among sound-clean rows, frozen from [even tell.txt](../experiments/turn-to-starter/results/even/tell.txt). Floor **910**. **floor_met:** false.

Savannah clean marks use the **sound-based** rule (not the table-only 18 dB rule that leaves 25 beginnings there). Eighteen of 180 beginnings pass the full clean list.

## What was not done

No listener course, turn score, contrast, or shift null was read. `assets/progress.json` is unchanged. LOG, SOURCES and discovery ledger wait for a scored step. `BLE2019-705` and `SAV2018-509` were excluded while [#4579](https://github.com/DenisSergeevitch/whales2human/pull/4579) is open.

## Next step

Only if a future PR adds enough independent clean beginnings to reach 910 effective votes would the planned T-3112 turn score run on the frozen arms. Until then the honest outcome is the gate failure above, extending T-3944.