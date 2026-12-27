# T-4160 · Permutation-referenced lag-1 coda tempo (mean ICI) persistence across four ocean catalogues (Exploratory)

- **Status:** **Exploratory descriptive pattern across four reused ocean catalogues** (Stage 2; permutation-referenced lag-1 persistence met `p < 0.01` & `U >= 6` with consistent sign in all four catalogues; zero listener or causation claim — adjacent rows can be the same caller)
- **PR:** [#4160](https://github.com/DenisSergeevitch/whales2human/pull/4160)
- **Frozen plan:** [`experiments/cross-ocean-seq-mean-ici-lag1-perm/plan.md`](../../experiments/cross-ocean-seq-mean-ici-lag1-perm/plan.md) (committed in `8e5d56e30` before scoring)
- **Scorer & stdlib verifier:** [`score.py`](../../experiments/cross-ocean-seq-mean-ici-lag1-perm/score.py) · [`check.py`](../../experiments/cross-ocean-seq-mean-ici-lag1-perm/check.py) (`CHECK_PASS counts_exact=True`)
- **Datasets & earlier looks:** Reuses `S02` (Pacific), `S782M` (Mediterranean `clean`, excluding 33 `T-3340` duplicates), `S01` (Dominica), and `S03` (2023 Galápagos). Earlier looks: W01, W04, T-1852, T-2631, T-3340, T-4080–T-4084, T-4126–T-4130.

## Plain-language summary

Along the sequential coda order within each recording date across four ocean catalogues (`S02`, `S782M` clean+deduped, `S01`, `S03`), does mean inter-click interval (`sum(ICIs) / len(ICIs)`) show positive lag-1 Spearman persistence above 200 within-date permutations? Excess lag-1 Spearman persistence above 200 within-date permutations: `S02` `0.3205` (`U=226`, `p=0.0001`), `S782M` `0.5086` (`U=80`, `p=0.0001`), `S01` `0.6215` (`U=95`, `p=0.0001`), `S03` `0.2293` (`U=23`, `p=0.0003`). Outcome: **`Exploratory`**.

## Observed results across ocean catalogues

| Catalogue | Dates | Lag-1 pairs | `mean_excess_rho` | `p_val` | Pos dates | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`S02`** | 226 | 23772 | `0.3205` | `0.0001` | `206/226` | `[0.2880, 0.3515]` |
| **`S782M`** | 80 | 4660 | `0.5086` | `0.0001` | `79/80` | `[0.4550, 0.5616]` |
| **`S01`** | 95 | 8579 | `0.6215` | `0.0001` | `95/95` | `[0.5836, 0.6591]` |
| **`S03`** | 23 | 662 | `0.2293` | `0.0003` | `21/23` | `[0.1463, 0.3111]` |

## Strongest competing explanation & next decisive test

- **Strongest competing explanation:** Bout-level behavioral state or single-caller repetition across adjacent catalogue rows.
- **Next decisive test:** Decompose sequential tempo persistence into same-caller vs. different-caller transitions on new dual-tag encounters.

## Reproduction

```bash
python3 -I experiments/cross-ocean-seq-mean-ici-lag1-perm/score.py --self-test
python3 -I experiments/cross-ocean-seq-mean-ici-lag1-perm/score.py --data-dir "$D" --json-out "$D/t4160.json"
python3 -I experiments/cross-ocean-seq-mean-ici-lag1-perm/check.py --data-dir "$D" --score-json "$D/t4160.json"
```
