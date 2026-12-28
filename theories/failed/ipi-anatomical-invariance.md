# Within-`(Name, Date)` Anatomical Invariance of Coda Mean IPI in `S19A`

**Verdict: `INVARIANT_WITHIN_WHALE` (failed structural-modulation hypothesis; exploratory reanalysis of [`S19A`](../../SOURCES.md#s19a-retagged-deployment)).** Holding individual focal whale and recording date fixed (`(Name, Date)` fixed effects; `n = 1,246` deduplicated `Focal == 1` codas across `19` whale-date strata, `13` dates, and `14` named whales, after stripping `342` `65535.0` sentinels and removing `454` cross-tag plus `8` single-tag duplicates), coda mean IPI shows no reliable covariation with click count, coda tempo, or coda type.

*Pre-registered plan:* [`experiments/ipi-anatomical-invariance/plan.md`](../../experiments/ipi-anatomical-invariance/plan.md) (frozen at `9711f58c0b`) · *Full report:* [`experiments/ipi-anatomical-invariance/report.md`](../../experiments/ipi-anatomical-invariance/report.md) · *Independent verifier:* [`check.py`](../../experiments/ipi-anatomical-invariance/check.py). No discovery or progress-bar claim is changed.

## Key Results (`Focal == 1`, `mean_IPI`)

| Test | Point estimate | Date-cluster 95% CI | Within-`(Name, Date)` perm `p` | LODO `[min, max]` | `median_IPI` `p` | Non-overlap `p` |
| --- | ---: | --- | ---: | --- | ---: | ---: |
| Click count (`beta_nclicks`, ms/click) | `+0.003164` | `[-0.001322, +0.017206]` | `0.1115` | `[+0.001370, +0.007869]` | `0.1330` | `0.2735` |
| Tempo (`beta_lndur\|nClicks`, ms) | `-0.033995` | `[-0.108477, +0.007500]` | `0.0145` | `[-0.046415, -0.016035]` | `0.0600` | `0.0510` |
| Coda type (`R2_type` / `R2_adj`, `n=1,201`) | `0.138063` / `+0.070614` | `[+0.004711, +0.113049]` (`R2_adj`) | `0.2475` | `[+0.049405, +0.083776]` (`R2_adj`) | `0.3200` | `0.3515` |

## Diagnostic Takeaway

- **Far-field mixing explains apparent IPI–structure links:** In `Focal == 0` far-field codas (`n = 2,011` across `19` `(Tag, Date)` strata), `beta_nclicks = +0.011620` ms/click (`p = 0.0245`, 95% CI `[+0.003049, +0.020294]`) and coda-type excess `R2_type = +0.039882` (`p = 0.0260`). Holding caller identity fixed on `Focal == 1` removes both effects.
- **Tempo sensitivity collapses under robust/clean checks:** The nominal focal tempo slope (`p = 0.0145`) has a date-cluster 95% CI spanning zero (`[-0.108477, +0.007500]`), loses significance under both `median_IPI` (`p = 0.0600`) and non-overlap (`p = 0.0510`), and is absent in the largest, cleanest individual focal whales (`ATWOOD`, `FORK`, `PINCHY`, `JOCASTA`).
- **Limits & next step:** `S19A` provides automated table-level IPI estimates without raw waveforms. Testing sub-0.01 ms vocal-tract modulation requires raw tag audio with direct multipulse peak verification and 3D orientation.
