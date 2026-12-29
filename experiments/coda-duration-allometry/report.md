# Coda Duration vs. Click-Count Allometry Across Five Multi-Ocean Catalogues

- **Verdict:** `SUBLINEAR_COMPRESSION` -> [`theories/current/coda-duration-allometry.md`](../../theories/current/coda-duration-allometry.md)
- **Frozen plan:** [`plan.md`](plan.md) (`cd96102380`)
- **Framing:** Exploratory cross-catalogue reanalysis of five familiar public catalogues (`S02`, `S782M`, `S01`, `S03`, `S19A`). No discovery row or progress bar is changed.

## 1. Executive Summary

Across **12 non-overlapping cohorts** (31,386 deduplicated `4..10`-click codas across 425 cohort-dates, 360 effective within-date variance dates), coda duration scales **sub-linearly** with click count `ln(Duration) ~ alpha * ln(n - 1)`:

- **12-cohort DerSimonian-Laird random-effects rollup:** `alpha_RE = 0.5059` (`delta_RE = alpha_RE - 1.0 = -0.4941`, 95% Wald CI `[-0.7256, -0.2626]`, `SE = 0.1181`, `z = -4.1831`, `p = 2.876e-05`).
- **Cross-cohort heterogeneity:** `Q = 577.01` (`df = 11`), `I^2 = 98.1%`, `tau^2 = 0.1600`.
- **Cohort consistency:** **10/12** cohorts have `alpha < 1.0` (**9/12** significant at `p_flip < 0.05`); **2/12** have `alpha > 1.0` (`S02_REG` isometric `1.0481`, `p = 0.2795`; `S782M_HEL` super-linear `1.4272`, `p = 4.000e-04`).
- **Leave-one-cohort-out (LOCO):** `alpha_RE` stays in `[0.4222, 0.5730]` (`delta_RE` in `[-0.5778, -0.4270]`, all 12 omissions negative).
- **7-clan Pacific (`S02`) RE rollup:** `alpha_RE = 0.6018` (`delta_RE = -0.3982`, 95% CI `[-0.6583, -0.1381]`, `p = 0.0027`, `I^2 = 98.3%`).
- **Separate `S19A_FOCAL` DTAG validation (Assayag et al. 2026 / DSWP):** `n = 1,200` across `13` effective dates gives `alpha = -0.3409` (`delta = -1.3409`, 95% bootstrap CI `[-0.7651, +0.0671]`, exact sign-flip `p = 7.324e-04`).

## 2. Pinned Inputs, Hygiene, and Deduplication

| Source | File | SHA-256 | Raw -> Kept (`4..10` clicks) | Key Hygiene / Dedup Counts |
| --- | --- | --- | --- | --- |
| `S02` | `pacific_coda_data.csv` | `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf` | 24,237 -> 18,806 | non-7-clan=682, bad_date=36, missing_id=726, n_range=3,840, bad_ici=47, exact_dup=100 |
| `S782M` | `data_MedSpermWhales_AnalysedCodas.csv` | `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71` | 5,291 -> 4,451 | contam=412, n_range=412, bad_ici=1, exact_dup=15 |
| `S01` | `DominicaCodas.csv` | `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` | 8,719 -> 7,598 | coda_pairs_second=445, noise_unclass=582, n_range=80, bad_ici=12, exact_dup=2 |
| `S03` | `codasp.galapagos.20260423.csv` | `7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d` | 687 -> 531 | bad_ici=11, n_range=145 |
| `S19A` | `dswp-2014-2016-retagged-maor-2025.csv` | `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` | 3,933 -> 1,200 | canonical_iso_dates=14, nonfocal=2,510, sw106a_post30625=25, n_range=66, bad_ici=11, coda_pairs_second=121; drop_both_dual=1,219 (51 dual pairs) |

## 3. Primary 12-Cohort Results (`ln(Duration) ~ alpha * ln(n - 1)`)

