# T-2984 · Consecutive same-type codas show strong lag-1 tempo persistence across all three oceans and survive linear detrending (`S02`, `S782M`, `S01`, `S19A`)

- **Verdict:** `CROSS_OCEAN_TEMPO_PERSISTENT` (Stage 2; zero listener claim)
- **PR:** [#2984](https://github.com/DenisSergeevitch/whales2human/pull/2984)
- **Frozen plan:** [`experiments/cross-ocean-coda-tempo-lag1-autocorr/plan.md`](../../experiments/cross-ocean-coda-tempo-lag1-autocorr/plan.md)
- **Scorer & independent verifier:** [`score.py`](../../experiments/cross-ocean-coda-tempo-lag1-autocorr/score.py) · [`check.py`](../../experiments/cross-ocean-coda-tempo-lag1-autocorr/check.py) (pure Python stdlib, max diff `2.220e-16`)
- **Datasets:** Three independent oceans (`S02` Pacific `pacific_coda_data.csv`, `S782M` Mediterranean `med.csv` `clean`, `S01` Dominica `DominicaCodas.csv`) plus the overlapping chronological single-wearer focal DTAG view (`S19A` `S19A.csv`, never double-counted with `S01`); all SHA-256 verified at runtime.

## Plain-language summary

When a sperm whale (or group) emits a sequence of codas of the same type on the same day, does the overall tempo (`ln(Duration)`) of one coda predict the tempo of the immediately following coda? Using the exact permutation-bias-corrected lag-1 autocorrelation (`adj_raw = r_1 + 1/n`, whose exact expectation under random ordering is `0`), consecutive same-type codas show strong, universal positive tempo persistence across all three independent oceans: Pacific `S02` (**`+0.2047`**, `147/162` days positive, `p_day = 0.0001`), Mediterranean `S782M` `clean` (**`+0.2532`**, `49/58` days positive, `p_day = 0.0001`), and Dominica `S01` (**`+0.3959`**, `75/81` days positive, `p_day = 0.0001`). In the overlapping single-wearer focal DTAG dataset `S19A` sorted strictly by ascending `TsTo`, tempo persistence is even stronger (**`+0.5573`**, `12/12` days positive, `p_day = 0.0005`). Crucially, removing a within-cell linear trend (`G1`) leaves strong local neighbor-to-neighbor tempo persistence intact across every dataset (permutation-centered `perm_det`: `S02 +0.1655`, `S782M +0.1702`, `S01 +0.3581`, `S19A +0.5154`, all `p <= 0.0005`), and the effect holds across `min_ICI > 50 ms` (`G2`), `even` (`G3`), and `uneven` (`G4`) codas.

## Observed results vs. guards

Note on ordering: `S19A` is strictly chronological single-wearer (`TsTo`), `S01` is ordered by recording sequence (`codaNUM2018`), `S782M` by `(file, codanum)`, and `S02` by file order (not guaranteed strictly wall-clock chronological). `S19A` overlaps `S01` and is reported separately, never pooled into the 3-ocean decision.

| Spec | Dataset | Days | Cells | Codas | `r_mean` | `p_day` | Pos days | 95% day-boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (raw `r_1 + 1/n`)** | `S02` (Pacific) | 162 | 509 | 14,886 | `+0.2047` | `0.0001` | `147/162` | `[+0.1801, +0.2294]` |
| **`P1` (raw `r_1 + 1/n`)** | `S782M` (Med `clean`) | 58 | 138 | 2,936 | `+0.2532` | `0.0001` | `49/58` | `[+0.1892, +0.3180]` |
| **`P1` (raw `r_1 + 1/n`)** | `S01` (Dominica) | 81 | 164 | 6,914 | `+0.3959` | `0.0001` | `75/81` | `[+0.3384, +0.4550]` |
| **`P1` (overlap, `TsTo`)** | `S19A` (Dom. focal) | 12 | 22 | 523 | `+0.5573` | `0.0005` | `12/12` | `[+0.4347, +0.6804]` |
| **`G1` (detrended, `perm_det`)** | `S02` / `S782M` / `S01` / `S19A` | 162 / 58 / 81 / 12 | 509 / 138 / 164 / 22 | 14,886 / 2,936 / 6,914 / 523 | `+0.1655` / `+0.1702` / `+0.3581` / `+0.5154` | `0.0001` / `0.0001` / `0.0001` / `0.0005` | `141/162` / `44/58` / `74/81` / `12/12` | analytic `+0.1052` / `+0.1065` / `+0.3038` / `+0.4558` |
| **`G2` (`min > 50 ms`)** | `S02` / `S782M` / `S01` / `S19A` | 156 / 40 / 81 / 12 | 446 / 90 / 159 / 22 | 13,695 / 2,040 / 6,800 / 521 | `+0.2050` / `+0.3392` / `+0.3903` / `+0.5558` | `0.0001` / `0.0001` / `0.0001` / `0.0005` | `139/156` / `36/40` / `75/81` / `12/12` | see JSON |
| **`G3` (`even` only)** | `S02` / `S782M` / `S01` / `S19A` | 120 / 17 / 51 / 6 | 251 / 23 / 69 / 9 | 8,875 / 283 / 2,370 / 192 | `+0.2309` / `+0.1737` / `+0.3626` / `+0.4541` | `0.0001` / `0.0085` / `0.0001` / `0.0315` | `108/120` / `13/17` / `45/51` / `6/6` | see JSON |
| **`G4` (`uneven` only)** | `S02` / `S782M` / `S01` / `S19A` | 98 / 54 / 57 / 9 | 258 / 115 / 95 / 13 | 6,011 / 2,653 / 4,544 / 331 | `+0.1681` / `+0.2805` / `+0.4532` / `+0.6523` | `0.0001` / `0.0001` / `0.0001` / `0.0042` | `81/98` / `47/54` / `55/57` / `9/9` | see JSON |

## Strongest limitation & next decisive test

- **Strongest limitation:** `S02` and `S782M` lack exact inter-coda wall-clock timestamps (relying on file/catalogue order) and pool multiple whales per group, so those two oceans blend single-whale bout inertia with multi-whale vocal exchange; however, the strictly chronological single-wearer `S19A` focal tags (`+0.5573` raw, `+0.5154` detrended) confirm that strong tempo persistence is present within a single whale's own stream.
- **Next decisive test:** Using timestamped multi-tag dialogues (`S19A` + `S06`), separate within-caller tempo inertia (`self -> self` lag-1 autocorrelation) from cross-caller tempo accommodation (`caller A -> caller B` given `B`'s own prior tempo) as a function of inter-coda gap `dt`.

## Reproduction

```bash
python experiments/cross-ocean-coda-tempo-lag1-autocorr/score.py --self-test
python experiments/cross-ocean-coda-tempo-lag1-autocorr/score.py --data-dir /path/to/coda_data --json-out t2984.json
python experiments/cross-ocean-coda-tempo-lag1-autocorr/check.py --data-dir /path/to/coda_data --score-json t2984.json
```
