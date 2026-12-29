# Repertoire Concentration, Pielou Evenness & Zipf Slope Across Three Oceans (`S02`, `S782M`, `S01`): `MIXED_OR_DATE_DEPENDENT`

- **Status:** Exploratory cross-ocean reanalysis of three familiar public coda catalogues ([S02](../../SOURCES.md#s02-pacific-codas), [S782M](../../SOURCES.md#s782m-mediterranean-dialects), [S01](../../SOURCES.md#s01-dominica-dialogues)). **Does not change any discovery row or the translation progress bar; makes no listener, individual-learning, or communicative-efficiency claim.**
- **Frozen pre-registered plan:** [plan.md](plan.md) (committed at `feee7df2ec` before scoring).
- **Summary note:** [theories/failed/clan-repertoire-evenness.md](../../theories/failed/clan-repertoire-evenness.md).
- **Owner:** `@lebedevilya` with Antigravity · 2026-12-29.
- **Verdict:** **`MIXED_OR_DATE_DEPENDENT`** (filed under `theories/failed/clan-repertoire-evenness.md`).

## 1. Question & Headline Result

Across the **11 named sperm whale coda-type cohorts** spanning three oceans — Pacific (`S02`: `FP`, `PALI`, `PO`, `REG`, `RI`, `SH`, `SI`), Mediterranean (`S782M`: `BAL`, `HEL`), and Eastern Caribbean / Dominica (`S01`: `EC1`, `EC2`) — under equal-sample rarefaction (`N = 500`, `B = 200` draws; `B_boot = 1000` date-cluster bootstrap draws), we measured Pielou's evenness $J = H / \ln(K)$, Top-1 and Top-3 coda-type concentration shares, and the Zipf rank-frequency log-log slope $s$.

Across `34,560` kept codas (`38,247` raw rows), **all 11/11 cohorts** met the `N = 500` eligibility threshold:

1. **Large raw `RAREF_500` cross-cohort dispersion:** Pielou's evenness spans `0.4349` (`S01:EC2`) and `0.7359` mean up to `0.8623` (`S02:SH`), with `SD_between(J) = 0.1221` (`9.143x` rarefaction RMS SD, `4.129x` date-cluster bootstrap RMS SD, `Q_boot = 117.72`, `I^2 = 91.5%`, `p_Q = 1.47e-20`, `21/55` disjoint 95% bootstrap CI pairs). Zipf slope spans `1.165` to `1.933` (`SD_between = 0.2553`, `2.854x` bootstrap RMS SD, `I^2 = 85.7%`, `p_Q = 5.01e-11`). Top-1 share spans `10.26%` (`S02:SH`) to `73.29%` (`S01:EC2`).
2. **Why `COHORT_DIVERGENT` fails (`MIXED_OR_DATE_DEPENDENT`):** Two pre-registered robustness gates of `COHORT_DIVERGENT` failed: (a) under **1-call-per-date balancing (`DATE_BALANCED_1PER_DATE`)**, `SD_between(J) / RMS_SD_raref(J) = 1.766` (`< 2.0` required; `SD_between = 0.0800`, `mean J = 0.8805`), and within `S02` alone date-balanced `ratio_vs_raref(J)` collapses to `0.779` (`SD_between = 0.0239`, `mean J = 0.9264`); and (b) **within `S02` alone** under `RAREF_500`, `ratio_vs_boot(J) = 1.916` (`< 2.0` required, though `p_Q = 0.0002` and `I^2 = 77.6%`). Omitting `REG`'s dominant burst date `2000-04-09` (`1,961` calls, `24.2%` of `S02:REG`) raises `S02:REG` rarefied `J` from `0.7347` to `0.7702`.
3. **Richness–evenness correlation collapses when dates are balanced:** Under `RAREF_500`, cohorts with more rarefied coda types have markedly higher evenness and flatter Zipf slopes (`rho(K, J) = +0.8455`, `p_perm = 0.0016`; `rho(K, s) = -0.9636`, `p_perm = 5.00e-05`; `rho(K, Top-1) = -0.9455`, `p_perm = 1.00e-04`). Under `DATE_BALANCED_1PER_DATE`, `rho(K, J)` disappears (`+0.0636`, `p_perm = 0.8610`).

## 2. Pinned Inputs & Hygiene Counts

All inputs are read locally outside the repository and SHA-256 verified ([inputs.sha256](inputs.sha256)); zero raw rows are redistributed.

| Source | Local File (not in repo) | Verified SHA-256 | Raw rows | Dropped | Exact / pair dups dropped | Kept rows | Notes |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| [S02](../../SOURCES.md#s02-pacific-codas) | `pacific_coda_data.csv` | `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf` | 24,237 | 1,491 (clan 682, type 726, date/year 36, ICI/nclicks 47) | 725 | 22,021 | 19,242 numeric IDs, 2,779 prefixed IDs ([`known-faults.csv`](../../tools/known-faults.csv) `#1599`); 1,940 in 1992-06..1993-04 coarse window ([T-3399](../../experiments/pacific-steps/README.md)) |
| [S782M](../../SOURCES.md#s782m-mediterranean-dialects) | `data_MedSpermWhales_AnalysedCodas.csv` | `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71` | 5,291 | 413 (contam 412, ICI/nclicks 1) | 17 (`BAL` 17, `HEL` 0) | 4,861 | 3,487 with `codamax >= 0.80`; 13 second-mark `T-3340` rows ([T-3340](../../experiments/mediterranean-repeats/README.md)) |
| [S01](../../SOURCES.md#s01-dominica-dialogues) | `DominicaCodas.csv` + [`tools/coda-pairs.csv`](../../tools/coda-pairs.csv) | `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` | 8,719 | 613 (type/noise 600, ICI/nclicks 13) | 428 (426 `coda-pairs` + 2 exact) | 7,678 | 8,104 without `coda-pairs` ([T-3074](../../tools/coda-pairs.md), [T-2793](../../experiments/one-day-two-names/README.md)); `coda-pairs.csv` SHA-256 `61ef598949fd2ba1...` |
| **Total** | 3 catalogues | Verified | **38,247** | **2,517** | **1,170** | **34,560** | 11 cohorts across 3 oceans |

## 3. Primary `RAREF_500` Results (All 11 Cohorts)

Each cohort is rarefied at `N = 500` codas (`B = 200` draws without replacement) with `B_boot = 1,000` date-cluster bootstrap replicates (`ci_lo, ci_hi` = 2.5%–97.5% quantiles).

| Cohort | Ocean | `N` calls | `D` dates | `K_full` | Dominant date (calls, share) | Rarefied `K` (mean ± SD) | Rarefied `J` (mean ± raref SD) | Date-boot `J` 95% CI (SD) | Rarefied `Top-1` | Rarefied `Top-3` | Zipf `s` (mean; boot 95% CI) | Zipf `R^2` | Boot fallbacks |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | ---: | --- | ---: | ---: |
| `S02:FP` | Pacific | 2,479 | 27 | 72 | `2003-07-01` (200, 8.1%) | `54.13` ± `2.59` | `0.8260` ± `0.0110` | `[0.7808, 0.8477]` (`0.0177`) | `14.16%` | `31.11%` | `1.288`; `[1.204, 1.435]` | `0.912` | 0/1,000 |
| `S02:PALI` | Pacific | 2,045 | 15 | 64 | `2013-02-11` (348, 17.0%) | `48.97` ± `2.55` | `0.7927` ± `0.0116` | `[0.7552, 0.8171]` (`0.0158`) | `19.45%` | `38.07%` | `1.339`; `[1.233, 1.466]` | `0.936` | 0/1,000 |
| `S02:PO` | Pacific | 1,982 | 15 | 54 | `1987-04-16` (442, 22.3%) | `38.92` ± `2.40` | `0.7556` ± `0.0119` | `[0.7011, 0.7979]` (`0.0247`) | `22.20%` | `43.37%` | `1.556`; `[1.451, 1.695]` | `0.931` | 0/1,000 |
| `S02:REG` | Pacific | 8,102 | 50 | 74 | `2000-04-09` (1,961, 24.2%) | `41.59` ± `2.89` | `0.7347` ± `0.0133` | `[0.6431, 0.7899]` (`0.0395`) | `24.62%` | `48.03%` | `1.538`; `[1.458, 1.688]` | `0.948` | 0/1,000 |
| `S02:RI` | Pacific | 1,740 | 19 | 79 | `2007-05-26` (211, 12.1%) | `63.15` ± `2.69` | `0.8234` ± `0.0091` | `[0.7602, 0.8693]` (`0.0273`) | `17.92%` | `32.61%` | `1.203`; `[1.079, 1.407]` | `0.923` | 0/1,000 |
| `S02:SH` | Pacific | 4,542 | 53 | 85 | `2000-10-03` (773, 17.0%) | `64.06` ± `2.64` | `0.8623` ± `0.0090` | `[0.8180, 0.8855]` (`0.0170`) | `10.26%` | `25.55%` | `1.165`; `[1.061, 1.301]` | `0.881` | 0/1,000 |
| `S02:SI` | Pacific | 1,131 | 16 | 59 | `1999-03-15` (177, 15.6%) | `50.64` ± `2.03` | `0.7485` ± `0.0100` | `[0.7003, 0.7918]` (`0.0233`) | `18.65%` | `44.87%` | `1.386`; `[1.264, 1.539]` | `0.963` | 0/1,000 |
| `S782M:BAL` | Mediterranean | 2,562 | 71 | 22 | `2005-07-19` (278, 10.9%) | `18.80` ± `1.17` | `0.7185` ± `0.0173` | `[0.6477, 0.7888]` (`0.0362`) | `33.06%` | `60.20%` | `1.891`; `[1.635, 2.133]` | `0.895` | 0/1,000 |
| `S782M:HEL` | Mediterranean | 2,299 | 41 | 37 | `2007-08-03` (193, 8.4%) | `31.43` ± `1.69` | `0.7989` ± `0.0133` | `[0.7634, 0.8413]` (`0.0204`) | `21.57%` | `46.30%` | `1.474`; `[1.311, 1.593]` | `0.847` | 0/1,000 |
| `S01:EC1` | Caribbean | 6,829 | 91 | 24 | `2015-03-02` (1,086, 15.9%) | `21.50` ± `1.23` | `0.5994` ± `0.0192` | `[0.5304, 0.6690]` (`0.0355`) | `49.00%` | `74.17%` | `1.649`; `[1.494, 1.858]` | `0.938` | 0/1,000 |
| `S01:EC2` | Caribbean | 849 | 6 | 15 | `2012-06-03` (337, 39.7%) | `14.23` ± `0.78` | `0.4349` ± `0.0167` | `[0.3654, 0.5532]` (`0.0481`) | `73.29%` | `85.22%` | `1.933`; `[1.700, 2.319]` | `0.935` | 9/1,000 |

## 4. Cross-Cohort & Within-`S02` Heterogeneity (`RAREF_500`)

| Scope & Metric | `C` | Mean | `SD_between` | Min to Max (Range) | IQR | `RMS_SD_raref` (Ratio) | `RMS_SD_boot` (Ratio) | Cochran `Q_boot` | `I^2` | `p_Q` | Disjoint CI pairs |
| --- | ---: | ---: | ---: | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| All 11 cohorts · `K` (richness) | 11 | `40.68` | `17.42` | `14.23` to `64.06` (`49.83`) | `25.92` | `2.18` (`8.011x`) | `3.04` (`5.739x`) | `449.63` (df=10) | `97.8%` | `2.50e-90` | 37/55 (67.3%) |
| All 11 cohorts · `J` (evenness) | 11 | `0.7359` | `0.1221` | `0.4349` to `0.8623` (`0.4274`) | `0.0845` | `0.0134` (`9.143x`) | `0.0296` (`4.129x`) | `117.72` (df=10) | `91.5%` | `1.47e-20` | 21/55 (38.2%) |
| All 11 cohorts · `Top-1` share | 11 | `0.2765` | `0.1836` | `0.1026` to `0.7329` (`0.6303`) | `0.1055` | `0.0159` (`11.558x`) | `0.0411` (`4.470x`) | `232.54` (df=10) | `95.7%` | `2.52e-44` | 19/55 (34.5%) |
| All 11 cohorts · `Top-3` share | 11 | `0.4814` | `0.1838` | `0.2555` to `0.8522` (`0.5966`) | `0.1878` | `0.0177` (`10.364x`) | `0.0405` (`4.540x`) | `461.48` (df=10) | `97.8%` | `7.44e-93` | 29/55 (52.7%) |
| All 11 cohorts · Zipf `s` | 11 | `1.4929` | `0.2553` | `1.1655` to `1.9328` (`0.7673`) | `0.2892` | `0.0569` (`4.483x`) | `0.0895` (`2.854x`) | `69.73` (df=10) | `85.7%` | `5.01e-11` | 25/55 (45.5%) |
| Within `S02` (7 clans) · `K` | 7 | `51.64` | `9.70` | `38.92` to `64.06` (`25.14`) | `13.37` | `2.55` (`3.795x`) | `3.58` (`2.705x`) | `43.42` (df=6) | `86.2%` | `9.64e-08` | 7/21 (33.3%) |
| Within `S02` (7 clans) · `J` | 7 | `0.7919` | `0.0476` | `0.7347` to `0.8623` (`0.1275`) | `0.0727` | `0.0109` (`4.348x`) | `0.0248` (`1.916x`) | `26.78` (df=6) | `77.6%` | `0.0002` | 4/21 (19.0%) |
| Within `S02` (7 clans) · `Top-1` | 7 | `0.1818` | `0.0480` | `0.1026` to `0.2462` (`0.1436`) | `0.0479` | `0.0143` (`3.350x`) | `0.0388` (`1.237x`) | `14.24` (df=6) | `57.9%` | `0.0270` | 0/21 (0.0%) |
| Within `S02` (7 clans) · `Top-3` | 7 | `0.3766` | `0.0824` | `0.2555` to `0.4803` (`0.2248`) | `0.1226` | `0.0175` (`4.708x`) | `0.0447` (`1.843x`) | `26.75` (df=6) | `77.6%` | `0.0002` | 4/21 (19.0%) |
| Within `S02` (7 clans) · Zipf `s` | 7 | `1.3536` | `0.1522` | `1.1655` to `1.5563` (`0.3909`) | `0.2165` | `0.0393` (`3.875x`) | `0.0653` (`2.331x`) | `35.21` (df=6) | `83.0%` | `3.93e-06` | 6/21 (28.6%) |

## 5. Richness–Evenness & Concentration Correlations

| Regime & Pair | `C` | Spearman `rho` | Perm `p` (20,000 draws) | `t`-test `p` | Pearson `r` | Perm `p` | `t`-test `p` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `RAREF_500` · `K` vs `J` (primary) | 11 | `+0.8455` | `0.0016` | `0.0010` | `+0.8025` | `0.0005` | `0.0029` |
| `RAREF_500` · `K` vs Zipf `s` | 11 | `-0.9636` | `5.00e-05` | `1.85e-06` | `-0.9559` | `5.00e-05` | `4.35e-06` |
| `RAREF_500` · `K` vs `Top-1` share | 11 | `-0.9455` | `1.00e-04` | `1.12e-05` | `-0.8240` | `1.00e-04` | `0.0018` |
| `DATE_BALANCED_1PER_DATE` · `K` vs `J` | 11 | `+0.0636` | `0.8610` | `0.8525` | `+0.2332` | `0.4626` | `0.4902` |

## 6. Pre-Registered Verdict Gates

### `UNIVERSAL_CONCENTRATION` Gate Check

| Gate | Condition | Observed | Result |
| --- | --- | --- | --- |
| `ratio_vs_boot(J)` | `<= 1.5` | `4.129` | **FAIL** |
| `ratio_vs_boot(s)` | `<= 1.5` | `2.854` | **FAIL** |
| `SD_between(J)` | `< 0.05` | `0.1221` | **FAIL** |
| `SD_between(s)` | `< 0.15` | `0.2553` | **FAIL** |
| `I^2(J)` | `< 50%` | `91.5%` | **FAIL** |
| `I^2(s)` | `< 50%` | `85.7%` | **FAIL** |
| `DATE_BALANCED_1PER_DATE` narrow | `SD_between(J) < 0.05` or `ratio_vs_raref <= 1.5` | `SD = 0.0800`, `ratio = 1.766` | **FAIL** |
| `LLDO` narrow | `SD_between(J) < 0.05` or `ratio_vs_boot <= 1.5` | `SD = 0.1126`, `ratio = 3.938` | **FAIL** |
| `S02_NUMERIC_ID` narrow | `SD_between(J) < 0.05` or `ratio_vs_boot <= 1.5` | `SD = 0.1187`, `ratio = 3.887` | **FAIL** |

### `COHORT_DIVERGENT` Gate Check

| Gate | Condition | Observed | Result |
| --- | --- | --- | --- |
| Primary `ratio_vs_boot(J)` | `>= 2.0` | `4.129` | **PASS** |
| Primary `I^2(J)` | `>= 75%` | `91.5%` | **PASS** |
| Primary `p_Q(J)` | `< 0.001` | `1.47e-20` | **PASS** |
| Primary concentration metric (`s`, `Top-1`, `Top-3`) | `>= 1` passes all 3 gates | `zipf_s, top1_share, top3_share` (`2.854x`, `4.470x`, `4.540x`) | **PASS** |
| `RAREF_300` `ratio_vs_boot(J)` | `>= 2.0` | `3.960` | **PASS** |
| `DATE_BALANCED_1PER_DATE` `ratio_vs_raref(J)` | `>= 2.0` | `1.766` | **FAIL** |
| `DATE_BALANCED_1PER_DATE` `SD_between(J)` | `>= 0.04` | `0.0800` | **PASS** |
| `LLDO` `ratio_vs_boot(J)` | `>= 2.0` | `3.938` | **PASS** |
| `S02_NUMERIC_ID` `ratio_vs_boot(J)` | `>= 2.0` | `3.887` | **PASS` |
| Within-`S02` `ratio_vs_boot(J)` | `>= 2.0` | `1.916` | **FAIL** |
| Within-`S02` `p_Q(J)` | `< 0.001` | `0.0002` | **PASS** |

Because `UNIVERSAL_CONCENTRATION` is rejected and two `COHORT_DIVERGENT` gates fail (`DATE_BALANCED_1PER_DATE` `ratio_vs_raref(J) = 1.766 < 2.0` and within-`S02` `ratio_vs_boot(J) = 1.916 < 2.0`), the pre-registered verdict is **`MIXED_OR_DATE_DEPENDENT`** (`theories/failed/clan-repertoire-evenness.md`).

## 7. Sensitivity Analyses

### 7.1 Sensitivity Overview (`J` Heterogeneity Across Regimes)

| Regime | Scope | `C` | Mean `J` | `SD_between(J)` | `RMS_SD_raref` (`Ratio`) | `RMS_SD_boot` (`Ratio`) | `I^2(J)` | `p_Q(J)` |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: | ---: |
| `RAREF_500` (primary) | All 11 | 11 | `0.7359` | `0.1221` | `0.0134` (`9.143x`) | `0.0296` (`4.129x`) | `91.5%` | `1.47e-20` |
| `RAREF_500` (primary) | `S02` only | 7 | `0.7919` | `0.0476` | `0.0109` (`4.348x`) | `0.0248` (`1.916x`) | `77.6%` | `0.0002` |
| `RAREF_300` | All 11 | 11 | `0.7541` | `0.1253` | `0.0181` (`6.926x`) | `0.0316` (`3.960x`) | `90.5%` | `5.43e-18` |
| `RAREF_300` | `S02` only | 7 | `0.8122` | `0.0436` | `0.0145` (`3.014x`) | `0.0262` (`1.664x`) | `73.2%` | `0.0010` |
| `DATE_BALANCED_1PER_DATE` | All 11 | 11 | `0.8805` | `0.0800` | `0.0453` (`1.766x`) | — | — | — |
| `DATE_BALANCED_1PER_DATE` | `S02` only | 7 | `0.9264` | `0.0239` | `0.0307` (`0.779x`) | — | — | — |
| `LLDO` (omit top date) | All 11 | 11 | `0.7423` | `0.1126` | `0.0121` (`9.310x`) | `0.0286` (`3.938x`) | `91.7%` | `5.33e-21` |
| `LLDO` (omit top date) | `S02` only | 7 | `0.7943` | `0.0500` | `0.0107` (`4.686x`) | `0.0221` (`2.257x`) | `85.6%` | `2.24e-07` |
| `S02_NUMERIC_ID` | All 11 | 11 | `0.7303` | `0.1187` | `0.0134` (`8.850x`) | `0.0305` (`3.887x`) | `90.5%` | `5.90e-18` |
| `S02_NUMERIC_ID` | `S02` only | 7 | `0.7830` | `0.0449` | `0.0110` (`4.065x`) | `0.0266` (`1.689x`) | `69.8%` | `0.0030` |
| `S02_NO_COARSE_1992_93` | All 11 | 11 | `0.7370` | `0.1228` | `0.0132` (`9.324x`) | `0.0300` (`4.098x`) | `90.8%` | `7.81e-19` |
| `S782M_T3340_DEDUP` | `BAL`/`HEL` | 2 | `0.7617` | `0.0564` | `0.0154` (`3.657x`) | `0.0298` (`1.892x`) | `72.1%` | `0.0585` |
| `S782M_CONF80` | `BAL`/`HEL` | 2 | `0.7396` | `0.0730` | `0.0159` (`4.581x`) | `0.0364` (`2.006x`) | `75.1%` | `0.0449` |
| `S01_NO_PAIRS_DEDUP` | `EC1`/`EC2` | 2 | `0.5154` | `0.1139` | `0.0184` (`6.187x`) | `0.0422` (`2.696x`) | `86.2%` | `0.0070` |

Note on `DATE_BALANCED_MIN_D`: because `S01:EC2` has only `D_min = 6` distinct recording dates (`< 20` pre-registered floor), `DATE_BALANCED_MIN_D` is flagged ineligible (`eligible = false`).

### 7.2 `DATE_BALANCED_1PER_DATE` & `LLDO` Per-Cohort Detail

| Cohort | `1/date` `D` | `1/date` `K` | `1/date` `J` (± SD) | `1/date` `Top-1` | `1/date` Zipf `s` | `LLDO` omitted date (calls) | `LLDO` rem. (`D`) | `LLDO` `J` (boot 95% CI) | `LLDO` Zipf `s` |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- | ---: |
| `S02:FP` | 27 | `17.57` | `0.9469` (± `0.0207`) | `15.98%` | `0.545` | `2003-07-01` (200) | 2,279 (26) | `0.8251` `[0.7735, 0.8477]` | `1.294` |
| `S02:PALI` | 15 | `10.36` | `0.9440` (± `0.0334`) | `23.07%` | `0.539` | `2013-02-11` (348) | 1,697 (14) | `0.7965` `[0.7577, 0.8263]` | `1.334` |
| `S02:PO` | 15 | `8.69` | `0.9160` (± `0.0410`) | `28.60%` | `0.712` | `1987-04-16` (442) | 1,540 (14) | `0.7303` `[0.6906, 0.7766]` | `1.603` |
| `S02:REG` | 50 | `18.18` | `0.8771` (± `0.0295`) | `21.66%` | `0.934` | `2000-04-09` (1,961) | 6,141 (49) | `0.7702` `[0.6943, 0.7983]` | `1.538` |
| `S02:RI` | 19 | `12.84` | `0.9333` (± `0.0368`) | `22.79%` | `0.555` | `2007-05-26` (211) | 1,529 (18) | `0.8311` `[0.7675, 0.8748]` | `1.171` |
| `S02:SH` | 53 | `27.98` | `0.9317` (± `0.0164`) | `12.63%` | `0.662` | `2000-10-03` (773) | 3,769 (52) | `0.8661` `[0.8369, 0.8889]` | `1.138` |
| `S02:SI` | 16 | `10.04` | `0.9357` (± `0.0295`) | `23.59%` | `0.623` | `1999-03-15` (177) | 954 (15) | `0.7408` `[0.6923, 0.7909]` | `1.393` |
| `S782M:BAL` | 71 | `11.58` | `0.7958` (± `0.0283`) | `29.94%` | `1.420` | `2005-07-19` (278) | 2,284 (70) | `0.7162` `[0.6399, 0.7940]` | `1.852` |
| `S782M:HEL` | 41 | `16.66` | `0.9038` (± `0.0269`) | `20.16%` | `0.830` | `2007-08-03` (193) | 2,106 (40) | `0.8008` `[0.7571, 0.8419]` | `1.463` |
| `S01:EC1` | 91 | `15.37` | `0.7045` (± `0.0304`) | `35.47%` | `1.420` | `2015-03-02` (1,086) | 5,743 (90) | `0.6145` `[0.5409, 0.6828]` | `1.643` |
| `S01:EC2` | 6 | `2.73` | `0.7961` (± `0.1164`) | `68.42%` | `1.435` | `2012-06-03` (337) | 512 (5) | `0.4733` `[0.4150, 0.6001]` | `2.177` |

### 7.3 Catalogue-Hygiene Sensitivities (Cohort Level)

- **`S02:REG` without `2000-04-09`:** Omitting `1,961` calls leaves `6,141` calls across `49` dates; rarefied `J` increases from `0.7347` (boot `[0.6431, 0.7899]`) to `0.7702` (boot `[0.6943, 0.7983]`), while `Top-1` drops from `24.62%` to `16.90%`.
- **`S02_NUMERIC_ID` (excluding `2,779` prefixed IDs):** All 7 `S02` clans remain `>= 1,098` calls (`SI` `1,098`, `RI` `1,292`, `FP` `1,782`); `S02:RI` drops in `K` (`63.15` -> `56.10`) and `J` (`0.8234` -> `0.7859`), and within-`S02` `ratio_vs_boot(J)` shifts from `1.916` to `1.689` (`p_Q = 0.0030`).
- **`S02_NO_COARSE_1992_93` (excluding `1,940` calls in 1992-06..1993-04):** Nearly identical (`all-11` `J` `SD = 0.1228`, `ratio_vs_boot = 4.098`; within-`S02` `ratio_vs_boot = 1.891`).
- **`S782M_T3340_DEDUP` (excluding `13` clean second-mark `T-3340` rows) & `S782M_CONF80` (`codamax >= 0.80`):** `BAL` `J` is `0.7185` baseline vs `0.7218` (`T-3340` dedup) vs `0.6880` (`conf80`); `HEL` `J` is `0.7989` vs `0.8016` vs `0.7912`.
- **`S01_NO_PAIRS_DEDUP` (without `tools/coda-pairs.csv` removal):** `S01:EC1` keeps `7,255` vs `6,829` calls, shifting rarefied `J` minimally (`0.5959` vs `0.5994`); `S01:EC2` is unchanged (`849` calls).

## 8. Competing Explanations & Limitations

1. **Recording-date bursts & sampling-day dominance:** When each recording date receives equal weight (`DATE_BALANCED_1PER_DATE`), within-`S02` between-clan dispersion vanishes relative to sampling uncertainty (`ratio_vs_raref(J) = 0.779x`, `mean J = 0.9264`), and the cross-cohort `K`–`J` correlation drops from `+0.8455` (`p = 0.0016`) to `+0.0636` (`p = 0.8610`). Much of the apparent evenness gradient inside `S02` and across cohorts reflects unequal burst-day sampling rather than a stable caller-independent repertoire law.
2. **Cross-catalogue taxonomy granularity:** `S02` (OPTICS/hierarchical clustering yielding `54–85` types per clan), `S782M` (GMM clustering yielding `22–37` types), and `S01` (DSWP rhythm taxonomy yielding `15–24` types, dominated by `1+1+3`) define coda types with incompatible splitting granularities. Pielou's `J = H / ln(K)` does not remove taxonomy-induced concentration differences when one scheme lumps a dominant rhythm (`S01:EC2` `Top-1 = 73.29%`) while another splits sub-variants.
3. **Non-independence & sparse date coverage:** All 7 Pacific cohorts share the `S02` pipeline and were originally delineated using coda repertoires; `S01:EC2` spans only `6` recording dates (`9/1000` date-cluster bootstrap draws required with-replacement fallback).

## 9. Replay Commands

```sh
python3 -I experiments/clan-repertoire-evenness/score.py --self-test
python3 -I experiments/clan-repertoire-evenness/score.py
python3 -I experiments/clan-repertoire-evenness/check.py
python3 -I experiments/clan-repertoire-evenness/render_docs.py --check
```