| Cohort | Basin / Group | Codas | Dates (Eff) | `alpha` | `delta = alpha - 1` | 95% Boot CI (`alpha`) | `p_flip` (Mode) | LODO `alpha` Range | RE Wt | Class |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- | ---: | --- |
| `S02_FP` | Pacific (`S02`) `FP` | 2,182 | 27 (26) | +0.9788 | -0.0212 | [+0.7038, +1.2459] | 0.8848 (sampled) | [+0.9060, +1.0473] | 7.80% | Isometric / NS |
| `S02_PALI` | Pacific (`S02`) `PALI` | 1,946 | 15 (15) | +0.0596 | -0.9404 | [-0.0286, +0.1271] | 6.104e-05 (exact) | [+0.0323, +0.0855] | 8.63% | Sub-linear |
| `S02_PO` | Pacific (`S02`) `PO` | 1,973 | 15 (15) | +0.3178 | -0.6822 | [+0.2440, +0.3845] | 6.104e-05 (exact) | [+0.3035, +0.3300] | 8.66% | Sub-linear |
| `S02_REG` | Pacific (`S02`) `REG` | 8,037 | 50 (50) | +1.0481 | +0.0481 | [+0.9604, +1.1286] | 0.2795 (sampled) | [+1.0342, +1.0763] | 8.62% | Isometric / NS |
| `S02_RI` | Pacific (`S02`) `RI` | 1,484 | 19 (19) | +0.6159 | -0.3841 | [+0.4311, +0.8469] | 0.0123 (sampled) | [+0.5407, +0.6661] | 8.15% | Sub-linear |
| `S02_SH` | Pacific (`S02`) `SH` | 2,449 | 51 (50) | +0.6358 | -0.3642 | [+0.5309, +0.7302] | 9.999e-05 (sampled) | [+0.6057, +0.6547] | 8.59% | Sub-linear |
| `S02_SI` | Pacific (`S02`) `SI` | 735 | 16 (16) | +0.6072 | -0.3928 | [+0.5396, +0.6572] | 6.104e-05 (exact) | [+0.5949, +0.6242] | 8.67% | Sub-linear |
| `S782M_BAL` | Mediterranean (`S782M`) `BAL` | 2,256 | 71 (26) | -0.2775 | -1.2775 | [-0.5251, +0.0138] | 9.999e-05 (sampled) | [-0.3581, -0.2115] | 7.87% | Sub-linear |
| `S782M_HEL` | Mediterranean (`S782M`) `HEL` | 2,195 | 41 (40) | +1.4272 | +0.4272 | [+1.2767, +1.5464] | 4.000e-04 (sampled) | [+1.4002, +1.4525] | 8.45% | Super-linear |
| `S01_EC1` | Caribbean (`S01`) `EC1` | 6,749 | 91 (74) | -0.1619 | -1.1619 | [-0.4130, +0.0993] | 9.999e-05 (sampled) | [-0.2317, -0.1129] | 7.88% | Sub-linear |
| `S01_EC2` | Caribbean (`S01`) `EC2` | 849 | 6 (6) | +0.3014 | -0.6986 | [+0.1660, +0.4827] | 0.0312 (exact) | [+0.2650, +0.3901] | 8.34% | Sub-linear |
| `S03_GAL2023` | Galápagos (`S03`) `GAL2023` | 531 | 23 (23) | +0.4553 | -0.5447 | [+0.3028, +0.6376] | 2.000e-04 (sampled) | [+0.4215, +0.4971] | 8.34% | Sub-linear |

**12-Cohort DerSimonian-Laird RE Summary:** `alpha_RE = 0.5059` (`delta_RE = -0.4941`), 95% CI for `alpha`: `[+0.2744, +0.7374]` (for `delta`: `[-0.7256, -0.2626]`), `SE_RE = 0.1181`, `z = -4.1831`, `p_RE = 2.876e-05`, `Q = 577.01` (`df = 11`), `I^2 = 98.1%`, `tau^2 = 0.1600`.

### Click-Count Distribution and Within-Date Diagnostics

