# Report: Within-Type Tempo Autocorrelation Decay & Memory Timescale Across Oceans

- **Verdict:** **`HETEROGENEOUS_OR_NULL`** (pre-registered cross-ocean evaluation on reused `S19A` and `S782M` corpora; Stage 2 vocal-sequence dynamics only).
- **Pre-registered plan:** [plan.md](plan.md) · **Scorer:** [score.py](score.py) · **Independent verifier:** [check.py](check.py) · **Machine-readable output:** [results.json](results.json) · **Summary note:** [tempo-memory-decay.md](../../theories/failed/tempo-memory-decay.md)
- **Settings:** Deterministic seed `20261228`, within-run permutations `B_perm = 1000`, date-cluster bootstrap `B_boot = 2000`, bout gap `<= 10.0 s`.

## 1. Headline Result

The pre-registered cross-ocean hypothesis (`AR1_SHORT_MEMORY` or `PERSISTENT_DRIFT` holding consistently across both primary oceans) **failed (`HETEROGENEOUS_OR_NULL`)** because the two primary corpora diverge sharply:

- **Primary 1 (`S19A`, Dominica DTAG, `Focal == 1`, $L \ge 6$):** Classifies as **`AR1_SHORT_MEMORY`** across 12 canonicalized dates (71 contiguous same-type runs, 636 codas). Nickell-bias-adjusted autocorrelation decays monotonically from $r_{\text{adj}}(1) = +0.5301$ (95% date-cluster CI `[+0.4234, +0.8333]`, $p_{\text{perm}} = 0.0010$, LODO `[+0.4924, +0.7888]`) to $r_{\text{adj}}(5) = -0.0317$ ($\Delta_{\text{decay}} = +0.5618$, 95% CI `[+0.3073, +1.3018]`, LODO `[+0.4317, +1.1065]`), with $r_{2|1} = +0.3321$ whose 95% CI `[-0.4653, +0.4175]` spans zero (implied AR(1) half-life 1.09 codas).
- **Primary 2 (`S782M`, Mediterranean clean recording-file order, $L \ge 6$):** Classifies as **`HETEROGENEOUS_OR_NULL`** across 49 dates (87 runs, 741 codas). Pooled lag-1 autocorrelation is near zero ($r_{\text{adj}}(1) = +0.0420$, 95% CI `[-0.1975, +0.3053]`, $p_{\text{perm}} = 0.6234$), while lag-2 is positive ($r_{\text{adj}}(2) = +0.2184$, 95% CI `[+0.0375, +0.3401]`, $p_{\text{perm}} = 0.0150$).
- **Mediterranean sub-basin split explains the pooled null:**
  - **`S782M_BAL` (Balearic, 31 dates, 64 runs, 564 codas):** Classifies as **`AR1_SHORT_MEMORY`**, closely mirroring Dominica: $r_{\text{adj}}(1) = +0.3160$ (95% CI `[+0.0701, +0.4825]`, LODO `[+0.2299, +0.3972]`), monotonic decay to $r_{\text{adj}}(5) = -0.3044$ ($\Delta_{\text{decay}} = +0.6204$, 95% CI `[+0.3310, +0.8280]`), and near-exact Markov-1 collapse $r_{2|1} = -0.0251$ (95% CI `[-0.2111, +0.0650]`, $p_{\text{perm}} = 0.7353$; implied half-life 0.60 codas).
  - **`S782M_HEL` (Hellenic, 18 dates, 23 runs, 177 codas):** Classifies as **`HETEROGENEOUS_OR_NULL`** with an **alternating odd/even lag profile**: $r_{\text{adj}}(1) = -0.1741$, $r_{\text{adj}}(2) = +0.3453$ (95% CI `[+0.0984, +0.4650]`, $p_{\text{perm}} = 0.0340$), $r_{\text{adj}}(3) = -0.1372$, and $r_{2|1} = +0.3248$ (95% CI `[+0.0946, +0.4036]`). Negative lag-1 paired with positive lag-2 is the textbook signature of two alternating callers with different tempos interleaved inside unseparated hydrophone recordings.
- **Overlap check (`S01`, `sperm-whale-dialogues.csv`, ~96% Dominica overlap with `S19A`, not an independent ocean):** Shows strong monotonic decay across lags 1–5 ($r_{\text{adj}}(1) = +0.7894$, $\Delta_{\text{decay}} = +1.0022$), with negative $r_{2|1} = -0.4308$ under click-count grouping (`nClicks`, since `sperm-whale-dialogues.csv` has no `CodaType` column), classifying as `HETEROGENEOUS_OR_NULL`.

