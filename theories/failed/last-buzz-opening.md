# T-2813 · Fixed 15 Hz buzz opening fails to replicate T-2660 off other oceans — while pre-15 Hz lead-in carries the last-buzz excess

**Verdict: `FAIL` (frozen primary test on `S429C` non-Dominica clean baseline tags; zero overlap with `S590Z` Dominica).** Directly executing the decisive replication specified in [T-2660](../current/last-tactic.md) §Next, we fixed buzz onset objectively at the **first three consecutive gaps faster than `15 Hz` (`< 1/15 s`)** on raw click times across two ocean cohorts independent of Zaffina et al. (2026). Neither cohort confirms a last-buzz-specific slower `15 Hz` opening:

- **Cohort 1 (Primary, `S429C` non-Dominica clean baseline tags, `24` tags, `186` dives, `2,266` buzzes, `122` `LAST` buzzes, pre+post vertical velocity):** **`open_gap_15` = `+1.69 pts [−2.21, +6.01]`** (`loo = +0.39`, `13/24` tags positive, one-sided `p = 0.331`; continuous log `−1.13% [−5.50%, +3.53%]`, `p = 0.679`). The `95% CI` upper bound (`+6.01 pts`) squarely rules out `T-2660`'s `+11.2 pt` Dominica build-up magnitude. Post-`15 Hz` build-up (`ramp_15_s`: `+0.74 pts, p = 0.399`) and duration (`dur_15_s`: `−0.80 pts, p = 0.425`) are likewise null.
- **Cohort 2 (Secondary, `S101B` + `S243C` Northern Norway males, `28` tags, `609` dives, `3,130` buzzes, `591` `LAST` buzzes, enhanced motion without post-buzz search clicks):** `open_gap_15` is strongly positive on the **last** buzz (`+11.93 pts [+7.22, +16.68]`, `p = 0.00044`, `18/28` tags; continuous log `+6.19%`), **but fails the penultimate-buzz placebo (`left == 1`: `+9.27 pts [+4.18, +14.19]`, `p = 0.00109`, `20/27` tags; continuous log `+3.76%`).** On Northern Norway males, opening slows across the end of the dive as a whole rather than uniquely on the last buzz.
- **Unexpected, consistent secondary pattern in *both* cohorts — pre-`15 Hz` lead-in (`leadin_15_s`):** The slow approach clicks *before* reaching `15 Hz` (inside the `< 0.2785 s` buzz cut) are **strongly longer on `LAST` buzzes only** in **both** cohorts, while remaining null on the penultimate buzz:
  - Cohort 1 (`S429C` non-Dominica): **`LAST +19.19 pts [+9.11, +29.21]`** (`loo = +17.62`, `18/24`, `p = 0.00082`) vs **penult `+3.96 pts [−7.32, +12.82]`** (`p = 0.203`).
  - Cohort 2 (`S101B`+`S243C` Norway): **`LAST +8.30 pts [+4.25, +12.12]`** (`loo = +7.33`, `19/28`, `p = 0.00099`) vs **penult `+0.24 pts [−4.73, +5.27]`** (`p = 0.553`).

![Forest plot comparing fixed 15 Hz buzz opening, post-15 Hz build-up, and pre-15 Hz lead-in across both cohorts](../../experiments/last-buzz-opening/results.png)

