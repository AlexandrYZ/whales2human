# T-4188 · Within-date coda duration vs. final-step ratio ln(ICI_last / ICI_penult) in Pacific S02 (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; zero listener claim; reused `S02`)
- **PR:** [#4188](https://github.com/DenisSergeevitch/whales2human/pull/4188)
- **Frozen plan:** [`experiments/s02-final-step-ratio-vs-duration/plan.md`](../../experiments/s02-final-step-ratio-vs-duration/plan.md) (committed in `ba0c77c4c` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s02-final-step-ratio-vs-duration/score.py) · [`check.py`](../../experiments/s02-final-step-ratio-vs-duration/check.py) (`CHECK_PASS max_diff=6.939e-18`)
- **Dataset & earlier looks:** Reused `S02` (`pacific_coda_data.csv`, SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`, 24,237 codas; Hersh et al. 2022, *PNAS*). Earlier looks: W01, W04, T-2631, T-4080–T-4084, T-4126–T-4130, T-4158–T-4162.

## Plain-language summary

Within each recording date in reused `S02` (`nclicks >= 5`), does total coda duration (`sum(ICIs)`) predict the final-step log ratio `ln(ICI_last / ICI_penultimate)` consistently across dates, geographic locations (`loc`), `REG` clan, and `SH` clan? Across `187` qualifying dates (`16180` codas), `P1` is **`-0.0851`** (`77/187` positive dates, `p = 0.0014`, 95% CI `[-0.1348, -0.0343]`). Guards: `G1` `-0.1011` (`U=159`, `p=0.0003`), `G2` (`loc`) `-0.0878` (`U=23`, `p=0.0717`), `G3` (`REG`) `0.0527` (`U=50`, `p=0.0735`), `G4` (`SH`) `0.0565` (`U=47`, `p=0.2676`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Codas | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All named-clan codas (`clan_name in {REG, SH, FP, PALI, PO, RI, SI}`), by `date` (`>= 6` codas/date).) | 187 | 16180 | `-0.0851` | `0.0014` | `77/187` | `[-0.1348, -0.0343]` |
| **`G1`** (High-sample dates (`>= 20` codas/date).) | 159 | 15818 | `-0.1011` | `0.0003` | `64/159` | `[-0.1526, -0.0490]` |
| **`G2`** (Geographic clustering by `loc` (mean of per-date stats per `loc`).) | 23 | 16180 | `-0.0878` | `0.0717` | `6/23` | `[-0.1742, 0.0030]` |
| **`G3`** (Restricted to `REG` vocal clan only, by `date` (`>= 6` codas/date).) | 50 | 8056 | `0.0527` | `0.0735` | `30/50` | `[-0.0023, 0.1074]` |
| **`G4`** (Restricted to `SH` vocal clan only, by `date` (`>= 6` codas/date).) | 47 | 1773 | `0.0565` | `0.2676` | `24/47` | `[-0.0434, 0.1556]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Coda-type mixture (longer codas having different ending structures than short codas).
- **Next decisive test:** Test final-step ratio vs. duration at fixed coda type within known Pacific clans.

## Reproduction

```bash
python3 -I experiments/s02-final-step-ratio-vs-duration/score.py --self-test
python3 -I experiments/s02-final-step-ratio-vs-duration/score.py --data-dir "$D" --json-out "$D/t4188.json"
python3 -I experiments/s02-final-step-ratio-vs-duration/check.py --data-dir "$D" --score-json "$D/t4188.json"
```
