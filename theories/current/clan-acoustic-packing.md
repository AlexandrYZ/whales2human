# Do Pacific sperm whale clans with larger coda repertoires crowd or expand their acoustic space?

**Pre-registered verdict: `EXPANSION` (exploratory, $n = 7$ clans in `S02`).** Controlling for sampling effort via equal-sample rarefaction (`N = 500` codas/clan, `B = 200` draws, `min_type_n = 5`), Pacific clans with larger coda repertoires ($\bar{K}$) occupy a **broader within-click-count rhythm–tempo dispersion** (`rho(K, mean_Spread) = +0.7857`, exact two-sided permutation `p = 0.0480` across `5,040` permutations; rarefaction-draw 95% CI `[+0.4636, +0.9374]`; LOCO `[+0.6571, +0.8857]`, `7/7` positive) rather than crowding coda types closer together (`rho(K, mean_NND) = -0.2857`, exact two-sided `p = 0.5560`; rarefaction-draw 95% CI `[-0.5225, +0.4148]`; LOCO `[-0.7143, +0.1429]`).

@lebedevilya with Antigravity · 2026-12-28 · exploratory reanalysis of familiar public catalogue [S02](../../SOURCES.md#s02-pacific-codas) (no discovery status or progress bar changes) · [frozen plan (`a835006a81`)](../../experiments/clan-acoustic-packing/plan.md) · [full report](../../experiments/clan-acoustic-packing/report.md) · [scorer](../../experiments/clan-acoustic-packing/score.py) · [stdlib verifier](../../experiments/clan-acoustic-packing/check.py)

## What was tested

Across **22,013** eligible exact-deduped codas (from **24,237** raw rows; **725** exact duplicates removed) in the 7 named Pacific clans of `S02`, we asked whether larger repertoires are accommodated by **acoustic crowding** (smaller nearest-neighbor distance `mean_NND` between type centroids) or **acoustic expansion** (larger dispersion `mean_Spread` around the click-count centroid). To eliminate cross-dimension metric distortion, primary distances are computed strictly **within the same `nclicks` stratum** in exact Euclidean `(ln Duration, normalized ICI rhythm)` space, alongside overall 1D `ln Duration` spacing and rhythm-only vs. duration-only decompositions.

## Key numbers

| Check | `n` clans | `rho(K, mean_NND)` (`p2`) | `rho(K, mean_Spread)` (`p2`) | `rho(K, Spread_rhythm_only)` (`p2`) |
| --- | ---: | --- | --- | --- |
| **Primary (`N = 500`, `min = 5`)** | 7 | `-0.2857` (`0.5560`) | **`+0.7857` (`0.0480`)** | `+0.8214` (`0.0341`) |
| Rarefaction `N = 300`, `min = 5` | 7 | `+0.2143` (`0.6615`) | `+0.8571` (`0.0238`) | `+0.6429` (`0.1389`) |
| Stricter type count `N = 500`, `min = 10` | 7 | `+0.0000` (`1.0000`) | `+0.7143` (`0.0881`) | `+0.6786` (`0.1095`) |
| Full sample (unrarefied), `min = 5` | 7 | `+0.0721` (`0.8873`) | `+0.8829` (`0.0151`) | `+0.6667` (`0.1198`) |
| Post-1993 (`year >= 1994`, `PO` has 0 rows) | 6 | `+0.0857` (`0.9194`) | `+0.7714` (`0.1028`) | `+0.8286` (`0.0583`) |
| Fine-grid timing (non-10ms), `min = 5` | 7 | `-0.1429` (`0.7825`) | `+0.7143` (`0.0881`) | `+0.8571` (`0.0238`) |

## Mechanism & caveats

- **Rhythm-shape expansion drives the signal:** Within click counts, normalized rhythm-shape spread tracks repertoire size most strongly (`rho = +0.8214`, `p = 0.0341`). Larger rarefied repertoires (`SH` `K = 29.14`, `RI` `26.70`, `FP` `24.36`) have much wider rhythm-shape spread (`0.0999`, `0.1128`, `0.1300`) than smaller repertoires (`REG` `K = 16.80`, spread `0.0168`; `PO` `K = 16.58`, spread `0.0567`). By contrast, overall 1D `ln Duration` spacing across all click counts shows no monotonic trend (`NND_dur_overall rho = -0.3214`, `p = 0.4976`; `Spread_dur_overall rho = +0.0357`, `p = 0.9635`).
- **Small-$N$ boundary sensitivity:** With only $n = 7$ clans, `p = 0.0480` sits right at the `0.05` threshold; a single rank swap in `min_type_n = 10` (`rho = +0.7143`, `p = 0.0881`) or `fine_grid_min5` (`rho = +0.7143`, `p = 0.0881`) crosses `p = 0.05`, though all `6/6` or `7/7` LOCO subsets remain positive in every specification.
- **Exploratory & clan-label caveat ([T-2419](clan-name-leak.md)):** Because `S02` clan labels come from repertoire-level coda clustering, this result is exploratory and needs out-of-Pacific replication or independent social-unit clan labels to confirm biological generality.
