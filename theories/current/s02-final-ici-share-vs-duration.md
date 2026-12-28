# T-4466 · Closing interval share (ICI_last / sum(ICIs)) vs. total coda duration in Pacific codas (S02)

- **Verdict:** `SUPPORTED` (Stage 3; coda interval structure; zero listener or next-move claim; reused catalogue)
- **PR:** [#4466](https://github.com/DenisSergeevitch/whales2human/pull/4466)
- **Frozen plan:** [`experiments/s02-final-ici-share-vs-duration/plan.md`](../../experiments/s02-final-ici-share-vs-duration/plan.md) (committed in `a2e6999d4b` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s02-final-ici-share-vs-duration/score.py) · [`check.py`](../../experiments/s02-final-ici-share-vs-duration/check.py) (pure Python stdlib, `CHECK_PASS max_diff=1.110e-16`)

## Plain-language summary

Across named-clan Pacific codas (`>= 4` clicks, complete `ICI1`–`ICI30` matching `nclicks`) in `S02`, does the closing interval's share `ICI_last / sum(ICIs)` correlate with total coda duration? Across `126` qualifying dates (`13150` items), `P1` averages **`-0.4243`** (`24/126` positive, `p = 0.0001`, 95% CI `[-0.4944, -0.3529]`). Guards: `G1` `-0.4718` (`U=115`, `p=0.0001`), `G2` `-0.2646` (`U=19`, `p=0.0013`), `G3` `-0.6967` (`U=50`, `p=0.0001`), `G4` `-0.1998` (`U=50`, `p=0.0027`). Outcome: **`SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Items | `mean_stat` | `p_val` | Pos units | 95% CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (P1 (Named clans, complete dates)) | 126 | 13150 | `-0.4243` | `0.0001` | `24/126` | `[-0.4944, -0.3529]` |
| **`G1`** (G1 (Dense dates >= 20 codas)) | 115 | 13000 | `-0.4718` | `0.0001` | `17/115` | `[-0.5345, -0.4032]` |
| **`G2`** (G2 (Location-grouped `(loc, date)`)) | 19 | 13150 | `-0.2646` | `0.0013` | `6/19` | `[-0.3908, -0.1398]` |
| **`G3`** (G3 (`REG` clan only)) | 50 | 8224 | `-0.6967` | `0.0001` | `0/50` | `[-0.7488, -0.6390]` |
| **`G4`** (G4 (`SH` clan only)) | 50 | 2643 | `-0.1998` | `0.0027` | `18/50` | `[-0.3157, -0.0798]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** Reused coda catalogue (`S02`) without individual caller IDs or synchronized movement.
- **Next decisive test:** Replicate on an independent acoustic-tag coda dataset with verified caller identity.

## Reproduction

```bash
python3 -I experiments/s02-final-ici-share-vs-duration/score.py --self-test
python3 -I experiments/s02-final-ici-share-vs-duration/score.py --data-dir "$D" --json-out "$D/t4466.json"
python3 -I experiments/s02-final-ici-share-vs-duration/check.py --data-dir "$D" --score-json "$D/t4466.json"
```
