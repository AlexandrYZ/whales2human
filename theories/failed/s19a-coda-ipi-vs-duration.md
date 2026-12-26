# T-3635 · Click inter-pulse interval (`IPI`) shows no detectable coupling to coda duration within single-wearer `S19A` cells (`13` days, `19` tags)

- **Verdict:** `NOT_SUPPORTED` (Stage 2; no tempo–IPI coupling shown, consistent with `IPI` acting as a tempo-invariant anatomical marker; zero listener claim; reused recordings)
- **PR:** [#3635](https://github.com/DenisSergeevitch/whales2human/pull/3635)
- **Frozen plan:** [`experiments/s19a-coda-ipi-vs-duration/plan.md`](../../experiments/s19a-coda-ipi-vs-duration/plan.md) (committed in `90d13248c` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s19a-coda-ipi-vs-duration/score.py) · [`check.py`](../../experiments/s19a-coda-ipi-vs-duration/check.py) (pure Python stdlib, max diff `7.105e-15`)
- **Datasets:** Reused `S19A` (`S19A.csv`, `Focal in {"1", "1.0"}`, `1,312` deduplicated focal codas with valid positive `IPI`, cross-tag duplicates within `(date, m)` at `<= 0.002 s` excluded on both copies) with recording dates resolved via `S01` (`DominicaCodas.csv` opened with `encoding="utf-8-sig"`); credits Sharma et al. and the Dominica Sperm Whale Project.

## Plain-language summary

Within a single whale's repeated renditions of the same coda type on the same day (`(date, Tag, guy_coda_type, m)`, `n >= 10` codas), does click inter-pulse interval (`mean_IPI`, the acoustic head-length proxy used in `T-2641`) shift systematically with coda duration (`ln(Duration)`)? **No (`NOT_SUPPORTED`).** Across `13` recording days (`19` tags, `28` cells, `1,048` focal codas), within-cell Spearman `rho(ln(Duration), mean_IPI)` averages **`+0.0441`** (`8/13` days positive, exact two-sided `p_day = 0.6860`, 95% CI `[-0.1551, +0.2433]`). Every pre-registered guard is likewise null: `even` codas (`G1`, `7` d: `+0.1067`, `p = 0.5000`), `min(ICI) > 50 ms` (`G2`, `13` d: `+0.0404`, `p = 0.7109`), first-click `IPI1` only (`G3`, `13` d: `+0.0910`, `p = 0.3955`), and OLS slope (`G4`: `+12.03 ms`, `p = 0.8066`). No tempo–IPI coupling was shown, consistent with `IPI` behaving as a tempo-invariant anatomical ruler within single-wearer codas.

## Observed results vs. pre-registered guards

| Spec | Metric | Days | Tags | Cells | Codas | `mean_stat` | Exact `p_day` | Pos days | 95% day-boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (`mean_IPI`, all types)** | Spearman `rho` | 13 | 19 | 28 | 1,048 | `+0.0441` | `0.6860` | `8/13` | `[-0.1551, +0.2433]` |
| **`G1` (`even` codas subset)** | Spearman `rho` | 7 | 9 | 10 | 225 | `+0.1067` | `0.5000` | `5/7` | `[-0.0937, +0.3483]` |
| **`G2` (`min(ICI) > 50 ms`)** | Spearman `rho` | 13 | 19 | 27 | 1,036 | `+0.0404` | `0.7109` | `8/13` | `[-0.1573, +0.2487]` |
| **`G3` (`IPI1` first click only)** | Spearman `rho` | 13 | 19 | 28 | 1,048 | `+0.0910` | `0.3955` | `7/13` | `[-0.0912, +0.2921]` |
| **`G4` (OLS `mean_IPI ~ ln(Dur)`)** | Slope (ms) | 13 | 19 | 28 | 1,048 | `+12.0257` | `0.8066` | `8/13` | `[-1.5193, +37.7852]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `S19A` provides only `13` qualifying focal recording days (`28` cells) from Dominica, so the 95% CI `[-0.16, +0.24]` cannot rule out weak tempo–IPI coupling (`|rho| < 0.20`), and off-axis tag-to-head geometry can add IPI measurement noise.
- **Next decisive test:** Measure on-axis raw-audio click IPIs across rapid vs. slow codas on calibrated multi-hydrophone array recordings (`>= 30` encounters) to tighten the upper bound on any tempo-dependent IPI drift.

## Reproduction

```bash
python3 -I experiments/s19a-coda-ipi-vs-duration/score.py --self-test
python3 -I experiments/s19a-coda-ipi-vs-duration/score.py --data-dir "$D" --json-out "$D/t3635.json"
python3 -I experiments/s19a-coda-ipi-vs-duration/check.py --data-dir "$D" --score-json "$D/t3635.json"
```
