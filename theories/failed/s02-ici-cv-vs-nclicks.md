# T-4187 · Within-date click count vs. within-coda interval CV across Pacific clans (S02) (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; zero listener claim; reused `S02`)
- **PR:** [#4187](https://github.com/DenisSergeevitch/whales2human/pull/4187)
- **Frozen plan:** [`experiments/s02-ici-cv-vs-nclicks/plan.md`](../../experiments/s02-ici-cv-vs-nclicks/plan.md) (committed in `3d1c1311e` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s02-ici-cv-vs-nclicks/score.py) · [`check.py`](../../experiments/s02-ici-cv-vs-nclicks/check.py) (`CHECK_PASS max_diff=0.000e+00`)
- **Dataset & earlier looks:** Reused `S02` (`pacific_coda_data.csv`, SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`, 24,237 codas; Hersh et al. 2022, *PNAS*). Earlier looks: W01, W04, T-2631, T-4080–T-4084, T-4126–T-4130, T-4158–T-4162.

## Plain-language summary

Within each recording date in reused `S02` (`nclicks >= 5`), does click count (`nclicks`) predict within-coda interval CV (`sd(ICIs) / mean(ICIs)`) consistently across dates, geographic locations (`loc`), `REG` clan, and `SH` clan? Across `187` qualifying dates (`16180` codas), `P1` is **`0.0833`** (`115/187` positive dates, `p = 0.0026`, 95% CI `[0.0328, 0.1356]`). Guards: `G1` `0.1018` (`U=159`, `p=0.0001`), `G2` (`loc`) `0.0821` (`U=23`, `p=0.2592`), `G3` (`REG`) `0.1010` (`U=50`, `p=0.0080`), `G4` (`SH`) `0.2162` (`U=47`, `p=0.0013`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Codas | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All named-clan codas (`clan_name in {REG, SH, FP, PALI, PO, RI, SI}`), by `date` (`>= 6` codas/date).) | 187 | 16180 | `0.0833` | `0.0026` | `115/187` | `[0.0328, 0.1356]` |
| **`G1`** (High-sample dates (`>= 20` codas/date).) | 159 | 15818 | `0.1018` | `0.0001` | `102/159` | `[0.0540, 0.1518]` |
| **`G2`** (Geographic clustering by `loc` (mean of per-date stats per `loc`).) | 23 | 16180 | `0.0821` | `0.2592` | `14/23` | `[-0.0597, 0.2112]` |
| **`G3`** (Restricted to `REG` vocal clan only, by `date` (`>= 6` codas/date).) | 50 | 8056 | `0.1010` | `0.0080` | `33/50` | `[0.0315, 0.1758]` |
| **`G4`** (Restricted to `SH` vocal clan only, by `date` (`>= 6` codas/date).) | 47 | 1773 | `0.2162` | `0.0013` | `34/47` | `[0.0927, 0.3385]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Short multi-part codas (`3+1`, `4+1`) having high CV while longer codas are regular (`6R`, `7R`, `8R`).
- **Next decisive test:** Test interval CV vs. click count strictly within regular-rhythm coda families.

## Reproduction

```bash
python3 -I experiments/s02-ici-cv-vs-nclicks/score.py --self-test
python3 -I experiments/s02-ici-cv-vs-nclicks/score.py --data-dir "$D" --json-out "$D/t4187.json"
python3 -I experiments/s02-ici-cv-vs-nclicks/check.py --data-dir "$D" --score-json "$D/t4187.json"
```
