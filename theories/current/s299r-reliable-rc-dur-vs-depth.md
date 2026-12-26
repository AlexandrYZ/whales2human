# T-3632 · Reliable regular search-click trains become systematically shorter at greater depth in `S299R` (`12/12` day-clusters)

- **Verdict:** `SUPPORTED` (Stage 3; individual foraging search-bout structure; zero listener or social-call claim; reused recordings)
- **PR:** [#3632](https://github.com/DenisSergeevitch/whales2human/pull/3632)
- **Frozen plan:** [`experiments/s299r-reliable-rc-dur-vs-depth/plan.md`](../../experiments/s299r-reliable-rc-dur-vs-depth/plan.md) (committed in `18f628723` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s299r-reliable-rc-dur-vs-depth/score.py) · [`check.py`](../../experiments/s299r-reliable-rc-dur-vs-depth/check.py) (pure Python stdlib, max diff `0.000e+00`)
- **Dataset:** Reused `S299R` (`s299r_supplement.csv`, deduplicated on `(ind, sfromtot)`, cut before each whale's first active sonar `CAS`/`HPS`/`MPS`, with a priori reliability filter `ClickN >= 5` and `ClickN / duration <= 5.0/s` per Isojunno et al. 2021 §2.3/§3.1; credits Isojunno et al. 2021 / Sea Mammal Research Unit, St Andrews & FFI Norway).

## Plain-language summary

Within a priori reliable regular search-click trains (`label == "RC"`, `ClickN >= 5`, `rate <= 5/s`) recorded before the first active sonar in `S299R`, do search trains become systematically shorter at greater depth? **Yes (`SUPPORTED`).** Across `12` recording-day clusters (`15` whales, `3,172` trains), within-whale Spearman `rho(depth_first, duration)` averages **`-0.3933`** (`0/12` positive / `12/12` negative, exact two-sided `p_day = 0.00049`, 95% CI `[-0.4921, -0.2970]`), and all pre-registered guards pass (`G1` `>= 200 m`: `-0.3110`, `p = 0.00488`; `G2` before `NS`: `-0.3613`, `0/12` pos; `G3` `nextLabel == "BUZZ"`: `-0.4003`, `p = 0.00098`; `G4` `ClickN > 5`: `-0.3940`, `0/12` pos).

**Post-hoc foraging-phase caveat (added after review by `@sergey-nechaev`):** The `>= 200 m` cut (`G1`) still includes descent and ascent transit below `200 m`. When restricted to the active foraging phase *between the first and last buzz of each dive* (dives split at `> 300 s` gaps, via `posthoc_foraging_phase.py`), `>= 200 m` trains weaken to **`-0.1443`** (`11` days, `1,445` trains, `4/11` pos, `p = 0.0840`, missing `0.01`, whereas across all depths between buzzes it remains `-0.3251`, `0/12` pos, `p = 0.00049`). Moreover, from `200 m` on, trains that do *not* end in a buzz shorten just as much (`-0.3622`, `p = 0.0039`) as those that end in a buzz (`-0.2944`, `p = 0.0078`). Thus the supported conclusion is that **in their deeper dives these Norwegian males make shorter regular-click trains**, while whether shorter trains reflect within-bottom depth or buzz interruptions remains open.

## Observed results vs. pre-registered guards

| Spec | Day-clusters | Whales | Trains | `mean_stat` (`rho`) | Exact `p_day` | Pos days | 95% day-boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (all depths, before first sonar)** | 12 | 15 | 3,172 | `-0.3933` | `0.00049` | `0/12` | `[-0.4921, -0.2970]` |
| **`G1` (deep `depth_first >= 200 m`)** | 12 | 14 | 2,017 | `-0.3110` | `0.00488` | `2/12` | `[-0.4535, -0.1561]` |
| **`G2` (strictly before first `NS`)** | 12 | 15 | 2,328 | `-0.3613` | `0.00049` | `0/12` | `[-0.4608, -0.2761]` |
| **`G3` (subset: `nextLabel == "BUZZ"`)** | 12 | 15 | 921 | `-0.4003` | `0.00098` | `1/12` | `[-0.4952, -0.2851]` |
| **`G4` (`T-316` cut `ClickN > 5`)** | 12 | 15 | 3,152 | `-0.3940` | `0.00049` | `0/12` | `[-0.4932, -0.2939]` |

### Post-hoc foraging-phase & buzz-vs-nonbuzz check (added after review by `@sergey-nechaev`)

*Chosen after seeing the frozen results; reproducible via `python3 -I experiments/s299r-reliable-rc-dur-vs-depth/posthoc_foraging_phase.py --data-dir "$D"` (separate from frozen `score.py`/`check.py`, which cover only the frozen result):*

| Post-hoc subset (dives split at `> 300 s`) | Days | Trains | Mean `rho` | Exact `p_day` | Pos days |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Between first & last buzz (all depths) | 12 | 1,806 | `-0.3251` | `0.00049` | `0/12` |
| **Between first & last buzz (`>= 200 m`)** | 11 | 1,445 | `-0.1443` | `0.08398` | `4/11` |
| `>= 200 m`, `nextLabel != "BUZZ"` | 10 | 1,330 | `-0.3622` | `0.00391` | `1/10` |
| `>= 200 m`, `nextLabel == "BUZZ"` | 9 | 653 | `-0.2944` | `0.00781` | `1/9` |
| Between buzzes `>= 200 m`, `nextLabel != "BUZZ"` | 9 | 825 | `-0.1602` | `0.13672` | `3/9` |
| Between buzzes `>= 200 m`, `nextLabel == "BUZZ"` | 9 | 584 | `-0.2743` | `0.00781` | `1/9` |

## Strongest limitation & next decisive test

- **Strongest limitation:** All `15` whales (`12` day-clusters) in `S299R` are high-latitude Norwegian males, and as the post-hoc foraging-phase check shows, restricting `>= 200 m` trains to the active foraging window *between the first and last buzz* weakens the correlation to `-0.1443` (`p = 0.0840`), while non-buzz-ending trains shorten as much as buzz-ending trains. Thus the effect primarily reflects shorter trains on deeper dives (and transit vs. bottom), leaving within-bottom depth scaling and buzz-interruption causation open.
- **Next decisive test:** Test within-bottom-phase `rho(depth, duration)` on multi-region pelagic DTAGs with continuous depth profiles and explicit dive-bottom boundaries (`>= 25` day-clusters) to separate dive-level depth selection from within-bottom bout shortening.

## Reproduction

```bash
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/score.py --self-test
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/score.py --data-dir "$D" --json-out "$D/t3632.json"
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/check.py --data-dir "$D" --score-json "$D/t3632.json"
python3 -I experiments/s299r-reliable-rc-dur-vs-depth/posthoc_foraging_phase.py --data-dir "$D"
```
