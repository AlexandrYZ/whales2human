# Fixed-ms vs Fixed-% Click-Timing Tolerance in 2023 Galapagos Sperm Whales (`S03`)

- **ID:** T-2841 · [#2841](https://github.com/DenisSergeevitch/whales2human/pull/2841) · **Owner:** @lebedevilya with Antigravity · **Date:** 2026-12-25
- **Pre-registered plan:** [experiments/weber-galapagos/plan.md](../../experiments/weber-galapagos/plan.md) (frozen in commit `952292928` before scoring).
- **Verdict:** **`MIXED_OR_TIE`** — On the 2023 Galapagos campaign catalogue ([S03](../../SOURCES.md#s03-galapagos-codas)), rhythm-clustered click-timing scatter does **not** favour fixed milliseconds (`M_ms`): primary `ALL_4_10_CLUSTER` yields $\Delta\text{NLL} = -0.15305$ (`95%` date-bootstrap CI `[-0.53236, +0.09537]`, equal-date mean `-0.13424`, `9/21` dates favouring `M_ms`), with an intermediate fitted power-law exponent $\beta_{\text{fit}} = +0.5738$ and positive within-group uneven slope `pos_beta` $= +0.3534$.

## Question & Context

[T-1427](../current/weber.md) found fixed-ms timing scatter (`~7–9 ms`) in Dominica (`S01`) and Pacific Regular (`REG`) even codas. [T-1843](weber-all-clans.md) reproduced fixed-ms in Pacific `REG` (`+0.06165`) but found a tie across the other 6 historical Pacific clans (`+0.00201`). [T-2124](../current/weber-mediterranean.md) found fixed-ms beat fixed-% in the Mediterranean (`S782M`, `+0.23553`) with an intermediate power-law exponent (`0.389` overall, `0.602` on 5–10 clicks).

Here we test the independent 2023 Galapagos campaign (`S03`, `codasp.galapagos.20260423.csv`, SHA-256 `7836c5e6…`, `687` rows across `23` dates) using the identical leave-one-call-out rhythm-template and leave-one-date-out (LODO) Gaussian NLL protocol. Because `S03` has no `coda_type` column, the primary sample (`ALL_4_10_CLUSTER`) partitions each `(date, nclicks)` cell via order-invariant connected-component clustering on relative ICIs ($\max_k |r_{i,k} - r_{j,k}| \le 0.12$), while `ALL_4_10_UNCLUSTERED` reports the unclustered sensitivity.

## Results (generated directly from [`results.json`](../../experiments/weber-galapagos/results.json))

| Subset | Dates | Groups | Calls | Gaps | `NLL(M_ms)` | `NLL(M_pct)` | `NLL(M_fit)` | `Delta NLL (pct - ms)` [95% boot CI] | Equal-date `Delta NLL` (`>0`) | Median `beta_fit` | Median RMS / MAD | Uneven `pos_beta` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | ---: |
| `ALL_4_10_CLUSTER` (primary) | 21 | 34 | 309 | 1,199 | 5.23426 | 5.08121 | 5.02717 | `-0.15305 [-0.53236, +0.09537]` | `-0.13424` (`9/21`) | `+0.5738` | `25.81 / 17.88 ms` | `+0.3534` |
| `NC_5_10_CLUSTER` (`T-1843` range) | 17 | 20 | 184 | 824 | 5.23725 | 5.06523 | 5.00128 | `-0.17202 [-0.59341, +0.12430]` | `-0.13492` (`8/17`) | `+0.5436` | `25.07 / 18.18 ms` | `+0.1131` |
| `NC_4_CLUSTER` (4-click only) | 14 | 14 | 125 | 375 | 5.26383 | 5.09578 | 5.10555 | `-0.16805 [-0.47454, +0.09893]` | `-0.20569` (`4/14`) | `+0.7548` | `27.16 / 16.71 ms` | `+0.8341` |
| `ALL_4_10_UNCLUSTERED` (no clustering) | 21 | 41 | 383 | 1,516 | 5.66303 | 5.71782 | 5.56819 | `+0.05479 [-0.08124, +0.20449]` | `+0.09674` (`13/21`) | `+0.4522` | `51.51 / 27.74 ms` | `+0.2982` |
| `EVEN_CLUSTER` (`ratio < 1.3`) | < 5 | — | — | — | — | — | — | — | — | — | — | — |
| `UNEVEN_CLUSTER` (`ratio >= 1.3`) | 21 | 30 | 279 | 1,109 | 5.26433 | 5.05649 | 5.01968 | `-0.20784 [-0.60459, +0.05354]` | `-0.18677` (`8/21`) | `+0.6170` | `26.67 / 18.18 ms` | `+0.3534` |

## Limits & Interpretation

- **Row hygiene (`ALL_4_10_CLUSTER`):** `687` total rows → `529` eligible calls (`150` outside `4–10` clicks, `6` short/bad `< 15 ms` gap, `2` within-`(date, nclicks)` `<= 2 ms` duplicates) → `309` calls in `34` rhythm clusters of `>= 5` calls (`220` calls in smaller clusters). Without rhythm clustering (`ALL_4_10_UNCLUSTERED`), `383` calls fall into `41` `(date, nclicks)` groups.
- **Why unclustered flips sign:** Without rhythm clustering (`ALL_4_10_UNCLUSTERED`), $\Delta\text{NLL}$ flips from `-0.15305` to `+0.05479` (CI `[-0.08124, +0.20449]`), and median group RMS rises from `25.81 ms` to `51.51 ms` — mixing distinct coda rhythms within the same `(date, nclicks)` inflates constant-scale residuals.
- **Intermediate power law beats both extremes:** Across `ALL_4_10_CLUSTER`, `NC_5_10_CLUSTER`, `NC_4_CLUSTER`, and `UNEVEN_CLUSTER`, `M_fit` achieves the lowest LODO NLL with $\beta_{\text{fit}} \in [0.5436, 0.7548]$, reinforcing the pattern seen in non-`REG` Pacific clans (`T-1843`) and Mediterranean 5–10-click codas (`T-2124`) that as-marked coda timing scatter scales sub-linearly with gap length rather than obeying a universal fixed-ms floor.
- **Even-coda sample too small:** `EVEN_CLUSTER` (`ratio < 1.3`) had fewer than 5 qualifying dates in `S03`, so even vs uneven cannot be contrasted within `S03` alone.
- **As-marked catalogue scatter only:** Cannot separate biological timing variance from click-marking error without sub-millisecond audio re-marking.
- **Next step:** Separate biological timing jitter from annotation error on raw Galapagos or multi-sensor audio, or re-run if validated coda-type labels are published for `S03`.

## Reproduce

Python 3.11+, standard library only. Obtain `codasp.galapagos.20260423.csv` ([S03](../../SOURCES.md#s03-galapagos-codas)) separately.

```sh
python3 -I experiments/weber-galapagos/score.py \
  --s03 "$D/S03/codasp.galapagos.20260423.csv" \
  --out experiments/weber-galapagos/results.json

python3 -I experiments/weber-galapagos/check.py \
  --s03 "$D/S03/codasp.galapagos.20260423.csv"
```
