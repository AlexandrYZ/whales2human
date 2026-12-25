# Retrospective Length-Conditioned Closing-Gap Scaling with Disjoint Opening Tempo in Mediterranean (`S782M`) and 2023 Galapagos (`S03`)

- **ID:** T-2850 · [#2850](https://github.com/DenisSergeevitch/whales2human/pull/2850) · **Owner:** @lebedevilya with Antigravity · **Date:** 2026-12-25
- **Pre-registered plan:** [experiments/opening-tempo-cross-ocean/plan.md](../../experiments/opening-tempo-cross-ocean/plan.md) (frozen in commit `7729a61ef` before scoring).
- **Scope caveat (length conditioning):** Because the conditioning cells use final `nclicks` (and published `codatype` in `S782M`), which are known only after a coda ends, the LODO gains below quantify a **retrospective, length-conditioned within-coda association**, not an online causal prefix forecast.
- **Verdict:** **`REPLICATED_BOTH`** — Modeling the raw log closing gap $y = \log(\text{ICI}_m)$ directly from strictly disjoint opening tempo $x_{\text{open}} = \log(\text{mean}(\text{ICI}_1\dots\text{ICI}_{m-2}))$ (separated by at least $\text{ICI}_{m-1}$) beats both the cell-mean baseline `M0` and the 199-draw within-`(date, cell)` last-gap shuffle null (`p_null = 0.0050`) in both untouched basins:
  - **Mediterranean (`S782M_BY_TYPE`, within published `(codatype, nclicks)`):** equal-date $\Delta\text{MAE} = +0.01692$ (`95%` CI `[+0.01109, +0.02251]`, `85/110` dates > 0, null `p95 = +0.00767`, `p_null = 0.0050`), median LODO elasticity $\hat{\beta} = +0.3566$ (`95%` median-bootstrap CI `[+0.3566, +0.3567]`).
  - **2023 Galapagos (`S03_BY_NC`, by `nclicks`):** equal-date $\Delta\text{MAE} = +0.07095$ (`95%` CI `[+0.02086, +0.12009]`, `17/23` dates > 0, null `p95 = +0.04805`, `p_null = 0.0050`), median LODO elasticity $\hat{\beta} = +0.4170$ (`95%` median-bootstrap CI `[+0.4145, +0.4244]`).

## Question & Context

[T-1291](../failed/opening-tempo-closing.md) retired the ratio-based closing-slowdown rule on `S02` Pacific codas after showing that ratio targets (`log(ICI_last / median(ICI_4..k-2))`) inherit denominator tempo scaling and fail a last-gap shuffle null, and recommended modeling the **raw closing gap** directly within matched coda types without a tempo-correlated ratio denominator.

Here we test that retrospective, length-conditioned formulation on two populations untouched by `T-1291`: Mediterranean [S782M](../../SOURCES.md#s782m-mediterranean-dialects) (`data_MedSpermWhales_AnalysedCodas.csv`, SHA-256 `67148f6e…`) and 2023 Galapagos [S03](../../SOURCES.md#s03-galapagos-codas) (`codasp.galapagos.20260423.csv`, SHA-256 `7836c5e6…`).

## Results (generated directly from [`results.json`](../../experiments/opening-tempo-cross-ocean/results.json))

| Subset | Dates | Cells | Calls | `MAE(M0)` | `MAE(M1)` | Equal-date `Delta MAE` [95% boot CI] | Pooled `Delta MAE` | Dates > 0 | Median LODO `beta` [95% boot CI] | Last-gap Null Mean / `p95` (`p_null`) |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| `S782M_BY_TYPE` (primary Med, by `codatype, nclicks`) | 110 | 21 | 4,315 | 0.14788 | 0.13096 | `+0.01692 [+0.01109, +0.02251]` | `+0.01692` | `85/110` | `+0.3566 [+0.3566, +0.3567]` | `+0.00671` / `+0.00767` (`p=0.0050`) |
| `S782M_BAL_BY_TYPE` (Balearic) | 71 | 13 | 2,219 | 0.11953 | 0.09656 | `+0.02297 [+0.01547, +0.03154]` | `+0.02194` | `59/71` | `+0.3802 [+0.3802, +0.3803]` | `+0.00780` / `+0.00937` (`p=0.0050`) |
| `S782M_HEL_BY_TYPE` (Hellenic) | 41 | 20 | 2,069 | 0.19257 | 0.18279 | `+0.00978 [+0.00437, +0.01536]` | `+0.00916` | `26/41` | `+0.3307 [+0.3281, +0.3323]` | `+0.00405` / `+0.00518` (`p=0.0050`) |
| `S782M_BY_NC` (Med, `nclicks` only) | 110 | 7 | 4,375 | 0.34771 | 0.21338 | `+0.13433 [+0.11483, +0.15360]` | `+0.10674` | `102/110` | `+0.3631 [+0.3629, +0.3631]` | `+0.08338` / `+0.08653` (`p=0.0050`) |
| `S03_BY_NC` (primary Galapagos, `nclicks` only) | 23 | 6 | 522 | 0.53015 | 0.45920 | `+0.07095 [+0.02086, +0.12009]` | `+0.08192` | `17/23` | `+0.4170 [+0.4145, +0.4244]` | `+0.03781` / `+0.04805` (`p=0.0050`) |

## Limits & Interpretation

- **Retrospective length-conditioned design:** Conditioning `M0` and `M1` on final `nclicks` (and published `codatype` in `S782M`) uses full-coda length information unavailable at click `m-1`; this establishes a retrospective within-coda scaling association rather than a real-time causal prefix forecast.
- **Row hygiene:** `S782M`: `5,291` total rows → `4,375` clean deduplicated `4–10`-click calls (`412` contaminated, `412` outside `4–10` clicks, `91` `<= 2 ms` duplicates, `1` short/bad gap); `S03`: `687` total rows → `529` deduplicated `4–10`-click calls (`150` outside `4–10` clicks, `6` short/bad gap, `2` `<= 2 ms` duplicates).
- **Sub-proportional scaling (`beta ~ 0.33–0.42`):** Across Balearic (`+0.3802`), Hellenic (`+0.3307`), and Galapagos (`+0.4170`), raw closing-gap elasticity is consistently positive and strictly below `1.0` — opening tempo propagates into the closing gap at roughly 33–42% of proportional scaling rather than uniform 1:1 stretching.
- **Within-date vs date-level coupling:** Because shuffling $y$ within `(date, cell)` preserves date-level co-movement between `x_open` and `y`, the null `p95` is positive (`+0.00767` in `S782M_BY_TYPE`, `+0.04805` in `S03_BY_NC`), yet observed LODO gain exceeds every one of 199 within-`(date, cell)` shuffles (`p_null = 0.0050` across all 5 subsets), establishing genuine within-call coupling beyond day-level drift.
- **Type-mixture caveat on `S03_BY_NC`:** `S03` lacks published `coda_type` labels; as seen by comparing `S782M_BY_NC` (`+0.13433`) vs `S782M_BY_TYPE` (`+0.01692`), `nclicks`-only conditioning absorbs part of between-type differences into the gain (though the elasticity `beta` is nearly identical: `+0.3631` vs `+0.3566`).
- **As-marked catalogues without caller IDs:** Neither `S782M` nor `S03` has verified per-call individual whale identities or direct-path audio re-marking.
- **Next step:** Test raw closing-gap elasticity within individual whales and matched coda types on caller-attributed multi-tag deployments (e.g., `S19A` or future localized recordings) and evaluate prefix-only (non-length-conditioned) online forecasts.

## Reproduce

Python 3.11+, standard library only. Obtain `S782M` and `S03` separately outside git.

```sh
python3 -I experiments/opening-tempo-cross-ocean/score.py \
  --s782m "$D/S782M/data_MedSpermWhales_AnalysedCodas.csv" \
  --s03 "$D/S03/codasp.galapagos.20260423.csv" \
  --out experiments/opening-tempo-cross-ocean/results.json

python3 -I experiments/opening-tempo-cross-ocean/check.py \
  --s782m "$D/S782M/data_MedSpermWhales_AnalysedCodas.csv" \
  --s03 "$D/S03/codasp.galapagos.20260423.csv"
```