2026-12-25 · frozen plan pushed before download (`d9dd080c9`) · @QuiltyVal · [#2813](https://github.com/DenisSergeevitch/whales2human/pull/2813) · [Plan](../../experiments/last-buzz-opening/plan.md) · [Results JSON](../../experiments/last-buzz-opening/results.json) · parents [T-2660](../current/last-tactic.md), [T-1176](last-buzz.md)

*Scope note:* Feeding buzzes are echolocation prey-pursuit signals and the outcome is the caller's own end of foraging in a dive (no listener tested). `README.md` discovery table and `assets/progress.json` are unchanged.

## 1. Frozen design and encounter audit

- **Zero overlap with `S590Z` (Dominica 2014–2018 and CETI 2024):** Cohort 1 restricts `S429C` `ListOfTagsUsed.txt` strictly to `location != "Dominica"` (`86` clean unexposed tags; excludes all sonar-exposed and Dominica tags). Cohort 2 uses all `28` Northern Norway male tags from `S101B` + `S243C` (Isojunno & Miller 2018).
- **Disclosed overlap *between* Cohort 1's Norway subset and Cohort 2:** `7` of the `9` `S429C` Norway tags (`sw05_196a`, `sw09_153a`, `sw10_147a`, `sw10_149a`, `sw10_150a`, `sw16_131a`, `sw16_134a`) also appear in `S101B`+`S243C` (`21` of `28` Cohort 2 tags are disjoint; `sw19_253b` and `sw19_259a` are unique to `S429C`). This makes the contrast between Cohort 1 Norway (`−7.37 pts`, with post-buzz search-click vertical velocity) and Cohort 2 (`+11.93 pts`, without post-buzz search-click vertical velocity, failing penultimate placebo) especially diagnostic.
- **Minor implementation note after freeze (before scoring):** `clall.txt` contains `'NA'` entries in depth column `z`; both `score.py` and `check.py` skip rows with non-finite/`NA` `t` or `z` before sorting and dive segmentation. No statistical threshold or covariate rule was altered.
- **Statistical model:** Exact `T-2660` score test (tag one-hot + standardized covariates, Newton-Raphson logistic regression with `ridge = 1e-6 * N`, WLS residualization of `LAST` on `A`, exact `2^K` sign-flip `p` for `K <= 22` or `100,000` MC flips otherwise, `10,000`-draw tag-cluster bootstrap 95% CI).

## 2. Cohort 1 results: `S429C` non-Dominica (`24` tags, `122` `LAST` buzzes)

Of `86` non-Dominica clean baseline tags in `clall.txt`, `64` had any `>= 20`-click `< 0.2785 s` run at `>= 100 m` depth (`641` foraging dives, `3,347` runs, `22` silent-terminal buzzes excluded from pre+post motion), and `41` tags had `>= 10` runs. Raw counts by region: Azores `28` tags (`944` buzzes, `157` last), Norway `9` (`1,178`, `82`), Mediterranean `8` (`771`, `47`), Kaikoura `5` (`308`, `20`), GoM `12` (`143`, `50`), Delaware `2` (`3`, `3`). After `15 Hz` onset and finite pre+post vertical velocity, `24` tags (`186` dives, `2,266` buzzes, `122` `LAST`) qualified (`GoM` and `Delaware` dropped to `0` tags).

| Test / control (Cohort 1) | Tags | Target | Obs / Exp | Excess [95% CI] (pts) | LOO min | Pos tags | `p` (1-sided) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`open_gap_15` · LAST (P1, pre+post)** | **24** | **122** | 75 / 72.94 | **`+1.69 [−2.21, +6.01]`** | `+0.39` | 13 / 24 | **0.331** |
| `open_gap_15` · LAST (pre-only) | 25 | 165 | 101 / 100.68 | `+0.20 [−4.60, +5.62]` | `−1.43` | 13 / 25 | 0.494 |
| `open_gap_15` · LAST (pre+post+`vz_inside`) | 24 | 122 | 75 / 73.25 | `+1.43 [−2.40, +5.71]` | `+0.16` | 11 / 24 | 0.358 |
| `open_gap_15` · LAST (clean dives) | 23 | 110 | 69 / 66.28 | `+2.48 [−1.72, +7.37]` | `+1.14` | 14 / 23 | 0.244 |
| `open_gap_15` · LAST (multi-buzz dives) | 24 | 115 | 71 / 67.25 | `+3.26 [−0.14, +7.67]` | `+1.94` | 15 / 24 | 0.172 |
| `open_gap_15` · LAST (20 date clusters) | 24 | 122 | 75 / 72.94 | `+1.69 [−1.90, +4.59]` | `+0.39` | 11 / 20 | 0.288 |
| **`open_gap_15` · PENULT (placebo)** | **23** | **148** | 85 / 85.72 | **`−0.49 [−6.39, +6.20]`** | `−3.04` | 11 / 23 | 0.537 |
| `ramp_15_s` · LAST (post-`15 Hz`, pre+post) | 24 | 122 | 67 / 66.10 | `+0.74 [−5.32, +7.06]` | `−1.10` | 11 / 24 | 0.399 |
| `ramp_15_s` · PENULT (placebo) | 23 | 148 | 79 / 82.05 | `−2.06 [−6.93, +2.44]` | `−3.02` | 10 / 23 | 0.727 |
| `dur_15_s` · LAST (post-`15 Hz`, pre+post) | 24 | 122 | 68 / 68.98 | `−0.80 [−8.10, +6.76]` | `−2.61` | 10 / 24 | 0.425 |
| `dur_cut_s` · LAST (`0.2785 s` cut) | 41 | 255 | 130 / 144.20 | `−5.57 [−12.01, +1.19]` | `−6.80` | 19 / 41 | 0.932 |
| `open_gap_cut` · LAST (`0.2785 s` cut) | 41 | 255 | 164 / 147.10 | `+6.63 [+0.53, +12.42]` | `+5.29` | 26 / 41 | 0.020 |
| **`leadin_15_s` · LAST (pre-`15 Hz`, pre+post)** | **24** | **122** | 79 / 55.58 | **`+19.19 [+9.11, +29.21]`** | **`+17.62`** | **18 / 24** | **0.00082** |
| **`leadin_15_s` · PENULT (placebo)** | **23** | **148** | 76 / 70.13 | **`+3.96 [−7.32, +12.82]`** | `+1.95` | 15 / 23 | 0.203 |
| `open_gap_10` · LAST (`10 Hz` sensitivity) | 28 | 140 | 91 / 78.43 | `+8.98 [−0.55, +18.11]` | `+7.18` | 19 / 28 | 0.0060 |
| `open_gap_20` · LAST (`20 Hz` sensitivity) | 23 | 112 | 76 / 67.88 | `+7.25 [−0.35, +13.91]` | `+5.29` | 11 / 23 | 0.107 |

Continuous log check for `open_gap_15` (`P1`): pre+post `−1.13% [−5.50%, +3.53%]` (`p_one = 0.679`, `12/24` pos); pre-only `−2.66% [−6.48%, +1.45%]` (`p_one = 0.872`); penultimate `+1.58% [−5.49%, +8.49%]` (`p_one = 0.335`).

### Regional breakdown (`open_gap_15`, Cohort 1 `S429C`)

| Region | Tags | Dives | `LAST` | Pre+post excess [95% CI] | Pos tags | `p` (1-sided) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Azores | 7 | 56 | 40 | `−2.21 [−12.51, +6.25]` | 2 / 7 | 0.734 |
| Norway *(7/9 overlap Cohort 2)* | 9 | 75 | 47 | `−7.37 [−19.55, +3.05]` | 2 / 9 | 0.846 |
| Kaikoura | 2 | 10 | 3 | `−9.04 [−45.85, +64.58]` | 1 / 2 | 0.750 |
| Mediterranean | 6 | 45 | 32 | `+20.98 [+1.89, +44.46]` | 5 / 6 | 0.047 |

*(Descriptive note: Norway pre-only is `−10.36 pts [−18.52, −4.45]`, two-sided `p = 0.0078`, `1/9` positive — opposite to `T-2660`! Mediterranean leans positive on 6 tags / 32 last buzzes and merits a fresh independent check.)*

## 3. Cohort 2 results: Northern Norway males (`S101B` + `S243C`, `28` tags, `591` `LAST` buzzes)

Of `3,711` valid audited `btab` buzzes across `28` tags (`C_table_*.mat`), `3,693` matched a dive, `3,674` matched a `< 0.2785 s` click run (`>= 20` clicks), and `3,145` had finite `ltab` first-half and second-half vertical velocity (`vz_h1`, `vz_h2`). **Crucial caveat:** `S101B` `ltab` stops at the end of the buzz — it provides *within-buzz* `vz_h1`/`vz_h2`, not post-buzz search-click vertical velocity.

| Test / control (Cohort 2, Norway) | Tags | Target | Obs / Exp | Excess [95% CI] (pts) | LOO min | Pos tags | `p` (1-sided) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `open_gap_15` · LAST (enhanced 11) | 28 | 591 | 338 / 267.47 | **`+11.93 [+7.22, +16.68]`** | `+10.80` | 18 / 28 | 0.00044 |
| `open_gap_15` · LAST (core 7) | 28 | 702 | 403 / 314.92 | `+12.55 [+8.05, +17.11]` | `+11.27` | 21 / 28 | 0.00010 |
| `open_gap_15` · LAST (clean dives) | 28 | 567 | 325 / 256.09 | `+12.15 [+7.31, +16.94]` | `+11.11` | 19 / 28 | 0.00056 |
| `open_gap_15` · LAST (multi-buzz) | 28 | 432 | 227 / 191.03 | `+8.33 [+3.78, +12.87]` | `+7.40` | 18 / 28 | 0.0127 |
| `open_gap_15` · LAST (23 date clusters) | 28 | 591 | 338 / 267.47 | `+11.93 [+7.43, +16.62]` | `+10.80` | 15 / 23 | 0.00165 |
| **`open_gap_15` · PENULT (placebo)** | **27** | **427** | 222 / 182.40 | **`+9.27 [+4.18, +14.19]`** | **`+8.09`** | **20 / 27** | **0.00109** |
| `ramp_15_s` · LAST (post-`15 Hz`) | 28 | 591 | 428 / 383.82 | `+7.48 [+4.20, +11.00]` | `+6.73` | 20 / 28 | 0.00019 |
| `ramp_15_s` · PENULT (placebo) | 27 | 427 | 303 / 285.11 | `+4.19 [−0.17, +8.35]` | `+3.45` | 19 / 27 | 0.0337 |
| `dur_15_s` · LAST (post-`15 Hz`) | 28 | 591 | 401 / 387.36 | `+2.31 [−1.23, +6.00]` | `+1.56` | 19 / 28 | 0.113 |
| `btab_duration` · LAST (audited) | 28 | 592 | 397 / 386.23 | `+1.82 [−1.29, +4.84]` | `+1.26` | 19 / 28 | 0.070 |
| `btab_rmax` slower · LAST | 28 | 592 | 169 / 164.38 | `+0.78 [−4.07, +6.29]` | `−1.26` | 12 / 28 | 0.515 |
| `open_gap_cut` · LAST (`0.2785 s` cut) | 28 | 591 | 289 / 250.55 | `+6.51 [+1.76, +11.12]` | `+5.45` | 15 / 28 | 0.0070 |
| **`leadin_15_s` · LAST (pre-`15 Hz`)** | **28** | **591** | 304 / 254.93 | **`+8.30 [+4.25, +12.12]`** | **`+7.33`** | **19 / 28** | **0.00099** |
| **`leadin_15_s` · PENULT (placebo)** | **27** | **427** | 187 / 185.98 | **`+0.24 [−4.73, +5.27]`** | `−1.16` | 12 / 27 | 0.553 |
| `open_gap_10` · LAST (`10 Hz`) | 28 | 591 | 312 / 269.14 | `+7.25 [+2.22, +12.11]` | `+5.77` | 20 / 28 | 0.0133 |
| `open_gap_20` · LAST (`20 Hz`) | 28 | 590 | 344 / 261.30 | `+14.02 [+8.75, +19.12]` | `+13.10` | 24 / 28 | 0.00002 |

Continuous log check for Norway `open_gap_15`: `LAST +6.19% [+2.68%, +10.35%]` (`p_one = 0.00074`, `21/28` pos) vs **`PENULT +3.76% [+1.10%, +6.39%]`** (`p_one = 0.0058`, `17/27` pos).

## 4. What this means for `T-2660`

1. **The `15 Hz`-onset opening test fails in both oceans — for distinct pre-registered reasons:** On `S429C` non-Dominica (`P1`, primary), `open_gap_15` is null (`+1.69 pts [−2.21, +6.01]`, `p = 0.331`), ruling out `+11.2 pts`. On Norway `S101B`+`S243C`, `open_gap_15` slows nearly as much on the **penultimate** buzz (`+9.27 pts, p = 0.00109`) as on the last (`+11.93 pts`), failing the dive-end-drift placebo.
2. **Where the real terminal-buzz difference actually sits (`leadin_15_s`):** Across both independent oceans — mirroring `T-2660`'s own post-score `review.py` finding off Dominica (`+8.3 pts` before `15 Hz` vs `+3.8 pts` after) — the **pre-`15 Hz` lead-in duration inside the `< 0.2785 s` cut** is **specifically longer on the last buzz only** (`C1: +19.19 pts, p = 0.00082` vs penult `+3.96 pts, p = 0.203`; `C2: +8.30 pts, p = 0.00099` vs penult `+0.24 pts, p = 0.553`). Whether that reflects a slower approach to the final prey capture, prey-type change, or reduced hunting urgency (a gradual search→buzz transition before crossing `15 Hz`) is an intriguing, testable Stage 2/3 lead — **not** an artifact of a single detector!

## 5. Limitations and next decisive test

- `S429C` non-Dominica pools heterogeneous regions (Azores `−2.21`, Norway `−7.37`, Kaikoura `−9.04`, Mediterranean `+20.98`) and drops `22` silent-terminal buzzes from the pre+post model (matching `T-2660`'s limitation).
- `S101B` `ltab` lacks post-buzz search-click vertical velocity, so unmeasured ascent acceleration during/after the last buzzes remains possible on Norway.
- `open_gap_10` (`+8.98 pts, p = 0.006`) and `open_gap_20` (`+7.25 pts, p = 0.107`) in Cohort 1 are positive though their CIs cross zero — sensitivity to the exact onset cutoff should be kept in view.
- **Next decisive test:** Pre-register `leadin_15_s` (time from last `< 0.2785 s` regular-click entry to first 3 consecutive `< 1/15 s` gaps) directly on fresh high-resolution tags with continuous post-buzz pressure (e.g., new CETI/DSWP seasons or Mediterranean tags beyond the 6 here) to verify whether a slower search-to-buzz transition uniquely marks final dives beyond ascent kinematics.

## 6. Verification & replay

- **Self-tests (`score.py --self-test`, run prior to downloading any data):**
  - Ascent-confound trap: pre-only `+54.21 pts (p=0.0000)` → pre+post `+1.35 pts (p=0.1180)`
  - Detector-cut trap: `open_gap_15 −4.12 pts (p=0.6473)` vs `leadin_15_s +56.08 pts (p=0.0000)`
  - Planted true signal: last `+51.93 pts (p=0.00002)`, penult `−6.02 pts (p=0.8522)`
  - 200-world calibration: null FA `0.040 <= 0.05`, planted power `1.000 >= 0.85`
- **Independent pure-Python stdlib verifier (`check.py`, zero NumPy/SciPy, zero shared code):** `VERIFY: PASS (max_err=4.547e-13 < 1e-6)` across all 6 Cohort 1 and 4 Cohort 2 checked cells (all 5 archive SHA-256s + `IsojunnoMiller_2018_btab.csv` member digest verified).

```sh
# Put the 5 files from experiments/last-buzz-opening/inputs.sha256 in $D outside the repo
(cd "$D" && shasum -a 256 -c -) < experiments/last-buzz-opening/inputs.sha256
python3 -I experiments/last-buzz-opening/score.py --self-test
python3 -I experiments/last-buzz-opening/score.py --data-dir "$D" --out experiments/last-buzz-opening/results.json
python3 -I experiments/last-buzz-opening/check.py --data-dir "$D" --results experiments/last-buzz-opening/results.json
python3 -I experiments/last-buzz-opening/plot.py
```

## Credit

`S429C`: Tiago A. Marques and contributing DTAG field teams ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), supplement `f35af43`). `S101B` / `S243C`: Saana Isojunno, Patrick J. O. Miller, Mark Johnson, Peter Madsen, and the 3S field crews ([S101B](../../SOURCES.md#s101b-buzz-tables), [S243C](../../SOURCES.md#s243c-individual-buzz-clicks)). Parent hypothesis and test protocol: [T-2660](../current/last-tactic.md) (`@solucas1`).
