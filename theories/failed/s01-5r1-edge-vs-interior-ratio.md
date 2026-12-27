# T-4182 · Edge vs. interior interval ratio in Dominica 5R1 regular codas (S01) (NOT_SUPPORTED)

- **Status:** `NOT_SUPPORTED` (Stage 2; failed pre-registered `p < 0.01` & `U >= 6` same-sign gate across `P1` and `G1`–`G4`; zero listener claim; reused `S01`)
- **PR:** [#4182](https://github.com/DenisSergeevitch/whales2human/pull/4182)
- **Frozen plan:** [`experiments/s01-5r1-edge-vs-interior-ratio/plan.md`](../../experiments/s01-5r1-edge-vs-interior-ratio/plan.md) (committed in `19214fe3e` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/s01-5r1-edge-vs-interior-ratio/score.py) · [`check.py`](../../experiments/s01-5r1-edge-vs-interior-ratio/check.py) (`CHECK_PASS max_diff=3.469e-18`)
- **Dataset & earlier looks:** Reused `S01` (`DominicaCodas.csv`, SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, 8,719 codas; Sharma et al. 2024, Project CETI / Dominica Sperm Whale Project). Earlier looks: W01, W04, T-2631, T-3074, T-4080–T-4084, T-4126–T-4130, T-4158–T-4162.

## Plain-language summary

Following up `T-4130`, within strictly regular `5R1` 5-click codas (`nClicks == 5`, 4 intervals) in reused `S01`, does `ln(mean(ICI1, ICI4) / mean(ICI2, ICI3))` differ systematically from zero across recording dates? Across `58` qualifying dates (`1459` `5R1` codas), `P1` is **`-0.0182`** (`20/58` positive dates, `p = 0.0631`, 95% CI `[-0.0367, 0.0005]`). Guards: `G1` `-0.0081` (`U=46`, `p=0.3654`), `G2` `-0.0098` (`U=10`, `p=0.4751`), `G3` `-0.0229` (`U=57`, `p=0.0184`), `G4` `-0.0182` (`U=58`, `p=0.0675`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Codas | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All `5R1` codas with 4 positive ICIs (`>= 6` codas/date).) | 58 | 1459 | `-0.0182` | `0.0631` | `20/58` | `[-0.0367, 0.0005]` |
| **`G1`** (High-sample dates only (`>= 10` codas/date).) | 46 | 1369 | `-0.0081` | `0.3654` | `18/46` | `[-0.0259, 0.0085]` |
| **`G2`** (Clustered by social `Unit` (excluding empty/`UNK`).) | 10 | 1510 | `-0.0098` | `0.4751` | `3/10` | `[-0.0342, 0.0162]` |
| **`G3`** (Trimmed duration `0.3 <= Duration <= 1.5` s (`>= 6` codas/date).) | 57 | 1399 | `-0.0229` | `0.0184` | `19/57` | `[-0.0411, -0.0046]` |
| **`G4`** (Known social units only (`Unit` non-empty and `!= 'UNK'`, by date).) | 58 | 1459 | `-0.0182` | `0.0675` | `20/58` | `[-0.0369, 0.0005]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Coda-type classification edges (borderline `1+4` or `4+1` codas grouped into `5R1`) or social-unit variation (`G2`).
- **Next decisive test:** Test edge-vs-interior lengthening within regular 5-click codas across independent Pacific and Mediterranean clans.

## Reproduction

```bash
python3 -I experiments/s01-5r1-edge-vs-interior-ratio/score.py --self-test
python3 -I experiments/s01-5r1-edge-vs-interior-ratio/score.py --data-dir "$D" --json-out "$D/t4182.json"
python3 -I experiments/s01-5r1-edge-vs-interior-ratio/check.py --data-dir "$D" --score-json "$D/t4182.json"
```
