# T-5075 · Within-Run Coda Rhythm Precision Warm-Up vs. Fatigue Across Oceans

**Pre-registered verdict: `HETEROGENEOUS_OR_NULL`.** Neither consistent cross-ocean rhythm warm-up nor fatigue is established within contiguous same-type coda runs (`L >= 4`).

@lebedevilya with Antigravity · exploratory reanalysis of reused catalogues · [plan](../../experiments/bout-rhythm-warmup-fatigue/plan.md) frozen in `26b91b028c` before scoring · [report](../../experiments/bout-rhythm-warmup-fatigue/report.md) · [scorer](../../experiments/bout-rhythm-warmup-fatigue/score.py) · [independent verifier](../../experiments/bout-rhythm-warmup-fatigue/check.py) · [results](../../experiments/bout-rhythm-warmup-fatigue/results.json)

## What was tested

Within contiguous same-type coda runs of length `L >= 4`, we measured each coda's Euclidean rhythm deviation `d_i = ‖r_i − r_bar‖₂` from its full-stratum simplex centroid `r_bar` over all eligible tokens in `(Date, Tag/File, CodaType, nClicks)`, and fit within-run fixed-effects OLS of `d_i` on normalized run position `pos_norm = k / (L − 1) in [0, 1]` with 4,000-draw date-cluster bootstrap 95% CIs (refit on each draw), 4,000-draw within-run order-permutation p-values, and LODO checks.

- **Primary 1 (`S19A`, Dominica DTAG, Assayag et al. 2026):** `Focal == 1` (provisional loudness/near-wearer label, not verified caller identity), 14 canonical ISO dates with 1-tag-to-1-day assertion, `sw106a < 30,625 s` cutoff ([tools/s06.py](../../tools/s06.py#L31)), [coda-pairs.csv](../../tools/coda-pairs.md) deduplication (1,334 codas), and `TsTo` inter-coda gap `<= 10 s`.
- **Primary 2 (`S782M`, Mediterranean, Hersh et al. 2026):** `codacontam == clean` recording-file order (`codanum`), removing the 19 raw (17 clean) exact-duplicate Balearic rows (4,861 codas).

## Core Results

| Specification | Codas | Obs | Runs | Dates | Pooled slope (95% CI) | Perm p | Equal-date slope (95% CI) | Perm p | Neg dates | LODO pooled range |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | :--- | ---: | ---: | :--- |
| `S19A` primary (`Focal == 1`, `coda-pairs` dedup, 10 s) | 863 | 863 | 114 | 14 | −0.0040 (−0.0087 to +0.0023) | 0.0145 | −0.0011 (−0.0072 to +0.0056) | 0.6398 | 9 of 14 | −0.0059 to −0.0013 |
| `S19A` guard `pos >= 1` (drop `pos == 0`) | 863 | 749 | 114 | 14 | −0.0004 (−0.0031 to +0.0037) | 0.7978 | +0.0028 (−0.0026 to +0.0086) | 0.3792 | 6 of 14 | −0.0018 to +0.0009 |
| `S19A` drop both of 51 dual-focal pairs | 821 | 821 | 108 | 14 | −0.0042 (−0.0091 to +0.0024) | 0.0082 | −0.0012 (−0.0073 to +0.0056) | 0.6036 | 9 of 14 | −0.0062 to −0.0014 |
| `S19A` single tag per canonical date | 737 | 737 | 97 | 14 | −0.0045 (−0.0090 to +0.0018) | 0.0107 | −0.0018 (−0.0077 to +0.0048) | 0.4846 | 9 of 14 | −0.0064 to −0.0013 |
| `S782M` primary (clean, exact-dup removed) | 1,273 | 1,273 | 209 | 70 | +0.0003 (−0.0038 to +0.0044) | 0.8908 | −0.0006 (−0.0067 to +0.0056) | 0.8388 | 43 of 70 | −0.0006 to +0.0008 |
| `S782M` Balearic (`BAL`) | 906 | 906 | 142 | 43 | −0.0004 (−0.0044 to +0.0037) | 0.8190 | −0.0030 (−0.0090 to +0.0028) | 0.2367 | 25 of 43 | −0.0017 to +0.0002 |
| `S782M` Hellenic (`HEL`) | 367 | 367 | 67 | 28 | +0.0018 (−0.0072 to +0.0116) | 0.7053 | +0.0021 (−0.0102 to +0.0150) | 0.7103 | 19 of 28 | −0.0007 to +0.0038 |
| `S782M` `codamax >= 0.80` | 1,053 | 1,053 | 158 | 68 | +0.0002 (−0.0045 to +0.0054) | 0.9175 | +0.0012 (−0.0046 to +0.0074) | 0.7006 | 35 of 68 | −0.0008 to +0.0015 |
| `S782M` guard `pos >= 1` (drop `pos == 0`) | 1,273 | 1,064 | 209 | 70 | −0.0006 (−0.0051 to +0.0039) | 0.8123 | +0.0007 (−0.0053 to +0.0069) | 0.8063 | 35 of 70 | −0.0014 to +0.0003 |

## Why the pre-registered cross-ocean claim fails

1. **Mediterranean null:** `S782M` shows zero positional trend (`beta_pooled = +0.0003`, `95% CI −0.0038 to +0.0044`, `p = 0.8908`) across both `BAL` (`−0.0004`, `p = 0.8190`) and `HEL` (`+0.0018`, `p = 0.7053`).
2. **Dominica fails bootstrap CI and `pos >= 1` guard:** While `S19A` has a negative pooled slope (`−0.0040`, permutation `p = 0.0145`), its date-cluster 95% CI spans zero (`−0.0087 to +0.0023`), equal-date slope is near zero (`−0.0011`, `p = 0.6398`), and excluding `pos == 0` (`pos >= 1` guard) eliminates the slope (`−0.0004`, `p = 0.7978`).

## What to preserve and next step

- **What to preserve:** Across 114 Dominica runs and 209 Mediterranean runs (`L >= 4`), any within-run rhythm precision drift after the opening coda is negligible (`|beta| < 0.001`). Full-table breakdown and per-type heterogeneity (`S782M` type `41` `−0.0055`, `p = 0.0245`; `S19A` `1+1+3` `−0.0039`, `5R1` `−0.0084`) are preserved in [report.md](../../experiments/bout-rhythm-warmup-fatigue/report.md).
- **Next:** Test whether `pos == 0` excess deviation reflects coda-type switching or bout-initiation acoustics on independent, caller-verified multi-hydrophone deployments with continuous timestamps.
