# Within-Type Tempo Autocorrelation Decay Across Oceans

**Verdict: `HETEROGENEOUS_OR_NULL`** (pre-registered cross-ocean test on reused `S19A` and `S782M` corpora; Stage 2 within-sequence acoustic dynamics, zero listener or forecast claim).

@lebedevilya · 28 December 2026 · [Pre-registered plan](../../experiments/tempo-memory-decay/plan.md) · [Full report](../../experiments/tempo-memory-decay/report.md) · [Scorer](../../experiments/tempo-memory-decay/score.py) · [Independent stdlib check](../../experiments/tempo-memory-decay/check.py) · [Results JSON](../../experiments/tempo-memory-decay/results.json)

## Question & Design

Within contiguous same-type coda runs ($L \ge 6$) — after removing each run's mean $\ln(\text{Duration})$ and subtracting finite-sample Nickell demeaning bias via an exact within-run permutation null ($B_{\text{perm}} = 1000$, $r_{\text{adj}}(k) = r_{\text{obs}}(k) - \bar{r}_{\text{perm}}(k)$) — does coda tempo follow a uniform **short-memory AR(1) decay** or **persistent flat drift** across both Dominica (`S19A`) and Mediterranean (`S782M`) corpora?

## Key Results

| Corpus / Split | Regime | Dates | Runs | Codas | $r_{\text{adj}}(1)$ [95% CI] | $r_{\text{adj}}(2)$ | $r_{\text{adj}}(5)$ | $\Delta_{\text{decay}}$ [95% CI] | $r_{2\mid 1}$ [95% CI] |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| `S19A_primary` (Dominica) | `AR1_SHORT_MEMORY` | 12 | 71 | 636 | +0.5301 `[+0.4234, +0.8333]` | +0.5198 | -0.0317 | +0.5618 `[+0.3073, +1.3018]` | +0.3321 `[-0.4653, +0.4175]` |
| `S782M_primary` (Med clean) | `HETEROGENEOUS_OR_NULL` | 49 | 87 | 741 | +0.0420 `[-0.1975, +0.3053]` | +0.2184 | +0.0151 | +0.0270 `[-0.5594, +0.5646]` | +0.2170 `[-0.0022, +0.3291]` |
| `S782M_BAL` (Balearic) | `AR1_SHORT_MEMORY` | 31 | 64 | 564 | +0.3160 `[+0.0701, +0.4825]` | +0.0773 | -0.3044 | +0.6204 `[+0.3310, +0.8280]` | -0.0251 `[-0.2111, +0.0650]` |
| `S782M_HEL` (Hellenic) | `HETEROGENEOUS_OR_NULL` | 18 | 23 | 177 | -0.1741 `[-0.4263, +0.0600]` | +0.3453 | +0.3877 | -0.5618 `[-1.1692, +0.0044]` | +0.3248 `[+0.0946, +0.4036]` |
| `S782M_codamax80` | `HETEROGENEOUS_OR_NULL` | 46 | 75 | 688 | +0.1766 `[-0.2109, +0.5114]` | +0.2748 | +0.1966 | -0.0200 `[-0.6810, +0.5543]` | +0.2515 `[-0.0148, +0.3919]` |
| `S782M_T3340_dedup` | `HETEROGENEOUS_OR_NULL` | 49 | 86 | 729 | +0.0372 `[-0.2041, +0.2967]` | +0.2173 | +0.0205 | +0.0168 `[-0.5860, +0.5594]` | +0.2162 `[-0.0026, +0.3301]` |
| `S01_overlap_check` (~96% Dominica overlap) | `HETEROGENEOUS_OR_NULL` | 11 | 69 | 657 | +0.7894 `[+0.7436, +0.8460]` | +0.4609 | -0.2128 | +1.0022 `[+0.9450, +1.1616]` | -0.4308 `[-0.5512, -0.3077]` |

## Why It Failed Cross-Ocean Uniformity

1. **Dominica (`S19A`) and Balearic (`S782M_BAL`) both pass all four `AR1_SHORT_MEMORY` criteria** (LODO $r_{\text{adj}}(1)$ `[+0.4924, +0.7888]` in `S19A` and `[+0.2299, +0.3972]` in `S782M_BAL`; implied half-lives 1.09 and 0.60 codas; Balearic $r_{2|1} = -0.0251$).
2. **Hellenic (`S782M_HEL`) shows an alternating odd/even lag pattern** ($r_{\text{adj}}(1) = -0.1741$, $r_{\text{adj}}(2) = +0.3453$, $p_{\text{perm}} = 0.0340$), consistent with two interleaved callers in unseparated hydrophone recordings, which cancels lag-1 autocorrelation in pooled `S782M` ($r_{\text{adj}}(1) = +0.0420$, $p_{\text{perm}} = 0.6234$).
3. **Caveats:** Reused corpora (`S19A`, `S782M`, `S01`); `S19A` `Focal == 1` behaves like a loudness label (`T-748`). **Next:** Test lag 1–5 tempo decay on new caller-separated single-whale recordings across basins to resolve whether short-memory AR(1) decay holds universally once multi-caller interleaving is removed.
