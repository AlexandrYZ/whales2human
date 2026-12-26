# T-3632 · Reliable regular search-click trains become systematically shorter at greater depth in `S299R` (`12/12` day-clusters)

- **Verdict:** `SUPPORTED` (Stage 3; individual foraging search-bout structure; zero listener or social-call claim; reused recordings)
- **PR:** [#3632](https://github.com/DenisSergeevitch/whales2human/pull/3632)
- **Frozen plan:** [`experiments/s299r-reliable-rc-dur-vs-depth/plan.md`](../../experiments/s299r-reliable-rc-dur-vs-depth/plan.md) (committed in `18f628723` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s299r-reliable-rc-dur-vs-depth/score.py) · [`check.py`](../../experiments/s299r-reliable-rc-dur-vs-depth/check.py) (pure Python stdlib, max diff `0.000e+00`)
- **Dataset:** Reused `S299R` (`s299r_supplement.csv`, deduplicated on `(ind, sfromtot)`, cut before each whale's first active sonar `CAS`/`HPS`/`MPS`, with a priori reliability filter `ClickN >= 5` and `ClickN / duration <= 5.0/s` per Isojunno et al. 2021 §2.3/§3.1; credits Isojunno et al. 2021 / Sea Mammal Research Unit, St Andrews & FFI Norway).

## Plain-language summary

Within a priori reliable regular search-click trains (`label == "RC"`, `ClickN >= 5`, `rate <= 5/s`) recorded before the first active sonar in `S299R`, do search trains become systematically shorter at greater depth? **Yes (`SUPPORTED`).** Across `12` recording-day clusters (`15` whales, `3,172` trains), within-whale Spearman `rho(depth_first, duration)` averages **`-0.3933`** (`0/12` positive / `12/12` negative, exact two-sided `p_day = 0.00049`, 95% CI `[-0.4921, -0.2970]`). Crucially — unlike the shallow-driven effects in `T-3623` and `T-3624` — this negative depth gradient **persists strongly within deep foraging (`G1`, `depth_first >= 200 m`: `-0.3110`, `2/12` pos, exact `p_day = 0.00488`)**, as well as strictly before the first `NS` ship approach (`G2`: `-0.3613`, `0/12` pos, `p = 0.00049`), within prey-encounter trains ending in a buzz (`G3`: `-0.4003`, `1/12` pos, `p = 0.00098`), and under the `T-316` cut `ClickN > 5` (`G4`: `-0.3940`, `0/12` pos, `p = 0.00049`). Deeper foraging trains are systematically broken into shorter bouts, consistent with denser prey-encounter interruptions at depth.

## Observed results vs. pre-registered guards

| Spec | Day-clusters | Whales | Trains | `mean_stat` (`rho`) | Exact `p_day` | Pos days | 95% day-boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (all depths, before first sonar)** | 12 | 15 | 3,172 | `-0.3933` | `0.00049` | `0/12` | `[-0.4921, -0.2970]` |
| **`G1` (deep `depth_first >= 200 m`)** | 12 | 14 | 2,017 | `-0.3110` | `0.00488` | `2/12` | `[-0.4535, -0.1561]` |
| **`G2` (strictly before first `NS`)** | 12 | 15 | 2,328 | `-0.3613` | `0.00049` | `0/12` | `[-0.4608, -0.2761]` |
| **`G3` (subset: `nextLabel == "BUZZ"`)** | 12 | 15 | 921 | `-0.4003` | `0.00098` | `1/12` | `[-0.4952, -0.2851]` |
| **`G4` (`T-316` cut `ClickN > 5`)** | 12 | 15 | 3,152 | `-0.3940` | `0.00049` | `0/12` | `[-0.4932, -0.2939]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** All `15` whales (`12` day-clusters) in `S299R` are high-latitude Norwegian males foraging in stratified benthic/deep-scattering-layer habitats; `rho(depth_first, duration) < 0` reflects both prey-encounter rate increasing with depth and long uninterrupted descent trains starting shallow.
- **Next decisive test:** Compute `rho(depth_first, duration)` separately for non-buzz-ending (`nextLabel == "RC"`) vs. buzz-ending (`nextLabel == "BUZZ"`) deep trains (`>= 200 m`) on multi-region pelagic DTAGs to test whether deeper search trains are shorter solely because of higher buzz-interruption rate or also because of shorter non-buzz bouts.

## Reproduction

```bash
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/score.py --self-test
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/score.py --data-dir "$D" --json-out "$D/t3632.json"
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/check.py --data-dir "$D" --score-json "$D/t3632.json"
```
