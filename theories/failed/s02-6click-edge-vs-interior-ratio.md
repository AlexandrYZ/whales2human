# T-4461 · Edge vs. interior interval ratio in 6-click Pacific codas (S02)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; coda interval structure; zero listener or next-move claim; reused catalogue)
- **PR:** [#4461](https://github.com/DenisSergeevitch/whales2human/pull/4461)
- **Frozen plan:** [`experiments/s02-6click-edge-vs-interior-ratio/plan.md`](../../experiments/s02-6click-edge-vs-interior-ratio/plan.md) (committed in `10a1a6fcd5` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s02-6click-edge-vs-interior-ratio/score.py) · [`check.py`](../../experiments/s02-6click-edge-vs-interior-ratio/check.py) (pure Python stdlib, `CHECK_PASS max_diff=5.551e-17`)

## Plain-language summary

In 6-click named-clan Pacific codas (`nclicks == 6`, `len(icis) == 5`) in `S02`, is the log edge-to-interior interval ratio `ln(((ICI1 + ICI5) / 2) / ((ICI2 + ICI3 + ICI4) / 3))` systematically nonzero across recording dates? Across `82` qualifying dates (`1919` items), `P1` averages **`0.1840`** (`67/82` positive, `p = 0.0001`, 95% CI `[0.1376, 0.2315]`). Guards: `G1` `0.2659` (`U=34`, `p=0.0001`), `G2` `0.2460` (`U=18`, `p=0.0003`), `G3` `0.0242` (`U=37`, `p=0.0129`), `G4` `0.1951` (`U=22`, `p=0.0001`). Outcome: **`NOT_SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Items | `mean_stat` | `p_val` | Pos units | 95% CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (P1 (Named clans, complete dates)) | 82 | 1919 | `0.1840` | `0.0001` | `67/82` | `[0.1376, 0.2315]` |
| **`G1`** (G1 (Dense dates >= 20 codas)) | 34 | 1422 | `0.2659` | `0.0001` | `30/34` | `[0.1859, 0.3499]` |
| **`G2`** (G2 (Location-grouped `(loc, date)`)) | 18 | 1914 | `0.2460` | `0.0003` | `15/18` | `[0.1519, 0.3509]` |
| **`G3`** (G3 (`REG` clan only)) | 37 | 834 | `0.0242` | `0.0129` | `25/37` | `[0.0068, 0.0443]` |
| **`G4`** (G4 (`SH` clan only)) | 22 | 288 | `0.1951` | `0.0001` | `20/22` | `[0.1246, 0.2776]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** Reused coda catalogue (`S02`) without individual caller IDs or synchronized movement.
- **Next decisive test:** Replicate on an independent acoustic-tag coda dataset with verified caller identity.

## Reproduction

```bash
python3 -I experiments/s02-6click-edge-vs-interior-ratio/score.py --self-test
python3 -I experiments/s02-6click-edge-vs-interior-ratio/score.py --data-dir "$D" --json-out "$D/t4461.json"
python3 -I experiments/s02-6click-edge-vs-interior-ratio/check.py --data-dir "$D" --score-json "$D/t4461.json"
```
