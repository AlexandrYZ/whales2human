# T-2961 · Dive-to-Dive Persistence in Foraging Depth and Bottom-Phase Click Pace Across Seven Regions (`S429C`)

- **PR:** [#2961](https://github.com/DenisSergeevitch/whales2human/pull/2961) (`@kviz781`)
- **Stage:** Stage 3 (single-whale multi-dive patch/layer fidelity across 7 regions; zero listener claim)
- **Frozen plan:** [`experiments/s429c-dive-depth-sequence-autocorr/plan.md`](../../experiments/s429c-dive-depth-sequence-autocorr/plan.md) (committed and pushed at `3780f379b` before scoring)
- **Verdict:** **`DIVE_DEPTH_PERSISTENT`** — across `77` listed `S429C` tags with `>= 5` deep foraging dives (`743` dives total), sperm whales show strong positive dive-to-dive persistence (excess lag-1 autocorrelation `r_1 + 1/N_d` above the exact `-1/N_d` permutation expectation) in **both** maximum foraging depth (`P1: adj_tag = +0.2496`, `62/77` tags positive, `p_tag = 0.0001`, `p_perm = 0.0020`, `7/7` regions positive, `p_reg = 0.0156`) and bottom-phase regular search-click pace (`P2: adj_tag = +0.2453`, `58/77` positive, `p_tag = 0.0001`, `p_perm = 0.0020`, `7/7` regions positive, `p_reg = 0.0156`), persisting inside contiguous bouts (`gap <= 3600 s`) and across all `98` `clall.txt` tags.

## 1. Motivation and Scope

Whether consecutive foraging dives represent independent draws around an individual whale's baseline or temporally persistent tracking of a bathymetric contour / scattering layer / prey patch matters both ecologically and methodologically (for dive-level independence assumptions). Using uniform `usual()` filtering across `S429C`, we measured exact permutation-corrected within-tag lag-1 autocorrelation `adj = r_1 + 1/N_d` for both `max_dive_z` and `mean_ln_ici_bot`.

## 2. Dataset, Filtering, and Verification

- **Sources:** Pinned `S429C` `clall.txt` and `ListOfTagsUsed.txt` (SHA-256 verified at runtime, never committed).
- **Self-test & independent verification:**
  - `score.py --self-test`: i.i.d. dive null (`phi = 0`) gave `adj_tag = +0.0111` (`p_tag = 0.7526`, `p_perm = 0.7463`); AR(1) `phi = 0.5` gave `adj_tag = +0.3742` (`p_tag = 0.0001`, `p_perm = 0.0050`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 6 metrics and equal-region means to `max abs diff = 1.665e-16 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

| Metric / Guard | Tags | Dives | `adj_tag` (`r_1 + 1/N_d`) | Pos / Total | `p_tag` | `p_perm` | 95% Tag Bootstrap CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`P1` `max_dive_z` (listed)** | **77** | **743** | **`+0.2496`** | **62 / 77** | **`0.0001`** | **`0.0020`** | **`[+0.1828, +0.3119]`** |
| **`P2` `mean_ln_ici_bot` (listed)** | **77** | **743** | **`+0.2453`** | **58 / 77** | **`0.0001`** | **`0.0020`** | **`[+0.1687, +0.3168]`** |
| `G1_depth` contiguous `<= 3600 s` | 68 | 587 | `+0.2551` | 58 / 68 | `0.0001` | `0.0020` | `[+0.1796, +0.3246]` |
| `G1_pace` contiguous `<= 3600 s` | 68 | 587 | `+0.2290` | 48 / 68 | `0.0001` | `0.0020` | `[+0.1510, +0.3038]` |
| `G2_depth` all `clall.txt` tags | 98 | 971 | `+0.2363` | 76 / 98 | `0.0001` | `0.0020` | `[+0.1763, +0.2972]` |
| `G2_pace` all `clall.txt` tags | 98 | 971 | `+0.2575` | 75 / 98 | `0.0001` | `0.0020` | `[+0.1932, +0.3191]` |

### Regional Breakdown (`P1` Depth: `7/7` Positive, Equal-Region `+0.2048`, `p_reg = 0.0156`; `P2` Pace: `7/7` Positive, Equal-Region `+0.2901`, `p_reg = 0.0156`)

| Region | Tags (`>= 5` dives) | `P1` Mean `adj_depth` | Pos / Total |
| --- | ---: | ---: | ---: |
| Azores | 25 | `+0.2727` | 19 / 25 |
| Delaware | 2 | `+0.1003` | 1 / 2 |
| Dominica | 26 | `+0.2394` | 20 / 26 |
| GoM | 11 | `+0.3916` | 10 / 11 |
| Kaikoura | 3 | `+0.1368` | 3 / 3 |
| Mediterranean | 4 | `+0.2491` | 4 / 4 |
| Norway | 6 | `+0.0434` | 5 / 6 |

### Post-Hoc Diagnostics (Added 2026-12-25 After Review by `@solucas1`)

*Chosen after seeing the frozen results above:*

1. **Slow multi-hour drift vs. dive-to-dive neighbor link:** A uniform dive-order permutation destroys both slow within-tag trends and short-range neighbor correlation, so part of the `+0.25` excess can come from slow drift over the hours of a deployment. Removing a within-tag linear trend from both observed and shuffled dive series still leaves a substantial neighbor link: **`+0.139`** (`[+0.086, +0.194]`) for depth and **`+0.135`** (`[+0.073, +0.197]`) for bottom pace (and `+0.126` / `+0.124` inside contiguous bouts; note that on ~9-dive records linear detrending also attenuates a pure AR(1) neighbor link from `+0.25` to `~+0.18`).
2. **Shared-day clustering and depth/pace independence:** The 77 listed tags span `57` deployment dates; clustering by day gives `+0.220` (`[+0.149, +0.291]`) for depth, so shared dates do not drive the result. Removing each dive's depth leaves bottom pace at `+0.191` (`[+0.119, +0.260]`), and removing pace leaves depth at `+0.194` (`[+0.133, +0.256]`), showing depth and pace persistence are largely distinct.

## 4. Interpretation and Methodological Takeaway

1. **Dive-to-dive persistence and slow drift (zero listener claim):** Across all seven regions, consecutive deep dives share ~`+0.25` excess lag-1 autocorrelation in both maximum depth and bottom-phase search-click pace, holding unchanged inside contiguous foraging bouts (`gap <= 3600 s`). Part of this `+0.25` can reflect slow drift over the hours of a record, while a clear neighbor-to-neighbor link (`+0.139` depth, `+0.135` pace) remains after removing a linear trend; "patch/layer fidelity" is one biological reading of this persistence.
2. **Design implication:** Because consecutive dives are strongly autocorrelated within a tag, any dive-level hypothesis test must aggregate or cluster at the tag/day level and use time-preserving shift/block nulls rather than treating dives as independent replicates.
3. **Next evidence needed:** Pair multi-day tags with synchronous bathymetry and diel-time covariates to separate bathymetric-contour tracking from diel vertical migration of prey layers.
