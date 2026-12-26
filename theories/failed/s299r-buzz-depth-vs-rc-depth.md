# T-3634 · Explicitly labeled `S299R` buzzes are `+54 m` deeper than regular clicks overall, but not deeper within the `>= 200 m` foraging layer

- **Verdict:** `NOT_SUPPORTED` (Stage 3; individual foraging depth stratification; zero listener or social-call claim; reused recordings; passes `P1`, `G2`, `G3`, `G4` at `p < 0.006`, fails deep-layer `G1 >= 200 m` at `p = 0.6563`)
- **PR:** [#3634](https://github.com/DenisSergeevitch/whales2human/pull/3634)
- **Frozen plan:** [`experiments/s299r-buzz-depth-vs-rc-depth/plan.md`](../../experiments/s299r-buzz-depth-vs-rc-depth/plan.md) (committed in `7d5543dac` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s299r-buzz-depth-vs-rc-depth/score.py) · [`check.py`](../../experiments/s299r-buzz-depth-vs-rc-depth/check.py) (pure Python stdlib, max diff `3.553e-14`)
- **Dataset:** Reused `S299R` (`s299r_supplement.csv`, deduplicated on `(ind, sfromtot)`, cut before each whale's first active sonar `CAS`/`HPS`/`MPS`, comparing `label == "BUZZ"` against a priori reliable `RC` trains `ClickN >= 5, rate <= 5/s`; credits Isojunno et al. 2021 / Sea Mammal Research Unit, St Andrews & FFI Norway).

## Plain-language summary

In `T-3619`, unlabeled `5–20 s` silent gaps in Norwegian `S429C` tags averaged `-53.0 m` shallower than usual-click mean depth, raising the question whether Norwegian buzzes are genuinely shallower or whether unlabeled gaps were confounded by shallow non-buzz pauses. Using **explicitly labeled** `BUZZ` vs. reliable `RC` trains before the first active sonar in Norwegian `S299R` (`12` day-clusters, `15` whales, `1,074` buzzes, `3,172` `RC` trains), the sign flips completely: buzzes occur **`+53.63 m` deeper** than reliable `RC` trains (`11/12` day-clusters positive, exact `p_day = 0.00586`, 95% CI `[+25.04, +76.41]`), holding strictly before the first `NS` ship approach (`G2`: `+64.78 m`, `12/12` pos, `p = 0.00049`), under medians (`G3`: `+55.86 m`, `p = 0.00146`), and across all `BP` rows (`G4`: `+56.60 m`, `p = 0.00537`). **However, within the deep foraging layer itself (`G1`, `depth_first >= 200 m`, `12` days, `14` whales, `815` buzzes vs. `2,017` `RC` trains), the offset drops to `+8.44 m` (`7/12` pos, exact `p_day = 0.6563`, 95% CI `[-24.40, +31.65]`)**, failing the frozen `G1 < 0.01` gate (`NOT_SUPPORTED`). Thus, Norwegian buzzes are deeper than `RC` overall primarily because whales start search-clicking during shallow descent (`< 200 m`), while *inside* the `>= 200 m` layer buzzes and search clicks share essentially the same depth.

## Observed results vs. pre-registered guards

| Spec | Day-clusters | Whales | Buzzes | `RC` trains | `mean_dz` (m) | Exact `p_day` | Pos days | 95% day-boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (all depths, before first sonar)** | 12 | 15 | 1,074 | 3,172 | `+53.63` | `0.00586` | `11/12` | `[+25.04, +76.41]` |
| **`G1` (deep `depth_first >= 200 m`)** | 12 | 14 | 815 | 2,017 | `+8.44` | `0.65625` | `7/12` | `[-24.40, +31.65]` |
| **`G2` (strictly before first `NS`)** | 12 | 15 | 808 | 2,328 | `+64.78` | `0.00049` | `12/12` | `[+49.30, +79.59]` |
| **`G3` (median depth difference)** | 12 | 15 | 1,074 | 3,172 | `+55.86` | `0.00146` | `11/12` | `[+30.19, +83.29]` |
| **`G4` (all `BP` rows)** | 12 | 15 | 1,651 | 5,141 | `+56.60` | `0.00537` | `11/12` | `[+26.79, +79.57]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `S299R` pools `BUZZ` and `RC` trains across dives within each whale rather than pairing them within individual dives, and covers `15` Norwegian males (`12` day-clusters).
- **Next decisive test:** Compute within-dive `mean(depth | BUZZ) - mean(depth | bottom RC)` on multi-region DTAGs with explicit buzz labels and dive IDs to test whether prey capture sits deeper than search clicking *within* the bottom phase of individual dives.

## Reproduction

```bash
python3 -I experiments/s299r-buzz-depth-vs-rc-depth/score.py --self-test
python3 -I experiments/s299r-buzz-depth-vs-rc-depth/score.py --data-dir "$D" --json-out "$D/t3634.json"
python3 -I experiments/s299r-buzz-depth-vs-rc-depth/check.py --data-dir "$D" --score-json "$D/t3634.json"
```
