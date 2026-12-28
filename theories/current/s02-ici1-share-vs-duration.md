# T-4465 · Opening interval share (ICI1 / sum(ICIs)) vs. total coda duration in Pacific codas (S02)

- **Verdict:** `SUPPORTED` (Stage 3; coda interval structure; zero listener or next-move claim; reused catalogue)
- **PR:** [#4465](https://github.com/DenisSergeevitch/whales2human/pull/4465)
- **Frozen plan:** [`experiments/s02-ici1-share-vs-duration/plan.md`](../../experiments/s02-ici1-share-vs-duration/plan.md) (committed in `b6281be7b4` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s02-ici1-share-vs-duration/score.py) · [`check.py`](../../experiments/s02-ici1-share-vs-duration/check.py) (pure Python stdlib, `CHECK_PASS max_diff=5.551e-17`)

## Plain-language summary

Across named-clan Pacific codas (`>= 4` clicks, complete `ICI1`–`ICI30` matching `nclicks`) in `S02`, does the opening interval's share `ICI1 / sum(ICIs)` correlate with total coda duration? Across `126` qualifying dates (`13150` items), `P1` averages **`-0.4788`** (`11/126` positive, `p = 0.0001`, 95% CI `[-0.5314, -0.4248]`). Guards: `G1` `-0.4887` (`U=115`, `p=0.0001`), `G2` `-0.3896` (`U=19`, `p=0.0001`), `G3` `-0.6521` (`U=50`, `p=0.0001`), `G4` `-0.4508` (`U=50`, `p=0.0001`). Outcome: **`SUPPORTED`**.

## Observed results vs. pre-registered guards

| Spec | Units | Items | `mean_stat` | `p_val` | Pos units | 95% CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (P1 (Named clans, complete dates)) | 126 | 13150 | `-0.4788` | `0.0001` | `11/126` | `[-0.5314, -0.4248]` |
| **`G1`** (G1 (Dense dates >= 20 codas)) | 115 | 13000 | `-0.4887` | `0.0001` | `10/115` | `[-0.5427, -0.4313]` |
| **`G2`** (G2 (Location-grouped `(loc, date)`)) | 19 | 13150 | `-0.3896` | `0.0001` | `0/19` | `[-0.4615, -0.3101]` |
| **`G3`** (G3 (`REG` clan only)) | 50 | 8224 | `-0.6521` | `0.0001` | `0/50` | `[-0.6991, -0.6004]` |
| **`G4`** (G4 (`SH` clan only)) | 50 | 2643 | `-0.4508` | `0.0001` | `2/50` | `[-0.5147, -0.3860]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** Reused coda catalogue (`S02`) without individual caller IDs or synchronized movement.
- **Next decisive test:** Replicate on an independent acoustic-tag coda dataset with verified caller identity.

## Reproduction

```bash
python3 -I experiments/s02-ici1-share-vs-duration/score.py --self-test
python3 -I experiments/s02-ici1-share-vs-duration/score.py --data-dir "$D" --json-out "$D/t4465.json"
python3 -I experiments/s02-ici1-share-vs-duration/check.py --data-dir "$D" --score-json "$D/t4465.json"
```
