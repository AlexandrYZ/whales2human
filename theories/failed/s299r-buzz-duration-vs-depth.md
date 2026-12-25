# T-2962 · Does Feeding-Buzz Duration Scale with Capture Depth on Norwegian Baseline Tags? (`S299R`)

- **PR:** [#2962](https://github.com/DenisSergeevitch/whales2human/pull/2962) (`@kviz781`)
- **Stage:** Stage 3 (single-whale depth-stratified foraging chase duration on Norway baseline tags; zero listener claim)
- **Frozen plan:** [`experiments/s299r-buzz-duration-vs-depth/plan.md`](../../experiments/s299r-buzz-duration-vs-depth/plan.md) (committed and pushed at `3bdec1b33` before scoring)
- **Verdict:** **`NOT_SUPPORTED`** — across `893` strictly pre-exposure feeding buzzes from `13` Norwegian tags (`12` day-clusters) in `S299R`, within-cluster `slope(ln duration ~ depth_km)` shows an exact `6/12` sign split around zero (`P1: b_bar = +0.1055 ln s / km`, exact `p_cluster = 0.8306`, `p_shift = 0.6567`, `95% CI [-0.7332, +1.0324]`), with null Spearman rank correlation (`G2: -0.0375`, `p_cluster = 0.7192`) and null all-`BP` slope (`G3: +0.1769`, `p_cluster = 0.6533`).

## 1. Motivation and Scope

Open PR [#2951](https://github.com/DenisSergeevitch/whales2human/pull/2951) (still open) showed that preceding search-train click pace and acceleration do not forecast ensuing feeding-buzz duration. Here we tested whether **capture depth** (`depth_first` in km) itself drives systematic variation in feeding-buzz duration (`ln duration`) — for example, if shallower mesopelagic vs. deeper bathypelagic/benthic prey off Norway require different terminal chase durations.

## 2. Dataset, Hygiene, and Verification

- **Source:** Pinned `S299R` `s299r_supplement.csv` (`SHA-256 6727f0d724cfdc52c54b620380b85d944ce3f41bfdc4be2b305550523005587d`, never committed).
- **Hygiene:** Deduplicated exact `(ind, sfromtot)` pairs (first kept); each tag cut strictly before its first `CAS`/`HPS`/`MPS` sonar row (`sfromtot < t_sonar`), requiring `label == 'BUZZ'`, `ExposureType == 'BP'`, `Focal == 'TRUE'`, `duration > 0`, `depth_first >= 0`; grouped into `12` day-clusters (`ind[:8]`, `>= 10` buzzes per cluster).
- **Self-test & independent verification:**
  - `score.py --self-test`: AR(1) null gave `b_bar = +0.0240` (`p_cl = 0.8809`, `p_sh = 0.8308`); planted `+0.50 / km` recovered `+0.4928` (`p_cl = 0.0063`, `p_sh = 0.0050`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 4 cohorts and exact `p_cluster` values to `max abs diff = 2.220e-16 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

| Cohort / Guard | Clusters / Tags / Buzzes | `b_bar` (`ln s / km` or `rho`) | Pos / Total | Exact `p_cluster` | `p_shift` | 95% Cluster Bootstrap CI |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **`P1` pre-sonar OLS** | **12 / 13 / 893** | **`+0.1055`** | **6 / 12** | **`0.8306`** | **`0.6567`** | **`[-0.7332, +1.0324]`** |
| `G1` `depth_first >= 200 m` OLS | 10 / 11 / 644 | `-1.3003` | 4 / 10 | `0.1172` | `0.0080` | `[-2.9307, +0.0653]` |
| `G2` pre-sonar Spearman `rho` | 12 / 13 / 893 | `-0.0375` | 7 / 12 | `0.7192` | `0.4032` | `[-0.2361, +0.1436]` |
| `G3` all-`BP` OLS | 12 / 13 / 1,370 | `+0.1769` | 6 / 12 | `0.6533` | `0.3593` | `[-0.5621, +0.8852]` |

## 4. What to Preserve

- Feeding-buzz duration does not scale consistently with capture depth across Norwegian baseline day-clusters (`6/12` positive, `p_cl = 0.8306`, Spearman `-0.0375`).
- In `G1` (`depth >= 200 m`), the negative mean OLS slope (`-1.3003`, `4/10` clusters positive, `p_cl = 0.1172`) is driven by a subset of deep-foraging clusters with wide dispersion (`CI [-2.9307, +0.0653]`) and does not reach cluster-level significance. Any future test of prey-guild effects on chase duration should pair buzz logs with seafloor altitude (`altitude = bottom_depth - depth`) rather than absolute depth alone.