## 2. Inputs, SHA-256 Verification, and Deduplication Counts

| Input | SHA-256 | Total rows | Dedup dropped | Filtered/invalid | Retained codas | Total contiguous runs |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `S19A` (`dswp-2014-2016-retagged-maor-2025.csv`) | `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` | 3933 | 454 (`coda-pairs`) + 0 (single-tag) | 2180 | 1299 | 413 |
| `S782M` (`data_MedSpermWhales_AnalysedCodas.csv`, exact dedup) | `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71` | 5291 | 16 (clean exact dups) | 412 | 4863 | 2960 |
| `S782M` (`T-3340` sensitivity) | `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71` | 5291 | 30 (clean `T-3340` dups) | 412 | 4849 | 2957 |
| `S01` (`sperm-whale-dialogues.csv`, overlap check) | `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` | 3840 | 457 (`coda-pairs`) + 0 (single-tag) | 2114 | 1269 | 392 |
| `tools/coda-pairs.csv` | `61ef598949fd2ba1bf3dacbc674aa67f7cd0dfe9d4046959bfd87bea0fb45c8b` | — | — | — | — | — |

## 3. Nickell-Bias-Adjusted Autocorrelation Profile ($r_{\text{adj}}(k) = r_{\text{obs}}(k) - \bar{r}_{\text{perm}}(k)$)

| Specification | Regime | Clusters | Runs | Codas | $r_{\text{adj}}(1)$ | $r_{\text{adj}}(2)$ | $r_{\text{adj}}(3)$ | $r_{\text{adj}}(4)$ | $r_{\text{adj}}(5)$ | $\Delta_{\text{decay}}$ | $r_{2\mid 1}$ | $\tau_{1/2}$ (codas) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `S19A_primary` (Dominica, $L \ge 6$) | `AR1_SHORT_MEMORY` | 12 | 71 | 636 | +0.5301 | +0.5198 | +0.3282 | +0.1257 | -0.0317 | +0.5618 | +0.3321 | 1.09 |
| `S19A_all_eligible` (Dominica, $L \ge k+2$) | `AR1_SHORT_MEMORY` | 14 | 169 | 991 | +0.5073 | +0.4642 | +0.3231 | +0.1218 | -0.0240 | +0.5313 | +0.2785 | 1.02 |
| `S782M_primary` (Mediterranean clean, $L \ge 6$) | `HETEROGENEOUS_OR_NULL` | 49 | 87 | 741 | +0.0420 | +0.2184 | -0.0662 | -0.0595 | +0.0151 | +0.0270 | +0.2170 | 0.22 |
| `S782M_all_eligible` (Med clean, $L \ge k+2$) | `HETEROGENEOUS_OR_NULL` | 86 | 387 | 1807 | +0.0446 | +0.0766 | -0.0661 | -0.0550 | +0.0485 | -0.0039 | +0.0748 | 0.22 |
| `S782M_BAL` (Balearic only, $L \ge 6$) | `AR1_SHORT_MEMORY` | 31 | 64 | 564 | +0.3160 | +0.0773 | +0.0158 | -0.0719 | -0.3044 | +0.6204 | -0.0251 | 0.60 |
| `S782M_HEL` (Hellenic only, $L \ge 6$) | `HETEROGENEOUS_OR_NULL` | 18 | 23 | 177 | -0.1741 | +0.3453 | -0.1372 | -0.0530 | +0.3877 | -0.5618 | +0.3248 | — |
| `S782M_codamax80` ($\text{codamax} \ge 0.80$, $L \ge 6$) | `HETEROGENEOUS_OR_NULL` | 46 | 75 | 688 | +0.1766 | +0.2748 | +0.0879 | -0.0600 | +0.1966 | -0.0200 | +0.2515 | 0.40 |
| `S782M_T3340_dedup` (33 `T-3340` dups dropped, $L \ge 6$) | `HETEROGENEOUS_OR_NULL` | 49 | 86 | 729 | +0.0372 | +0.2173 | -0.0645 | -0.0644 | +0.0205 | +0.0168 | +0.2162 | 0.21 |
| `S01_overlap_check` (~96% Dominica overlap, $L \ge 6$) | `HETEROGENEOUS_OR_NULL` | 11 | 69 | 657 | +0.7894 | +0.4609 | +0.1263 | -0.0489 | -0.2128 | +1.0022 | -0.4308 | 2.93 |

## 4. Uncertainty, Permutation p-Values, and LODO Sensitivity

