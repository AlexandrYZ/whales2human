# T-2983 · Interior vs. edge timing variability asymmetry does not hold universally across all coda types in three oceans (`S02`, `S782M`, `S01`)

- **Verdict:** `NOT_SUPPORTED` (Stage 2; zero listener claim — primary `P1` fails in `2/3` independent oceans, though the `G2` `even`-coda guard turns consistently negative in all four tables)
- **PR:** [#2983](https://github.com/DenisSergeevitch/whales2human/pull/2983)
- **Frozen plan:** [`experiments/cross-ocean-coda-interior-vs-edge-var/plan.md`](../../experiments/cross-ocean-coda-interior-vs-edge-var/plan.md)
- **Scorer & independent verifier:** [`score.py`](../../experiments/cross-ocean-coda-interior-vs-edge-var/score.py) · [`check.py`](../../experiments/cross-ocean-coda-interior-vs-edge-var/check.py) (pure Python stdlib, max diff `2.567e-16`)
- **Datasets:** Three independent oceans (`S02` Pacific `pacific_coda_data.csv`, `S782M` Mediterranean `med.csv` `clean`, `S01` Dominica `DominicaCodas.csv`) plus the overlapping single-wearer focal DTAG view (`S19A` `S19A.csv`, never double-counted with `S01`); all SHA-256 verified at runtime.

## Plain-language summary

Inside a sperm whale coda with at least 5 clicks (`m >= 4` inter-click intervals), are the middle (interior) intervals more tightly locked than the first and last (edge) intervals (`v_c < 0`), or vice versa (`v_c > 0`)? Across all qualifying `(date, group, coda_type, m)` cells (`n >= 10` codas) in the frozen primary test (`P1`), **no universal asymmetry holds across the three independent oceans**: the Pacific (`S02`, `118` days, `10,117` codas) is flat (`v_mean = +0.0022`, `p_day = 0.9283`), the Mediterranean (`S782M` `clean`, `10` days, `276` codas) is null (`+0.0741`, `p_day = 0.4124`), and only Dominica (`S01`, `75` days, `6,259` codas) shows tighter interior timing (`-0.1219`, `p_day = 0.0001`; overlapping single-wearer `S19A`: `-0.0524`, `p_day = 0.6867`). Strikingly, the `G2`/`G3` split reveals why `P1` cancels in the Pacific and Mediterranean: when restricted to **`even` codas (`G2`)**, all four tables turn negative (`S02 -0.0652`, `p = 0.0392`; `S01 -0.1756`, `p = 0.0002`; `S782M -0.3399`, `0/2` pos; `S19A -0.3474`, `p = 0.0627`), whereas **`uneven` codas (`G3`)** flip positive in `S02` (`+0.0404`) and `S782M` (`+0.1749`).

## Observed results vs. guards

`v_c = ln(mean_interior(SD(ln ICI_k)) / mean_edge(SD(ln ICI_k)))` (`ddof = 1`; negative = interior intervals less variable than edge intervals). `S19A` overlaps `S01` and is reported separately as a single-wearer check, never pooled into the 3-ocean decision.

| Spec | Dataset | Days | Cells | Codas | `v_mean` | `p_day` | Pos days | 95% day-boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (primary)** | `S02` (Pacific) | 118 | 331 | 10,117 | `+0.0022` | `0.9283` | `55/118` | `[-0.0415, +0.0513]` |
| **`P1` (primary)** | `S782M` (Med `clean`) | 10 | 17 | 276 | `+0.0741` | `0.4124` | `7/10` | `[-0.0948, +0.2213]` |
| **`P1` (primary)** | `S01` (Dominica) | 75 | 140 | 6,259 | `-0.1219` | `0.0001` | `22/75` | `[-0.1722, -0.0746]` |
| **`P1` (overlap)** | `S19A` (Dom. focal) | 12 | 20 | 494 | `-0.0524` | `0.6867` | `3/12` | `[-0.2365, +0.1828]` |
| **`G1` (`min > 50 ms`)** | `S02` / `S782M` / `S01` / `S19A` | 104 / 5 / 75 / 12 | 281 / 8 / 135 / 20 | 9,250 / 131 / 6,154 / 492 | `+0.0020` / `-0.2198` / `-0.1186` / `-0.0493` | `0.9328` / `0.1258` / `0.0001` / `0.6925` | `49/104` / `1/5` / `22/75` / `3/12` | see JSON |
| **`G2` (`even` only)** | `S02` / `S782M` / `S01` / `S19A` | 67 / 2 / 47 / 6 | 164 / 3 / 62 / 7 | 6,532 / 41 / 2,050 / 163 | `-0.0652` / `-0.3399` / `-0.1756` / `-0.3474` | `0.0392` / `0.5048` / `0.0002` / `0.0627` | `24/67` / `0/2` / `13/47` / `1/6` | see JSON |
| **`G3` (`uneven` only)** | `S02` / `S782M` / `S01` / `S19A` | 70 / 9 / 52 / 9 | 167 / 14 / 78 / 13 | 3,585 / 235 / 4,209 / 331 | `+0.0404` / `+0.1749` / `-0.0926` / `+0.0424` | `0.2613` / `0.0598` / `0.0010` / `0.8655` | `39/70` / `8/9` / `14/52` / `2/9` | see JSON |
| **`G4` (`IQR` scale)** | `S02` / `S782M` / `S01` / `S19A` | 118 / 10 / 75 / 12 | 331 / 17 / 140 / 20 | 10,117 / 276 / 6,259 / 494 | `+0.0001` / `+0.0876` / `-0.1191` / `-0.0614` | `0.9965` / `0.3906` / `0.0003` / `0.5751` | `55/118` / `6/10` / `24/75` / `3/12` | see JSON |

## Strongest limitation & next decisive test

- **Strongest limitation:** Pooling `even` and `uneven` coda types in `P1` mixes structurally homogeneous regular rhythms with extended-pause codas where a single long gap sits at an edge or interior position; additionally, `S782M` has only `2` qualifying `even`-coda days (`41` codas).
- **Next decisive test:** Pre-register a targeted test restricted specifically to regular/`even` codas (`m >= 4`) decomposing first-interval (`k = 1`) vs. final-interval (`k = m`) excess variance separately across independent ocean repertoires (e.g., `S02`, `S01`, and `S28V` Caribbean islands).

## Reproduction

```bash
python experiments/cross-ocean-coda-interior-vs-edge-var/score.py --self-test
python experiments/cross-ocean-coda-interior-vs-edge-var/score.py --data-dir /path/to/coda_data --json-out t2983.json
python experiments/cross-ocean-coda-interior-vs-edge-var/check.py --data-dir /path/to/coda_data --score-json t2983.json
```