| Cohort | `n=4` | `n=5` | `n=6` | `n=7` | `n=8` | `n=9` | `n=10` | Eq-Date Mean `alpha` | Frac Dates `< 1.0` | Within-Date `R^2` | Top-`w` Date (Share) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S02_FP` | 561 | 543 | 801 | 192 | 48 | 18 | 19 | +0.8886 | 53.8% | 0.3365 | `1992-10-22` (10.8%) |
| `S02_PALI` | 679 | 312 | 135 | 377 | 189 | 169 | 85 | +0.0402 | 100.0% | 0.0070 | `2013-02-15` (19.8%) |
| `S02_PO` | 234 | 605 | 470 | 276 | 279 | 74 | 35 | +0.3043 | 100.0% | 0.0956 | `1987-04-16` (28.6%) |
| `S02_REG` | 168 | 4,383 | 875 | 927 | 1,136 | 375 | 173 | +1.0647 | 34.0% | 0.4607 | `1991-04-05` (6.1%) |
| `S02_RI` | 521 | 286 | 239 | 184 | 137 | 89 | 28 | +0.7911 | 73.7% | 0.1961 | `2007-05-26` (14.8%) |
| `S02_SH` | 857 | 580 | 351 | 293 | 159 | 134 | 75 | +0.6416 | 78.0% | 0.2349 | `2000-10-03` (12.1%) |
| `S02_SI` | 275 | 136 | 193 | 48 | 34 | 27 | 22 | +0.5803 | 93.8% | 0.3808 | `1999-03-15` (20.6%) |
| `S782M_BAL` | 2,080 | 114 | 50 | 7 | 2 | 0 | 3 | -0.4441 | 100.0% | 0.0139 | `2004-07-31` (25.0%) |
| `S782M_HEL` | 1,215 | 422 | 223 | 164 | 114 | 39 | 18 | +1.2741 | 27.5% | 0.5062 | `2009-07-15` (8.9%) |
| `S01_EC1` | 724 | 5,074 | 182 | 336 | 228 | 147 | 58 | -0.1832 | 89.2% | 0.0051 | `2015-03-02` (10.8%) |
| `S01_EC2` | 40 | 638 | 70 | 35 | 19 | 25 | 22 | +0.3327 | 100.0% | 0.0735 | `2012-06-03` (33.0%) |
| `S03_GAL2023` | 175 | 176 | 74 | 48 | 27 | 24 | 7 | +0.4786 | 87.0% | 0.1238 | `2023-04-13` (11.3%) |

## 4. Separate `S19A_FOCAL` DTAG Validation (Assayag et al. 2026 / DSWP)

Because `S19A` shares Dominica 2014–2016 deployments with `S01`, `S19A_FOCAL` is excluded from the 12-cohort meta-analysis and reported independently.

| Variant | Codas | Dates (Eff) | `alpha` | `delta` | 95% Boot CI (`alpha`) | `p_flip` (Exact Flips) | LODO `alpha` Range |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| `S19A_FOCAL` | 1,200 | 13 (13) | -0.3409 | -1.3409 | [-0.7651, +0.0671] | 7.324e-04 (8192) | [-0.5222, -0.2074] |
| `S19A_FOCAL_DROP_BOTH_DUAL` | 1,219 | 13 (12) | -0.3779 | -1.3779 | [-0.8485, +0.0946] | 0.0015 (4096) | [-0.5579, -0.2562] |
| `S19A_FOCAL_DROP_ALL_PAIRED` | 1,001 | 13 (11) | -0.3019 | -1.3019 | [-0.7339, +0.1627] | 0.0078 (2048) | [-0.4972, -0.1406] |

## 5. Pre-Registered Sensitivity Analyses

| Sensitivity | `S02` 7-Clan RE `alpha_RE` (`delta_RE`) | `S02` 7-Clan `p_RE` | 12-Cohort RE `alpha_RE` (`delta_RE`) | 12-Cohort 95% CI (`delta`) | 12-Cohort `p_RE` | 12-Cohort `I^2` |
| --- | --- | ---: | --- | --- | ---: | ---: |
| Baseline (primary 12) | 0.6018 (-0.3982) | 0.0027 | 0.5059 (-0.4941) | [-0.7256, -0.2626] | 2.876e-05 | 98.1% |
| `S02_fine_grid` | 0.5873 (-0.4127) | 0.0020 | 0.4971 (-0.5029) | [-0.7361, -0.2697] | 2.378e-05 | 98.1% |
| `S02_post1993` (`k=6`/`11`) | 0.5786 (-0.4214) | 0.0012 | 0.4851 (-0.5149) | [-0.7680, -0.2618] | 6.680e-05 | 97.4% |
| `S02_REG_omit_2000_04_09` | 0.6073 (-0.3927) | 0.0065 | 0.5081 (-0.4919) | [-0.7335, -0.2503] | 6.609e-05 | 98.4% |
| `S02_numeric_coda_number` | 0.6067 (-0.3933) | 0.0030 | 0.5091 (-0.4909) | [-0.7157, -0.2660] | 1.875e-05 | 98.4% |
| `S782M_t3340_dedup` | — | — | 0.5061 (-0.4939) | [-0.7253, -0.2625] | 2.878e-05 | 98.1% |

Omitting `2000-04-09` from `S02_REG` changes `S02_REG` from `1.0481` (8,037 codas, 50 eff dates) to `1.0763` (6,082 codas, 49 eff dates, `p_flip = 0.0392`). Under `S02_post1993`, `S02_PO` has `0` codas (`UNDERPOWERED`), leaving `k = 6` Pacific clans and `k = 11` cross-ocean cohorts.

## 6. Leave-One-Cohort-Out (LOCO) Meta-Analysis

| Omitted Cohort | Remaining `k` | `alpha_RE` | `delta_RE` | `p_RE` | `I^2` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `S02_FP` | 11 | 0.4659 | -0.5341 | 1.418e-05 | 98.2% |
| `S02_PALI` | 11 | 0.5492 | -0.4508 | 9.176e-05 | 97.6% |
| `S02_PO` | 11 | 0.5228 | -0.4772 | 3.544e-04 | 98.1% |
| `S02_REG` | 11 | 0.4554 | -0.5446 | 1.727e-06 | 97.6% |
| `S02_RI` | 11 | 0.4960 | -0.5040 | 5.557e-05 | 98.3% |
| `S02_SH` | 11 | 0.4932 | -0.5068 | 1.083e-04 | 98.3% |
| `S02_SI` | 11 | 0.4950 | -0.5050 | 3.927e-04 | 98.2% |
| `S782M_BAL` | 11 | 0.5730 | -0.4270 | 3.773e-04 | 98.1% |
| `S782M_HEL` | 11 | 0.4222 | -0.5778 | 9.554e-08 | 97.6% |
| `S01_EC1` | 11 | 0.5631 | -0.4369 | 3.131e-04 | 98.2% |
| `S01_EC2` | 11 | 0.5244 | -0.4756 | 1.470e-04 | 98.2% |
| `S03_GAL2023` | 11 | 0.5103 | -0.4897 | 1.019e-04 | 98.3% |

## 7. Pre-Registered Verdict Checklist

| Criterion | Passed |
| --- | --- |
| `cohort_majority_neg` | `True` |
| `loco_all_negative` | `True` |
| `re_negative_ci_excl_0` | `True` |
| `s02_fine_grid_negative` | `True` |
| `s02_post1993_negative` | `True` |
| `s02_reg_omit_2000_04_09_negative` | `True` |

**Final pre-registered verdict:** `SUBLINEAR_COMPRESSION` -> [`theories/current/coda-duration-allometry.md`](../../theories/current/coda-duration-allometry.md).

## 8. Replay & Independent Verification

```sh
python3 -I experiments/coda-duration-allometry/score.py --self-test
python3 -I experiments/coda-duration-allometry/score.py
python3 -I experiments/coda-duration-allometry/check.py
python3 -I experiments/coda-duration-allometry/render_docs.py --check
```