| Specification | $r_{\text{adj}}(1)$ [95% CI] ($p_{\text{perm}}$) | LODO $r_{\text{adj}}(1)$ | $\Delta_{\text{decay}}$ [95% CI] ($p_{\text{perm}}$) | LODO $\Delta_{\text{decay}}$ | $r_{2\mid 1}$ [95% CI] ($p_{\text{perm}}$) |
| --- | --- | --- | --- | --- | --- |
| `S19A_primary` | +0.5301 [+0.4234, +0.8333] (p=0.0010) | [+0.4924, +0.7888] | +0.5618 [+0.3073, +1.3018] (p=0.0010) | [+0.4317, +1.1065] | +0.3321 [-0.4653, +0.4175] (p=0.0010) |
| `S19A_all_eligible` | +0.5073 [+0.4051, +0.7637] (p=0.0010) | [+0.4675, +0.7019] | +0.5313 [+0.2852, +1.2162] (p=0.0010) | [+0.4008, +1.0167] | +0.2785 [-0.2850, +0.3824] (p=0.0010) |
| `S782M_primary` | +0.0420 [-0.1975, +0.3053] (p=0.6234) | [-0.0307, +0.1761] | +0.0270 [-0.5594, +0.5646] (p=0.8711) | [-0.1430, +0.3349] | +0.2170 [-0.0022, +0.3291] (p=0.0150) |
| `S782M_all_eligible` | +0.0446 [-0.0766, +0.1664] (p=0.3716) | [+0.0163, +0.0971] | -0.0039 [-0.5308, +0.4268] (p=0.9760) | [-0.1515, +0.2568] | +0.0748 [-0.1140, +0.2069] (p=0.3437) |
| `S782M_BAL` | +0.3160 [+0.0701, +0.4825] (p=0.0010) | [+0.2299, +0.3972] | +0.6204 [+0.3310, +0.8280] (p=0.0010) | [+0.4800, +0.6731] | -0.0251 [-0.2111, +0.0650] (p=0.7353) |
| `S782M_HEL` | -0.1741 [-0.4263, +0.0600] (p=0.2507) | [-0.2516, +0.0066] | -0.5618 [-1.1692, +0.0044] (p=0.1159) | [-0.7807, -0.1108] | +0.3248 [+0.0946, +0.4036] (p=0.0400) |
| `S782M_codamax80` | +0.1766 [-0.2109, +0.5114] (p=0.0450) | [+0.0071, +0.3330] | -0.0200 [-0.6810, +0.5543] (p=0.8921) | [-0.1418, +0.2530] | +0.2515 [-0.0148, +0.3919] (p=0.0050) |
| `S782M_T3340_dedup` | +0.0372 [-0.2041, +0.2967] (p=0.6783) | [-0.0334, +0.1760] | +0.0168 [-0.5860, +0.5594] (p=0.9331) | [-0.1479, +0.3390] | +0.2162 [-0.0026, +0.3301] (p=0.0210) |
| `S01_overlap_check` | +0.7894 [+0.7436, +0.8460] (p=0.0010) | [+0.7635, +0.8241] | +1.0022 [+0.9450, +1.1616] (p=0.0010) | [+0.9815, +1.0528] | -0.4308 [-0.5512, -0.3077] (p=0.0010) |

## 5. Limitations & Next Steps

1. **Reused corpora:** Both `S19A` and `S782M` are previously analyzed corpora; the positive `AR1_SHORT_MEMORY` patterns in `S19A` and `S782M_BAL` are strictly exploratory.
2. **Caller separation vs. loudness:** In `S19A`, `Focal == 1` behaves like a loudness proxy on public-audio tags (`T-748`). In `S782M`, towed-hydrophone recordings do not separate individual callers; the alternating odd/even lag correlation in `S782M_HEL` ($r_1 = -0.1741$, $r_2 = +0.3453$) highlights how multi-whale interleaving can mask or invert lag-1 autocorrelation.
3. **Next test:** Evaluate within-type lag 1–5 tempo decay on newly acquired, caller-verified single-whale sequences (e.g., localized multi-hydrophone arrays or DTAG deployments with verified caller identity) to test whether short-memory AR(1) decay (~0.6–1.1 coda half-life) holds once interleaved callers are separated.

## 6. Reproducibility

```bash
python3 -I experiments/tempo-memory-decay/score.py --self-test
python3 -I experiments/tempo-memory-decay/score.py --data-dir "$D" --json-out experiments/tempo-memory-decay/results.json
python3 -I experiments/tempo-memory-decay/check.py --data-dir "$D" --score-json experiments/tempo-memory-decay/results.json
```
