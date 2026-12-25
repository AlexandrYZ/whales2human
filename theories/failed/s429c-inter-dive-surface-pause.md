# T-2947 · Does Dive-Bottom Acoustic Foraging Activity Forecast Ensuing Surface Recovery Silence? (`S429C`)

- **PR:** [#2947](https://github.com/DenisSergeevitch/whales2human/pull/2947) (`@kviz781`)
- **Stage:** Stage 3 (single-whale dive-to-surface recovery forecast across 7 regions; zero listener claim)
- **Frozen plan:** [`experiments/s429c-inter-dive-surface-pause/plan.md`](../../experiments/s429c-inter-dive-surface-pause/plan.md) (committed and pushed at `fc5a4647b` before scoring)
- **Verdict:** **`NOT_SUPPORTED`** — across `665` consecutive deep-dive pairs from `102` listed `S429C` tags across `7` regions, adding bottom-phase foraging-pause fraction (`pause_frac`) and mean regular search-click pace (`mean_ln_ici`) to dive duration (`ln(dive_dur)`) and maximum depth (`max_dive_z_km`) worsened out-of-region surface recovery silence (`ln(surface_gap)`) forecasts (`P1 LORO dMSE = -0.001036`, `-1.15%`, `4/7` regions positive, exact `p_region = 0.8125`, `p_shift = 0.8403`).

## 1. Motivation and Scope

Deep foraging dives are followed by surface recovery silences (`600 < surface_gap <= 3600 s`). Dive duration and maximum depth index coarse aerobic/hydrostatic load, whereas bottom-phase click pauses (`> 2.5 s`, spanning feeding buzzes and handling intervals) and regular search-click pace (`mean_ln_ici`) index within-dive foraging intensity. Here we tested whether dive-level acoustic summaries improve out-of-region (`LORO`) forecasts of the ensuing surface recovery duration beyond dive duration and maximum depth.

## 2. Dataset, Filtering, and Verification

- **Sources:** Pinned `S429C` files verified by SHA-256 at runtime (never committed):
  - `clall.txt` (`266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2`)
  - `ListOfTagsUsed.txt` (`4756564011fa6dbadb4ede563cff1a285bfb3eccf4001f0fda25c4308ad58eb6`)
- **Uniform `usual()` filter:** Applied uniformly to every tag. Dives split at raw-click gaps `> 600 s`, keeping consecutive deep-dive pairs (`max_dive_z >= 200 m`, `max_dive_z_next >= 200 m`, `dive_dur >= 300 s`, `600 < surface_gap <= 3600 s`, `>= 30` usual intervals in `(0.20, 2.50] s`, `>= 20` bottom clicks at `z >= 0.75 * max_dive_z` spanning `>= 60 s`).
- **Self-test & independent verification:**
  - `score.py --self-test`: synthetic null gave `dMSE = -0.000717` (`-0.70%`, `p_shift = 0.7624`); planted `+0.25` acoustic effect gave `dMSE = +0.114266` (`+55.34%`, `p_shift = 0.0099`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 5 CV evaluations and exact `p_region` values to `max abs diff = 1.092e-13 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

| Evaluation | Groups / Pairs | `MSE_M0` | `MSE_M1` | `dMSE` | `%dMSE` | Pos / Total | `p_region` / `p_tag` | `p_shift` / 95% CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`P1` LORO (listed)** | **7 reg / 665** | **0.090326** | **0.091363** | **`-0.001036`** | **`-1.15%`** | **4 / 7** | **`p_reg = 0.8125`** | **`p_sh = 0.8403`** |
| `G1` LOTO (listed) | 102 tags / 665 | 0.074082 | 0.072025 | `+0.002057` | `+2.78%` | 54 / 102 | `p_tag = 0.1722` | `[-0.000740, +0.004902]` |
| `G2a` LORO (`+pause_frac`) | 7 reg / 665 | 0.090326 | 0.090294 | `+0.000032` | `+0.04%` | 4 / 7 | `p_reg = 0.9688` | — |
| `G2b` LORO (`+mean_ln_ici`) | 7 reg / 665 | 0.090326 | 0.090596 | `-0.000270` | `-0.30%` | 4 / 7 | `p_reg = 0.9688` | — |
| `G3` LOTO (all `clall.txt`) | 131 tags / 869 | 0.087778 | 0.083506 | `+0.004272` | `+4.87%` | 73 / 131 | `p_tag = 0.0307` | `[+0.000457, +0.007992]` |

### Per-Region LORO `dMSE` (`P1`, Listed Tags)

| Region | Dive Pairs | `dMSE` |
| --- | ---: | ---: |
| Azores | 255 | `-0.008653` |
| Delaware | 13 | `-0.002107` |
| Dominica | 177 | `+0.003122` |
| GoM | 109 | `+0.000740` |
| Kaikoura | 18 | `+0.017585` |
| Mediterranean | 41 | `+0.000800` |
| Norway | 52 | `-0.018742` |

## 4. What to Preserve

- Across 7 global regions, neither dive-bottom foraging-pause fraction (`G2a +0.04%`) nor mean regular search-click pace (`G2b -0.30%`) generalizes out-of-region to forecast surface recovery silence beyond dive duration and max depth (`P1 -1.15%`, `p_reg = 0.8125`, `p_sh = 0.8403`), nor does the listed-tag LOTO gain reach significance (`G1 +2.78%`, `p_tag = 0.1722`).
- The modest all-tags LOTO gain (`G3 +4.87%`, `p_tag = 0.0307`) disappears under leave-one-region-out validation, pointing to regional baseline differences rather than a universal dive-level acoustic-to-recovery coupling. Any future physiological recovery test should use direct breath/respiration counts and stroke-rate/ODBA energy expenditure rather than click-gap proxies (cf. [T-1862](breath-ahead.md)).
