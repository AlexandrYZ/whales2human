# T-2979 · Body pitch does not independently predict regular click pace once depth, vertical speed, ODBA, and duration are controlled (`S299R`)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; zero listener claim)
- **PR:** [#2979](https://github.com/DenisSergeevitch/whales2human/pull/2979)
- **Frozen plan:** [`experiments/s299r-rc-pitch-vs-click-pace/plan.md`](../../experiments/s299r-rc-pitch-vs-click-pace/plan.md)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s299r-rc-pitch-vs-click-pace/score.py) · [`check.py`](../../experiments/s299r-rc-pitch-vs-click-pace/check.py) (pure Python stdlib, max diff `2.998e-15`)
- **Dataset:** `S299R` (`s299r_supplement.csv`, strictly pre-exposure deduplicated baseline `Focal == TRUE`, `ExposureType == BP`, `label == RC`, `12` day-clusters, `2,905` trains; SHA-256 verified at runtime; Isojunno et al. / 3S northern Norway DTAG archive cited in [`SOURCES.md`](../../SOURCES.md))

## Plain-language summary

Does a sperm whale's body pitch (nose-down vs. nose-up angle in radians) independently predict how fast or slow it emits regular search clicks (`ln(ICI_med)`), beyond its diving depth and vertical swimming speed? In an unadjusted bivariate regression (`G2`), nose-up pitch appears weakly associated with slightly slower clicking (`+0.0974`, `9/12` day-clusters positive, `p_cluster = 0.0894`, `p_shift = 0.0100`). However, once depth (`depth_km`), vertical speed (`vspeed_mean`), dynamic body acceleration (`odba_rms`), and train duration (`ln(duration)`) are controlled in the frozen primary model (`P1`), that association disappears and flips sign (`b_cluster = -0.1283`, `3/12` clusters positive, exact `2^12` `p_cluster = 0.2485`, `500`-shift `p_shift = 0.1058`, 95% cluster-bootstrap CI `[-0.3221, +0.0696]`). The same null holds in deep foraging (`depth_mean >= 200 m`, `G1`: `-0.0889`, `p_cluster = 0.4814`) and across all-`BP` rows (`G3`: `-0.0587`, `p_cluster = 0.5454`).

## Observed results vs. guards

All rows are deduplicated on `(ind, sfromtot)` (keeping first), restricted to `Focal == TRUE`, `ExposureType == BP`, `label == RC`, and (except `G3`) cut strictly before each tag's first `CAS`/`HPS`/`MPS` sonar row. Day-clusters group concurrent same-day tags by `ind[:8]`.

| Spec | Model & cohort | Clusters | Trains | `b_cluster` | `p_cluster` | `p_shift` | Pos clusters | 95% boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (primary)** | Partial OLS (given depth, vspeed, ODBA, ln dur), pre-exposure | 12 | 2,905 | `-0.1283` | `0.2485` | `0.1058` | `3/12` | `[-0.3221, +0.0696]` |
| **`G1` (deep >= 200 m)** | Partial OLS, pre-exposure, `depth_mean >= 200 m` | 11 | 1,752 | `-0.0889` | `0.4814` | `0.6367` | `5/11` | `[-0.3218, +0.1451]` |
| **`G2` (bivariate)** | Bivariate `ln(ICI_med) ~ pitch_mean`, pre-exposure | 12 | 2,905 | `+0.0974` | `0.0894` | `0.0100` | `9/12` | `[-0.0022, +0.1896]` |
| **`G3` (all-`BP`)** | Partial OLS, all deduplicated `BP` rows (incl. post-sonar `BP`) | 12 | 4,772 | `-0.0587` | `0.5454` | `0.3174` | `5/12` | `[-0.2313, +0.1233]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `pitch_mean` and `vspeed_mean` are strongly collinear during steep descents and ascents, inflating the variance of the partial pitch slope across the `12` day-clusters (95% CI spans `[-0.322, +0.070]`), so small posture effects (`|b| < 0.10`) cannot be ruled out.
- **Next decisive test:** Test whether fine-scale click-level pitch changes during level bottom-phase searching (where `vspeed_mean` is near zero) predict instantaneous `ICI` changes using continuous high-rate DTAG PRH records (`S06`).

## Reproduction

```bash
python experiments/s299r-rc-pitch-vs-click-pace/score.py --self-test
python experiments/s299r-rc-pitch-vs-click-pace/score.py --data-dir /path/to/s299r --json-out t2979.json
python experiments/s299r-rc-pitch-vs-click-pace/check.py --data-dir /path/to/s299r --score-json t2979.json
```
