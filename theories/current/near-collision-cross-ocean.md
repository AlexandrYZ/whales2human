# Cross-ocean replication and place/unit/contamination audit of same-date near-collisions (T-2020)

NEW · @lebedevilya with Antigravity · 2026-12-25

**Verdict:** `REPLICATED_WITH_RESIDUAL` (2/3 corpora replicate at `BASE`: `S782M` = True, `S01` = True, `S03` = False; robust residuals remain under finest conditioning in `S782M_PLUS_LOC_UNIT` and `S01_PLUS_UNIT_IDN`, though `HEL`-only `socunit` conditioning in `S782M` attenuates the Hellenic excess by 86.1% to `p = 0.454`).

## Question

Does the same-date `<= 2 ms` coda near-collision excess reported in [T-2020](s02-collision.md) ([#2020](https://github.com/DenisSergeevitch/whales2human/pull/2020)) on S02 Pacific codas replicate across three independent ocean-basin coda catalogues — Mediterranean [S782M](../../SOURCES.md#s782m-mediterranean-dialects), Eastern Caribbean [S01](../../SOURCES.md#s01-dominica-dialogues), and Galápagos 2023 [S03](../../SOURCES.md#s03-galapagos-codas) — and how much of the excess is accounted for by location (`loc`), social unit (`socunit` / `Unit`), individual identity (`IDN`), or contamination (`codacontam`)?

As in T-2020, a near-collision means every corresponding inter-click interval (ICI) differs by at most 0.002 s inclusive. It is a catalogue collision audit and does not establish that either row is a copy, false mark, or annotation error.

## Pre-registered protocol and inputs

The selection rules, panel keys, 999 panel-wise date-label permutations (fixed seed `20261225`), exact permutation expectation, leave-one-date-out bounds, and verdict rule were frozen in [plan.md](../../experiments/near-collision-cross-ocean/plan.md) at standalone commit `ab9c49189` (`ab9c4918989fdfcffd43692aea30d887cb82c60f`) before any scoring code was written or executed. All three CSVs were verified against pinned SHA-256 digests and kept outside Git:

| Source | File | Pinned SHA-256 | Total rows | Admitted | Excluded | Max ICI decimal places (admitted) |
| --- | --- | --- | ---: | ---: | --- | --- |
| [S782M](../../SOURCES.md#s782m-mediterranean-dialects) | `data_MedSpermWhales_AnalysedCodas.csv` | `67148f6eed6d8373…` | 5,291 | 5,286 | `{'ici': 5}` | 2 dp: 2, 3 dp: 1,240, 5 dp: 46, 6 dp: 847, 7 dp: 2,828, 8 dp: 33, 9 dp: 290 |
| [S01](../../SOURCES.md#s01-dominica-dialogues) | `DominicaCodas.csv` | `53dd44fbfb0040da…` | 8,719 | 6,766 | `{'date': 1922, 'ici': 19, 'nclicks': 12}` | 2 dp: 1, 3 dp: 2,118, 4 dp: 2,798, 6 dp: 45, 7 dp: 1,804 |
| [S03](../../SOURCES.md#s03-galapagos-codas) | `codasp.galapagos.20260423.csv` | `7836c5e6c051927f…` | 687 | 652 | `{'ici': 7, 'nclicks': 28}` | 7 dp: 9, 8 dp: 402, 9 dp: 241 |

## Primary pre-registered results

| Specification | Retained rows | Panels | Dates | Near / Eligible pairs | Observed | Exact null | Excess | One-sided `p` | LODO excess range (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S782M_BASE` | 3,762 | 312 | 88 | 114 / 3,137 | 3.634% | 2.363% | +1.271 pp | `0.001` | [+1.016, +1.428] |
| `S782M_PLUS_LOC` | 3,560 | 316 | 87 | 110 / 3,104 | 3.544% | 2.413% | +1.130 pp | `0.001` | [+0.909, +1.332] |
| `S782M_PLUS_LOC_UNIT` | 2,715 | 274 | 76 | 98 / 2,706 | 3.622% | 2.719% | +0.902 pp | `0.002` | [+0.695, +1.208] |
| `S782M_CLEAN_BASE` | 3,538 | 293 | 87 | 112 / 2,983 | 3.755% | 2.533% | +1.221 pp | `0.001` | [+0.979, +1.388] |
| `S782M_CLEAN_PLUS_LOC` | 3,355 | 296 | 86 | 108 / 2,952 | 3.659% | 2.566% | +1.093 pp | `0.001` | [+0.856, +1.294] |
| `S782M_CLEAN_PLUS_LOC_UNIT` | 2,569 | 260 | 74 | 97 / 2,568 | 3.777% | 2.919% | +0.858 pp | `0.002` | [+0.661, +1.188] |
| `S782M_CONTAM_BASE` | 24 | 6 | 7 | 1 / 7 | 14.286% | 8.163% | +6.122 pp | `0.482` | [-3.968, +9.921] |
| `S01_BASE` | 5,516 | 307 | 86 | 108 / 12,876 | 0.839% | 0.327% | +0.511 pp | `0.001` | [+0.448, +0.684] |
| `S01_PLUS_UNIT` | 3,998 | 454 | 85 | 100 / 9,779 | 1.023% | 0.685% | +0.338 pp | `0.001` | [+0.298, +0.476] |
| `S01_PLUS_UNIT_IDN` | 2,957 | 415 | 82 | 80 / 6,095 | 1.313% | 0.940% | +0.372 pp | `0.001` | [+0.318, +0.461] |
| `S03_BASE` | 204 | 42 | 21 | 4 / 112 | 3.571% | 1.689% | +1.882 pp | `0.034` | [+1.026, +2.342] |

### Key findings from the primary specifications

1. **Cross-ocean replication at `BASE` (2/3 pass the pre-registered `p <= 0.01` & LODO `> 0` gate):** `S782M_BASE` replicates T-2020 cleanly (114/3,137, 3.634% vs 2.363% exact null, **+1.271 pp**, `p = 0.001`, LODO `[+1.016, +1.428]` pp; top date `2007-08-03` holds 14.0% of hits). `S01_BASE` also replicates (108/12,876, 0.839% vs 0.327%, **+0.511 pp**, `p = 0.001`, LODO `[+0.448, +0.684]` pp; top date `2010-02-03` holds 13.9% of hits). `S03_BASE` (high-precision 7–9 decimal places, small sample of 112 pairs across 21 dates) is positive in the same direction (4/112, 3.571% vs 1.689%, **+1.882 pp**, LODO `[+1.026, +2.342]` pp), but `p = 0.034` does not clear the pre-registered `p <= 0.01` threshold.
2. **Contamination (`clean` vs `contam`) in `S782M` does not drive the excess:** Restricting `S782M` to `codacontam == "clean"` (4,878 rows) leaves the excess virtually unchanged: `S782M_CLEAN_BASE` gives **+1.221 pp** (`p = 0.001`) and `S782M_CLEAN_PLUS_LOC_UNIT` gives **+0.858 pp** (`p = 0.002`). The `contam` subset (`S782M_CONTAM_BASE`, 408 admitted rows) yields only 1/7 pairs (`p = 0.482`).

## Matched-sample place, social-unit, and identity audits

To separate panel-key conditioning from row-attrition effects, each finer panel's retained rows were merged back into the coarser key(s) on the exact same row set:

| Matched audit | Fine spec excess (`p`) | Merged intermediate (`p`) | Merged `BASE` (`p`) | Attenuation vs `BASE` | Same pair set? |
| --- | --- | --- | --- | ---: | --- |
| `S782M_MATCHED_LOC` (3,560 rows) | +1.130 pp (`0.001`) | — | +1.133 pp (`0.001`) | 0.2% | False |
| `S782M_MATCHED_LOC_UNIT` (2,715 rows) | +0.902 pp (`0.002`) | `LOC`: +1.139 pp (`0.001`) | +1.139 pp (`0.001`) | 20.7% | False |
| `S782M_HEL_UNIT` (`HEL` only, 542 rows) | +0.124 pp (`0.454`) | — | +0.891 pp (`0.157`) | **86.1%** | False |
| `S01_MATCHED_UNIT` (3,998 rows) | +0.338 pp (`0.001`) | — | +0.607 pp (`0.001`) | **44.3%** | False |
| `S01_MATCHED_UNIT_IDN` (2,957 rows) | +0.372 pp (`0.001`) | `UNIT`: +0.400 pp (`0.001`) | +0.758 pp (`0.001`) | **50.9%** | False |
| `S01_KNOWN_IDN` (`IDN != "0"`, 827 rows) | +0.827 pp (`0.011`) | `UNIT`: +0.756 pp (`0.010`) | +0.945 pp (`0.001`) | 12.5% | False |

### What the place/unit/identity decomposition shows

- **In `S782M`, `loc` (`BAL` vs `HEL`) barely shifts the excess** (+1.133 pp -> +1.130 pp, 0.2% attenuation), because `codatype` already separates most Balearic and Hellenic panels. However, **`socunit` is only recorded in `HEL`** (all 2,752 `BAL` rows have blank `socunit`). When restricted to `HEL` (`S782M_HEL_UNIT`, 57/837 pairs), conditioning on `socunit` cuts the matched-row excess by **86.1%** (from +0.891 pp to +0.124 pp, `p = 0.454`, LODO `[-0.421, +1.086]` pp). Thus, the robust residual in pooled `S782M_PLUS_LOC_UNIT` (+0.902 pp, `p = 0.002`) is carried by `BAL` rows that lack social-unit labels, whereas within `HEL` social-unit composition accounts for almost the entire excess — mirroring T-2020's five-sixths attenuation in `S02` when `loc` was added.
- **In `S01`, conditioning on `Unit` and `IDN` cuts the matched-row excess roughly in half, but a robust within-unit and within-whale residual remains:** adding `Unit` cuts the matched-row excess by **44.3%** (+0.607 pp -> +0.338 pp, `p = 0.001`), and adding `Unit + IDN` cuts it by **50.9%** (+0.758 pp -> +0.372 pp, `p = 0.001`, LODO `[+0.318, +0.461]` pp). Even restricted exclusively to identified individuals (`IDN != "0"`, `S01_KNOWN_IDN`), same-date same-whale codas show 20/1022 near-collisions (1.957% vs 1.130%, **+0.827 pp**, `p = 0.011`, LODO `[+0.533, +1.054]` pp).

## Post-hoc date-format sensitivity on `S01` (discovered after scoring)

During post-scoring exclusion inspection, we discovered that `DominicaCodas.csv` encodes 2005–2012 dates as `DD/MM/YYYY` (slashes) but 2014–2016 dates as `DD-MM-YYYY` (hyphens, 13 dates, 1,922 rows). Under the frozen `plan.md` slash-only rule, those 1,922 rows were excluded as `"date"`. Rather than altering the frozen primary counts, we report the all-dates reading (`DD/MM/YYYY` and `DD-MM-YYYY`, 8,670 admitted rows, excluded `{'ici': 34, 'nclicks': 15}`) alongside the primary results; the conclusion is unchanged and even stronger:

| Post-hoc `S01` sensitivity | Retained rows | Panels | Dates | Near / Eligible pairs | Observed | Exact null | Excess | One-sided `p` | LODO excess range (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S01_ALL_DATES_BASE` | 7,280 | 358 | 95 | 492 / 22,150 | 2.221% | 0.478% | +1.743 pp | `0.001` | [+1.334, +2.208] |
| `S01_ALL_DATES_PLUS_UNIT` | 5,729 | 583 | 93 | 262 / 18,052 | 1.451% | 0.925% | +0.526 pp | `0.001` | [+0.351, +0.680] |
| `S01_ALL_DATES_PLUS_UNIT_IDN` | 4,271 | 577 | 91 | 122 / 9,574 | 1.274% | 0.884% | +0.390 pp | `0.001` | [+0.356, +0.444] |

## Limits and next test

- **No audio or annotation-provenance ground truth:** Even within a single identified whale (`S01_KNOWN_IDN`) or unlabelled Balearic encounters (`S782M`), a `<= 2 ms` same-date excess cannot distinguish genuine short-term rhythmic repetition (a whale repeating its own timing closely within one bout) from double-marked codas or rounding-grid clustering.
- **Missing unit labels in `BAL`:** `S782M` records `socunit` only for `HEL`, so the pooled `S782M_PLUS_LOC_UNIT` residual cannot rule out unrecorded Balearic unit composition as a contributor.
- **Precision and power in `S03`:** `S03` has 7–9 decimal places (avoiding 1 ms grid coarsening) and shows a positive excess (+1.882 pp, `p = 0.034`), but with only 112 eligible pairs it is underpowered at `alpha = 0.01`.
- **Next test:** Audit same-date, same-whale (`S01_KNOWN_IDN` and `S19A` DTAG) `<= 2 ms` near-collision pairs against coda onset timestamps (`TsTo`) and audio clips to separate same-timestamp double annotations (`dt < 2 s`) from distinct repeated performances separated in time (`dt >= 5 s`).

## Reproduction

Frozen plan: [plan.md](../../experiments/near-collision-cross-ocean/plan.md) (commit `ab9c49189`). Scoring script: [score.py](../../experiments/near-collision-cross-ocean/score.py). Independent verifier (zero imports from `score.py`, exact picosecond integer grid, brute-force pairwise scan): [check.py](../../experiments/near-collision-cross-ocean/check.py) (`CHECK PASS`). Derived results: [results.json](../../experiments/near-collision-cross-ocean/results.json). Report generator: [make_report.py](../../experiments/near-collision-cross-ocean/make_report.py). Commands: [experiments/README.md](../../experiments/README.md#cross-ocean-replication-of-t-2020-same-date-near-collisions).
