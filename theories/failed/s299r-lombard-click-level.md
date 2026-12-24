# T-2743 · Within-Whale Lombard Effect in Regular Search-Click Level (`S299R` Strictly Pre-Exposure Baseline)

- **Verdict:** **`NOT_SUPPORTED`** (frozen decision rule: across `3,242` strictly pre-exposure baseline regular search trains on `15` Norway tags / `12` day-clusters, no Lombard effect was detected: within-tag partial slope `b = −0.0316 dB/dB`, `5/12` positive clusters, exact `p_cluster = 0.7725`, circular `p_shift = 0.4271`, 95% CI `[−0.2164, +0.1629] dB/dB`; strictly causal first-difference LODCO ridge `rel_gain = +0.134%`, `beta = −0.1984 dB/dB`, `p_cluster = 0.8940`)
- **Stage & Reuse:** Stage 3 (within-whale acoustic source-level compensation to ambient noise; zero listener claim). Reuses the same `15` Norway tags / `12` day-clusters from [T-2472](../current/s299r-search-to-buzz.md) and [PR #2674](https://github.com/DenisSergeevitch/whales2human/pull/2674) (still open) on an untested variable pair (`zpeak0` vs. ambient noise `rms2_25` / `rms1_25`).
- **Frozen plan:** [experiments/s299r-lombard-click-level/plan.md](../../experiments/s299r-lombard-click-level/plan.md) (committed at `3452aaecb` before scoring)
- **Code & independent verification:** [score.py](../../experiments/s299r-lombard-click-level/score.py) (`--self-test` PASS: AR(1) null `b = +0.0093`, `p_shift = 0.5298`, `P2 +0.012%`; planted `+0.40 dB/dB` recovers `+0.4093`, `p_shift = 0.0066`, `P2 +11.976%`) · [check.py](../../experiments/s299r-lombard-click-level/check.py) (pure-Python stdlib Gaussian elimination, 7/7 evaluations verified, max abs diff `4.665e-13 < 1e-9`)

## 1. Motivation & Method

On strictly pre-exposure baseline rows of `S299R` (`s299r_supplement.csv`, SHA-256 `6727f0d724cfdc52c54b620380b85d944ce3f41bfdc4be2b305550523005587d`, cutting every tag strictly before its first `CAS`/`HPS`/`MPS` sonar exposure row and keeping `ExposureType == 'BP'`, `label == 'RC'`, `duration > 0`, `0.20 <= ICI_med <= 2.50 s`, `>= 20` trains/tag), we tested whether regular search-click peak level (`zpeak0`, dB) increases with background ambient noise (`rms2_25`, 2–25 kHz RMS dB) beyond concurrent 3D body kinematics, click pace, and train duration (`X0 = [depth_first, vspeed_mean, pitch_mean, odba_rms, fluken, ln(ICI_med), ln(duration)]`):

1. **`P1` (Within-tag partial OLS):** Fit `zpeak0 ~ 1 + X0 + rms2_25` within each tag (removing tag-placement gain offsets), aggregate to equal-day-cluster mean across the `12` day-clusters, and evaluate exact two-sided sign-flip `p_cluster` (`2^12 = 4,096` flips), `2,000`-resample cluster bootstrap 95% CI, and a `500`-shift within-tag circular-shift null (`p_shift`, seed `20261224`).
2. **`P2` (Strictly causal first-difference LODCO ridge, `lambda = 1.0`):** On consecutive `RC` trains (`0 <= prev_gap <= 120 s`), predict `dzpeak0_i = zpeak0_i - zpeak0_{i-1}` from `dX0_i` (`M0`) vs. `dX0_i + [drms2_25_i]` (`M1`), canceling tag-placement gain and slow drift strictly causally.
3. **Guards:** `S1` (`rms1_25`, 1–25 kHz), `G1` (low flow noise: `odba_rms <= median_tag(odba_rms)`), `G2` (lag-1 causal noise `rms2_25[i-1]` vs. strictly-future placebo `rms2_25[i+1]`, controlling for `zpeak0[i-1]` to eliminate same-train click reverberation), and `G3` (within-dive demeaning on dives `>= 10` trains split at `> 600 s` gaps).

## 2. Results

### `P1`, Secondary Band, and Guards (Within-Tag Partial OLS, Equal-Day-Cluster Mean)

| Analysis | Trains | Tags | Clusters | Equal-Cluster `b` (`dB/dB`) | Positive Clusters | Exact `p_cluster` | Circular `p_shift` | 95% Cluster CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Primary `P1: zpeak0 ~ rms2_25`** | 3,242 | 15 | 12 | **−0.0316** | 5/12 | 0.7725 | 0.4271 | `[−0.2164, +0.1629]` |
| Secondary `S1: zpeak0 ~ rms1_25` | 3,242 | 15 | 12 | −0.0188 | 5/12 | 0.8452 | 0.6128 | `[−0.1744, +0.1459]` |
| Guard `G1`: low `odba_rms` (`<= median`) | 1,625 | 15 | 12 | −0.1109 | 3/12 | 0.2998 | 0.0160 | `[−0.2886, +0.0895]` |
| Guard `G2`: lag-1 causal `rms2_25[i-1]` | 2,751 | 15 | 12 | −0.0477 | 6/12 | 0.4282 | 0.2236 | `[−0.1510, +0.0398]` |
| Guard `G2`: future placebo `rms2_25[i+1]` | 2,751 | 15 | 12 | +0.0104 | 7/12 | 0.8135 | 0.8124 | `[−0.0690, +0.0907]` |
| Guard `G3`: within-dive demeaned | 3,006 | 15 | 12 | −0.0248 | 5/12 | 0.8208 | 0.6248 | `[−0.2217, +0.1697]` |

### `P2`: Strictly Causal First-Difference LODCO Ridge (`lambda = 1.0`, `dzpeak0 ~ drms2_25`)

| Consecutive Pairs | Clusters | `M0` MSE | `M1` MSE | Equal-Cluster `rel_gain` | Pooled `rel_gain` | Positive Clusters | Mean `beta` (`dB/dB`) | Exact `p_cluster` | Circular `p_shift` | 95% Cluster CI |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 2,980 | 12 | 65.662762 | 65.544428 | **+0.134%** | +0.962% | 7/12 | −0.1984 | 0.8940 | 0.0479 | `[−1.993%, +2.313%]` |

## 3. Interpretation & Scope

No Lombard effect was detected in regular search-click peak level (`zpeak0`) across natural pre-exposure baseline ambient noise variation (`rms2_25` / `rms1_25`) on `S299R` (`P1`: `−0.0316 dB/dB`, 95% CI `[−0.2164, +0.1629] dB/dB`, `p_cluster = 0.7725`; `P2`: `+0.134%`, `p_cluster = 0.8940` with negative slope `−0.1984 dB/dB`). The 95% CI excludes a positive baseline Lombard slope of `>= +0.17 dB/dB` under these pre-exposure conditions; this does not test click-level compensation during loud anthropogenic noise (such as sonar or close vessel passes) or on off-body calibrated arrays.
