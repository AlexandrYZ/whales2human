# T-4185 · Within-date click count vs. mean click interval across Pacific REG and SH clans (S02) (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; zero listener claim; reused `S02`)
- **PR:** [#4185](https://github.com/DenisSergeevitch/whales2human/pull/4185)
- **Frozen plan:** [`experiments/s02-nclicks-vs-mean-ici/plan.md`](../../experiments/s02-nclicks-vs-mean-ici/plan.md) (committed in `e4575704e` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s02-nclicks-vs-mean-ici/score.py) · [`check.py`](../../experiments/s02-nclicks-vs-mean-ici/check.py) (`CHECK_PASS max_diff=5.551e-17`)
- **Dataset & earlier looks:** Reused `S02` (`pacific_coda_data.csv`, SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`, 24,237 codas; Hersh et al. 2022, *PNAS*). Earlier looks: W01, W04, T-2631, T-4080–T-4084, T-4126–T-4130, T-4158–T-4162.

## Plain-language summary

Within each recording date in reused `S02` (`nclicks >= 4`), does click count (`nclicks`) predict mean click interval (`sum(ICIs) / (nclicks - 1)`) consistently across dates, geographic locations (`loc`), `REG` clan, and `SH` clan? Across `191` qualifying dates (`19558` codas), `P1` is **`-0.2554`** (`59/191` positive dates, `p = 0.0001`, 95% CI `[-0.3162, -0.1926]`). Guards: `G1` `-0.2596` (`U=178`, `p=0.0001`), `G2` (`loc`) `-0.3482` (`U=23`, `p=0.0004`), `G3` (`REG`) `0.0670` (`U=50`, `p=0.1773`), `G4` (`SH`) `-0.3289` (`U=51`, `p=0.0001`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Codas | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All named-clan codas (`clan_name in {REG, SH, FP, PALI, PO, RI, SI}`), by `date` (`>= 6` codas/date).) | 191 | 19558 | `-0.2554` | `0.0001` | `59/191` | `[-0.3162, -0.1926]` |
| **`G1`** (High-sample dates (`>= 20` codas/date).) | 178 | 19397 | `-0.2596` | `0.0001` | `54/178` | `[-0.3209, -0.1988]` |
| **`G2`** (Geographic clustering by `loc` (mean of per-date stats per `loc`).) | 23 | 19558 | `-0.3482` | `0.0004` | `4/23` | `[-0.4898, -0.1992]` |
| **`G3`** (Restricted to `REG` vocal clan only, by `date` (`>= 6` codas/date).) | 50 | 8224 | `0.0670` | `0.1773` | `32/50` | `[-0.0259, 0.1579]` |
| **`G4`** (Restricted to `SH` vocal clan only, by `date` (`>= 6` codas/date).) | 51 | 2656 | `-0.3289` | `0.0001` | `10/51` | `[-0.4321, -0.2138]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Clan-specific coda repertoires (e.g., fast long codas vs. slow short codas) rather than a biomechanical tempo-length trade-off.
- **Next decisive test:** Test click-count vs. mean-ICI trade-off within single known callers across independent encounters.

## Reproduction

```bash
python3 -I experiments/s02-nclicks-vs-mean-ici/score.py --self-test
python3 -I experiments/s02-nclicks-vs-mean-ici/score.py --data-dir "$D" --json-out "$D/t4185.json"
python3 -I experiments/s02-nclicks-vs-mean-ici/check.py --data-dir "$D" --score-json "$D/t4185.json"
```
