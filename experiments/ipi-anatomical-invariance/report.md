# Within-`(Name, Date)` Anatomical Invariance of Coda Mean IPI in `S19A`

- **Pre-registered verdict:** `INVARIANT_WITHIN_WHALE` -> [`theories/failed/ipi-anatomical-invariance.md`](../../theories/failed/ipi-anatomical-invariance.md)
- **Frozen plan:** [`plan.md`](plan.md) (commit `9711f58c0b`)
- **Source:** [`S19A`](../../SOURCES.md#s19a-retagged-deployment) (`dswp-2014-2016-retagged-maor-2025.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) + [`tools/coda-pairs.csv`](../../tools/coda-pairs.csv)
- **Framing:** Exploratory reanalysis of the familiar `S19A` Dominica coda catalogue (tag-wearer automated IPI measurements). No raw waveforms, no new recordings, and no discovery or progress-bar changes.

## 1. Data Hygiene & Exclusion Funnel

| Stage | Count |
| --- | ---: |
| Raw rows in `S19A` | 3,933 |
| Cross-tag pairs in `tools/coda-pairs.csv` (`S19A`) | 461 |
| Rows dropped via `tools/coda-pairs.csv` | 454 |
| Rows dropped via single-tag duplicate check | 8 |
| Deduplicated rows retained | 3,471 |
| `65535.0` IPI sentinel entries stripped (raw / dedup) | 342 / 338 |
| Deduplicated `Focal == 1` rows | 1,295 |
| Excluded `UNID` / empty `Name` | 47 |
| Excluded `< 3` clicks or `< 3` valid IPIs | 1 |
| Excluded invalid `Duration` | 0 |
| Excluded singleton `(Name, Date)` strata | 1 |
| **Primary eligible `Focal == 1` codas** | **1,246** |
| Primary `(Name, Date)` strata / dates / named whales | 19 / 13 / 14 |
| Primary `mean_IPI` mean ± SD (ms) | 3.1626 ± 0.2995 |

## 2. Primary Fixed-Effects Results (`Focal == 1`, `mean_IPI`)

All primary estimates hold `(Name, Date)` fixed (`n = 1,246` codas across `19` whale-date strata, `13` dates, `14` named whales; `1,999` within-stratum permutations and `1,999` date-cluster bootstrap refits).

| Test | Estimand | Point estimate | Date-cluster 95% CI | Permutation `p` | LODO `[min, max]` | Detected / Borderline |
| --- | --- | ---: | --- | ---: | --- | --- |
| T1: Click count | `beta_nclicks` (ms/click) | `+0.003164` | `[-0.001322, +0.017206]` | `0.1115` | `[+0.001370, +0.007869]` | `False` / `False` |
| T2: Tempo (`ln Dur` \| `nClicks`) | `beta_lndur` (ms) | `-0.033995` | `[-0.108477, +0.007500]` | `0.0145` | `[-0.046415, -0.016035]` | `False` / `False` |
| T3: Coda type (`guy_coda_type`) | `R2_type` / `R2_adj` | `0.138063` / `+0.070614` | `[+0.004711, +0.113049]` (`R2_adj`) | `0.2475` | `[+0.049405, +0.083776]` (`R2_adj`) | `False` / `False` |

- **T1 variance explained:** within-`(Name, Date)` `R2_within = 0.001572`.
- **T2 joint details:** per-doubling shift `-0.023564` ms, `partial_R2_lndur = 0.004789`, joint `R2_within = 0.006354`.
- **T3 ANOVA details:** `n = 1,201` typed codas across `16` strata (`12` dates, `20` types; `df = (86, 1099)`, `F = 2.0469`). Exact within-stratum permutation null mean `R2_type = 0.128959` (excess `Delta R2_type = +0.009104`, `p = 0.2475`). Classical homoscedastic `R2_adj = +0.070614` overstates signal because within-stratum IPI variance is strongly heteroscedastic across whale-days; the exact permutation test shows `R2_type` is indistinguishable from chance.

## 3. Sensitivity & Diagnostic Arms

| Arm | `n` (strata / dates) | T1 `beta_nclicks` (`p`, 95% CI) | T2 `beta_lndur\|n` (`p`, 95% CI) | T3 `R2_type` / `R2_adj` (excess, `p`) |
| --- | --- | --- | --- | --- |
| Primary (`Focal==1`, `mean_IPI`) | 1,246 (19 / 13) | `+0.003164` (`p=0.1115`, `[-0.001322, +0.017206]`) | `-0.033995` (`p=0.0145`, `[-0.108477, +0.007500]`) | `0.1381` / `+0.0706` (`+0.0091`, `p=0.2475`) |
| S1: `Focal==1`, `median_IPI` | 1,246 (19 / 13) | `+0.003246` (`p=0.1330`, `[-0.003189, +0.017140]`) | `-0.029172` (`p=0.0600`, `[-0.104006, +0.012320]`) | `0.1144` / `+0.0451` (`-0.0217`, `p=0.3200`) |
| S2: `Focal==1`, non-overlap (`overlap_pair`) | 932 (19 / 13) | `+0.002220` (`p=0.2735`, `[-0.004433, +0.011925]`) | `-0.030855` (`p=0.0510`, `[-0.100271, +0.006562]`) | `0.1231` / `+0.0345` (`-0.0358`, `p=0.3515`) |
| S2b: `Focal==1`, strict non-overlap | 932 (19 / 13) | `+0.002220` (`p=0.2735`, `[-0.004433, +0.011925]`) | `-0.030855` (`p=0.0510`, `[-0.100271, +0.006562]`) | `0.1231` / `+0.0345` (`-0.0358`, `p=0.3515`) |
| S3: `Focal==0` far-field (`(Tag, Date)` FE) | 2,011 (19 / 14) | `+0.011620` (`p=0.0245`, `[+0.003049, +0.020294]`) | `-0.015901` (`p=0.5930`, `[-0.101145, +0.026616]`) | `0.1077` / `+0.0478` (`+0.0399`, `p=0.0260`) |
| S4: `Focal==1`, drop dual-focal pairs | 1,195 (19 / 13) | `+0.003462` (`p=0.0895`, `[+0.000383, +0.018415]`) | `-0.034741` (`p=0.0275`, `[-0.117188, +0.009850]`) | `0.1371` / `+0.0699` (`+0.0059`, `p=0.2455`) |

- **S5 (Frequent coda-type cells, `n_gt >= 3`):** `n = 1,115` codas (`13` strata, `10` dates, `12` types), `R2_type = 0.118963`, `R2_adj = +0.085779`, permutation null `0.072676`, excess `+0.046288`, `p = 0.1335`.

## 4. Per-Whale Heterogeneity Breakdown (`Focal == 1`, `n >= 10`)

| Whale (`Name`) | `n` codas | Dates | Mean IPI (ms) | SD IPI (ms) | `beta_nclicks` (ms/click) | `beta_lndur\|n` (ms) | `R2_type` (`R2_adj`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ATWOOD` | 406 | 1 | 3.0884 | 0.0448 | `+0.001708` | `+0.004125` | `0.1136` (`+0.0842`) |
| `FORK` | 280 | 3 | 3.2989 | 0.0861 | `+0.000471` | `+0.008423` | `0.0256` (`-0.0328`) |
| `FRUIT` | 50 | 1 | 3.0135 | 0.7350 | `-0.000305` | `-0.263003` | `0.1296` (`-0.0663`) |
| `JOCASTA` | 59 | 2 | 3.4829 | 0.0481 | `-0.020840` | `+0.017930` | `0.3606` (`+0.2991`) |
| `LAIUS` | 42 | 2 | 3.1602 | 0.0235 | `-0.000812` | `-0.015823` | `0.2076` (`+0.0248`) |
| `PINCHY` | 140 | 1 | 3.4268 | 0.0969 | `-0.011735` | `+0.017695` | `0.1493` (`+0.1041`) |
| `SALLY` | 59 | 1 | 3.0120 | 0.1599 | `-0.070444` | `-0.004048` | `0.2253` (`+0.1359`) |
| `SAM` | 16 | 1 | 3.0924 | 0.0454 | `n/a` | `n/a` | `0.0511` (`-0.0949`) |
| `SOPH` | 54 | 1 | 2.8850 | 0.7177 | `+0.037524` | `-0.699028` | `0.1446` (`+0.0748`) |
| `SOURSOP` | 35 | 1 | 2.7142 | 0.3973 | `+0.008921` | `-0.151854` | `0.1555` (`-0.0634`) |
| `TBB` | 71 | 2 | 2.9302 | 0.0855 | `+0.003291` | `-0.065548` | `0.1670` (`+0.0877`) |
| `TWEAK` | 19 | 1 | 2.9056 | 0.0692 | `+0.003999` | `-0.012642` | `0.0092` (`-0.2738`) |

## 5. Leave-One-Date-Out (LODO) Sensitivity (`Focal == 1`, `mean_IPI`)

| Dropped date | `beta_nclicks` | `beta_lndur\|n` | `R2_type` | `R2_type_adj` |
| --- | ---: | ---: | ---: | ---: |
| `2014-04-16` | `+0.003182` | `-0.018042` | `0.141975` | `+0.083776` |
| `2014-04-24` | `+0.003164` | `-0.035320` | `0.138125` | `+0.070715` |
| `2014-04-29` | `+0.003349` | `-0.036980` | `0.136039` | `+0.070025` |
| `2015-03-02` | `+0.007869` | `-0.046415` | `0.138371` | `+0.049405` |
| `2015-03-19` | `+0.003131` | `-0.034778` | `0.137560` | `+0.078431` |
| `2015-03-26` | `+0.003414` | `-0.040413` | `0.141761` | `+0.068278` |
| `2015-03-31` | `+0.003326` | `-0.043941` | `0.137835` | `+0.067400` |
| `2015-04-01` | `+0.003158` | `-0.032737` | `0.137895` | `+0.070361` |
| `2015-04-07` | `+0.003162` | `-0.034107` | `0.138046` | `+0.072290` |
| `2015-04-10` | `+0.001370` | `-0.016035` | `0.133385` | `+0.065707` |
| `2016-04-24` | `+0.003164` | `-0.034001` | `0.138063` | `+0.070614` |
| `2016-05-12` | `+0.003181` | `-0.038590` | `0.137714` | `+0.070951` |
| `2016-05-13` | `+0.003180` | `-0.033976` | `0.138060` | `+0.072185` |

## 6. Interpretation: Vocal-Tract Modulation vs. Multi-Caller Mixing / Tracker Noise

1. **Click count (`nClicks`):** Within the same named focal whale on the same day, `beta_nclicks = +0.003164` ms/click (`p = 0.1115`, 95% CI `[-0.001322, +0.017206]`), consistent with zero. By contrast, in far-field `Focal == 0` recordings (`n = 2,011`), `beta_nclicks = +0.011620` ms/click (`p = 0.0245`, 95% CI `[+0.003049, +0.020294]`), indicating that apparent click-count/IPI correlation in far-field records arises from mixing unidentified callers of different body sizes.
2. **Coda tempo (`ln Duration | nClicks`):** The pooled focal slope `-0.033995` ms has permutation `p = 0.0145`, but its date-cluster 95% CI `[-0.108477, +0.007500]` crosses zero and both `median_IPI` (`p = 0.0600`) and non-overlap (`p = 0.0510`) push `p > 0.05`. Per-whale slopes show that the largest, lowest-noise focal whales (`ATWOOD`, `FORK`, `PINCHY`, `JOCASTA`) have near-zero positive slopes while two high-variance whale-days (`SOPH`, `FRUIT`, SD > 0.7 ms) pull the pooled estimate negative.
3. **Coda type (`guy_coda_type`):** Observed `R2_type = 0.138063` does not exceed the exact within-`(Name, Date)` permutation null `0.128959` (`p = 0.2475`), and drops *below* the permutation null under both `median_IPI` (excess `-0.021651`, `p = 0.3200`) and non-overlap (excess `-0.035797`, `p = 0.3515`).

## 7. Reproducible Replay

```bash
python3 -I experiments/ipi-anatomical-invariance/score.py --self-test
python3 -I experiments/ipi-anatomical-invariance/score.py --data-dir "$D"
python3 -I experiments/ipi-anatomical-invariance/check.py --data-dir "$D"
```
