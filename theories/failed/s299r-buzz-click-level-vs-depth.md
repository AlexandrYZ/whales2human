# T-4075 · Foraging buzz apparent click level (zpeak0) vs. start depth in S299R (`12` day-clusters, `15` whales)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; individual foraging kinematics/biosonar; zero listener or social-call claim; reused recordings)
- **PR:** [#4075](https://github.com/DenisSergeevitch/whales2human/pull/4075)
- **Frozen plan:** [`experiments/s299r-buzz-click-level-vs-depth/plan.md`](../../experiments/s299r-buzz-click-level-vs-depth/plan.md) (committed in `6ba032f09` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s299r-buzz-click-level-vs-depth/score.py) · [`check.py`](../../experiments/s299r-buzz-click-level-vs-depth/check.py) (pure Python stdlib, max diff `1.110e-16`)
- **Dataset:** Reused `S299R` (`s299r_supplement.csv`, deduplicated on `(ind, sfromtot)`, cut strictly before each whale's first active sonar `CAS`/`HPS`/`MPS`, with a priori reliability filter `ClickN >= 5` and `ClickN / duration <= 5.0/s` on `RC` trains; credits Isojunno et al. 2021 / Sea Mammal Research Unit, St Andrews & FFI Norway).

## Plain-language summary

Within foraging buzzes (`label == 'BUZZ'`, finite `zpeak0`) before the first active sonar in `S299R`, does off-axis apparent first-click level (`zpeak0`) vary systematically with buzz start depth (`Spearman rho(depth_first, zpeak0)`)? **The planned test did not pass (`NOT_SUPPORTED`).** Across `12` recording-day clusters (`15` whales, `1,049` observations), `P1` averages **`-0.3829`** (`2/12` positive days, exact two-sided `p_day = 0.00195`, 95% CI `[-0.5192, -0.2309]`), with guards `G1` `-0.2120` (`p = 0.04297`), `G2` `-0.3940` (`p = 0.00098`), `G3` `-0.3898` (`p = 0.00195`), `G4` `-0.4207` (`p = 0.00293`). Because the frozen `p_day < 0.01` gate across `P1` and `G1`–`G4` was not met, the verdict is `NOT_SUPPORTED` (note that a wide interval does not establish equivalence or zero effect).

## Observed results vs. pre-registered guards

| Spec | Day-clusters | Whales | Observations | `mean_stat` (rho) | Exact `p_day` | Pos days | 95% day-boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All depths, before first sonar (`ExposureType == 'BP'`), finite `zpeak0`) | 12 | 15 | 1,049 | `-0.3829` | `0.00195` | `2/12` | `[-0.5192, -0.2309]` |
| **`G1`** (Deep buzzes (`depth_first >= 200 m`)) | 11 | 13 | 785 | `-0.2120` | `0.04297` | `2/11` | `[-0.3774, -0.0372]` |
| **`G2`** (Strictly before first `NS` ship approach) | 12 | 15 | 783 | `-0.3940` | `0.00098` | `1/12` | `[-0.5349, -0.2523]` |
| **`G3`** (Longer buzzes (`duration >= 5.0 s`)) | 12 | 15 | 988 | `-0.3898` | `0.00195` | `2/12` | `[-0.5337, -0.2349]` |
| **`G4`** (All `BP` rows (including post-exposure `BP`)) | 12 | 15 | 1,614 | `-0.4207` | `0.00293` | `2/12` | `[-0.5706, -0.2455]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `zpeak0` is the off-axis apparent level of the first click only (affected by tag placement and head orientation rather than calibrated on-axis source level), and all `15` whales (`12` day-clusters) are Norwegian males.
- **Next decisive test:** Measure on-axis buzz source levels on calibrated multi-hydrophone arrays across foraging depths.

## Reproduction

```bash
python3 -I experiments/s299r-buzz-click-level-vs-depth/score.py --self-test
python3 -I experiments/s299r-buzz-click-level-vs-depth/score.py --data-dir "$D" --json-out "$D/t4075.json"
python3 -I experiments/s299r-buzz-click-level-vs-depth/check.py --data-dir "$D" --score-json "$D/t4075.json"
```
