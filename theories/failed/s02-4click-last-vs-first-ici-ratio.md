# T-4463 · Closing vs. opening interval ratio ln(ICI3 / ICI1) in 4-click Pacific codas (S02)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; coda interval structure; zero listener or next-move claim; reused catalogue)
- **PR:** [#4463](https://github.com/DenisSergeevitch/whales2human/pull/4463)
- **Frozen plan:** [`experiments/s02-4click-last-vs-first-ici-ratio/plan.md`](../../experiments/s02-4click-last-vs-first-ici-ratio/plan.md) (committed in `4013317d37` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s02-4click-last-vs-first-ici-ratio/score.py) · [`check.py`](../../experiments/s02-4click-last-vs-first-ici-ratio/check.py) (pure Python stdlib, `CHECK_PASS max_diff=5.551e-17`)

## Plain-language summary

In 4-click named-clan Pacific codas (`nclicks == 4`, `len(icis) == 3`) in `S02`, is `ln(ICI3 / ICI1)` systematically nonzero across recording dates and locations? Across `65` qualifying dates (`1553` items), `P1` averages **`0.4199`** (`52/65` positive, `p = 0.0001`, 95% CI `[0.3001, 0.5459]`). Guards: `G1` `0.3508` (`U=26`, `p=0.0012`), `G2` `0.3592` (`U=16`, `p=0.0048`), `G3` `0.1333` (`U=10`, `p=0.0539`), `G4` `0.4072` (`U=34`, `p=0.0001`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Items | `mean_stat` | `p_val` | Pos units | 95% CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (P1 (Named clans, complete dates)) | 65 | 1553 | `0.4199` | `0.0001` | `52/65` | `[0.3001, 0.5459]` |
| **`G1`** (G1 (Dense dates >= 20 codas)) | 26 | 1104 | `0.3508` | `0.0012` | `18/26` | `[0.1698, 0.5342]` |
| **`G2`** (G2 (Location-grouped `(loc, date)`)) | 16 | 1548 | `0.3592` | `0.0048` | `13/16` | `[0.1650, 0.5648]` |
| **`G3`** (G3 (`REG` clan only)) | 10 | 118 | `0.1333` | `0.0539` | `7/10` | `[0.0318, 0.2449]` |
| **`G4`** (G4 (`SH` clan only)) | 34 | 811 | `0.4072` | `0.0001` | `30/34` | `[0.2523, 0.5554]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** Reused coda catalogue (`S02`) without individual caller IDs or synchronized movement.
- **Next decisive test:** Replicate on an independent acoustic-tag coda dataset with verified caller identity.

## Reproduction

```bash
python3 -I experiments/s02-4click-last-vs-first-ici-ratio/score.py --self-test
python3 -I experiments/s02-4click-last-vs-first-ici-ratio/score.py --data-dir "$D" --json-out "$D/t4463.json"
python3 -I experiments/s02-4click-last-vs-first-ici-ratio/check.py --data-dir "$D" --score-json "$D/t4463.json"
```
