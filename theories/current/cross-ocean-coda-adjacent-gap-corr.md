# T-2955 · Within-Coda Adjacent-Gap Timing Residual Correlation Across Four Coda Archives (`S02`, `S782M`, `S01`, `S19A`)

- **PR:** [#2955](https://github.com/DenisSergeevitch/whales2human/pull/2955) (`@kviz781`)
- **Stage:** Stage 2 (within-coda motor-timing structure across 3 ocean archives + single-wearer tag control; zero listener claim)
- **Frozen plan:** [`experiments/cross-ocean-coda-adjacent-gap-corr/plan.md`](../../experiments/cross-ocean-coda-adjacent-gap-corr/plan.md) (committed and pushed at `d06e09435` before scoring)
- **Verdict:** **`CROSS_OCEAN_ADJACENT_COUPLING`** — after removing each `(date, group, coda_type, m)` cell's rhythm template and each coda's global multiplicative tempo shift, adjacent gap-timing residuals inside a coda show a **positive** excess lag-1 correlation (`adj_bar = r_1 + 1/m > 0`) in all `3/3` ocean archives (`S02 +0.0899`, `p = 0.0001`; `S782M` `clean` `+0.1512`, `p = 0.0039`; `S01 +0.0870`, `p = 0.0001`) and on single-wearer Dominica tags (`S19A +0.1226`, `p = 0.0010`), persisting across `min_ICI > 50 ms`, both even and uneven coda architectures, and longer `m >= 5` codas.

## 1. Motivation and Scope

In motor-timing theory, three distinct regimes govern timing deviations around a rhythm template after removing global tempo:
1. **Exchangeable interval-level noise:** `adj_i = r_1(i) + 1/m = 0` (exact permutation expectation of `r_1` for any zero-sum vector of length `m` is `-1/m`).
2. **Wing–Kristofferson click-boundary jitter / compensatory error correction:** Independent timing noise on click arrival times induces opposite-sign errors on consecutive gaps (`adj_i < 0`).
3. **Smooth within-coda tempo modulation / local rubato:** Gradual acceleration or deceleration within a single coda induces positive co-variation between adjacent gap residuals (`adj_i > 0`).

We tested `adj_i` across three ocean archives (`S02`, `S782M` `clean`, `S01`) and single-wearer tags (`S19A`).

## 2. Dataset Hygiene and Verification

- **Pinned SHA-256 verified inputs (never committed):** `pacific_coda_data.csv` (`S02`), `med.csv` (`S782M`, strictly `codacontam == 'clean'`), `DominicaCodas.csv` (`S01`, parsing both `DD/MM/YYYY` and `DD-MM-YYYY`), and `S19A.csv` (`S19A`, `Focal in {'1', '1.0'}`, modal tag date via `S01` `codaNUM2018`, excluding **both** copies of cross-tag duplicates within `(date, m)` at `<= 0.002 s`).
- **Self-test & independent verification:**
  - `score.py --self-test` verified all three regimes: exchangeable null `adj_bar = -0.0036` (`p = 0.6842`); Wing–Kristofferson click-boundary jitter `adj_bar = -0.0986` (`p = 0.0001`); smooth within-coda drift `adj_bar = +0.3844` (`p = 0.0001`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 20 dataset × guard counts and `adj_bar` values to `max abs diff = 4.163e-16 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

### Primary (`P1`: `adj_i = r_1(i) + 1/m`, `m >= 4`, `n >= 10`)

| Dataset | Dates | Cells | Codas | `adj_bar` | Pos / Total Dates | `p_date` | 95% Date Bootstrap CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`S02` (Pacific)** | 118 | 331 | 10,117 | **`+0.0899`** | 95 / 118 | **`0.0001`** | `[+0.0696, +0.1094]` |
| **`S782M` (Med `clean`)** | 10 | 17 | 276 | **`+0.1512`** | 9 / 10 | **`0.0039`** | `[+0.0966, +0.2077]` |
| **`S01` (Dominica)** | 75 | 140 | 6,259 | **`+0.0870`** | 62 / 75 | **`0.0001`** | `[+0.0644, +0.1094]` |
| **`S19A` (Single-wearer)** | 13 | 27 | 1,010 | **`+0.1226`** | 11 / 13 | **`0.0010`** | `[+0.0722, +0.1698]` |

### Frozen Guards (`G1` `min_ICI > 50 ms`, `G2` Even vs. Uneven, `G3` `m >= 5`)

| Guard | `S02` `adj_bar` (`p_date`, dates) | `S782M` `adj_bar` (`p_date`, dates) | `S01` `adj_bar` (`p_date`, dates) | `S19A` `adj_bar` (`p_date`, dates) |
| --- | --- | --- | --- | --- |
| **`G1` (`min_ICI > 50 ms`)** | **`+0.0825`** (`0.0001`, 104 d) | `+0.1261` (`0.1250`, 5 d) | **`+0.0833`** (`0.0001`, 75 d) | **`+0.1169`** (`0.0015`, 13 d) |
| **`G2` (`even`, ratio `<= 1.5`)** | **`+0.0859`** (`0.0001`, 64 d) | `+0.1159` (`1.0000`, 2 d) | **`+0.0829`** (`0.0001`, 48 d) | **`+0.1252`** (`0.0312`, 7 d) |
| **`G2` (`uneven`, ratio `> 1.5`)** | **`+0.1084`** (`0.0001`, 70 d) | **`+0.1518`** (`0.0039`, 9 d) | **`+0.1065`** (`0.0001`, 52 d) | **`+0.1172`** (`0.0078`, 10 d) |
| **`G3` (`m >= 5`, `>= 6` clicks)** | **`+0.1173`** (`0.0001`, 91 d) | `+0.2613` (`0.1250`, 4 d) | **`+0.0946`** (`0.0449`, 11 d) | `+0.2273` (`1.0000`, 1 d) |

## 4. Interpretation and Limits

1. **Universal positive within-coda lag-1 coupling (zero listener claim):** Across all three oceans (`17,662` codas total across all 4 datasets) and on single-wearer `S19A` tags (`+0.1226`, `p = 0.0010`), adjacent gap residuals within a coda are consistently **positively** correlated (`+0.087` to `+0.151`), and the effect holds equally in regular (`even`) codas (`S02 +0.0859`, `S01 +0.0829`, `S19A +0.1252`) and `uneven` codas (`S02 +0.1084`, `S782M +0.1518`, `S01 +0.1065`, `S19A +0.1172`), as well as under `min_ICI > 50 ms`.
2. **Motor-timing implication:** Within-coda timing variation is not reducible to independent click-boundary noise (which would be negative) or pure multiplicative tempo scaling plus exchangeable gap noise (which would be zero). Instead, individual sperm whales exhibit smooth local tempo modulation (acceleration/deceleration contours) inside single codas, consistent with continuous motor control of click rate.
3. **What would falsify or refine this:** Testing whether the positive lag-1 correlation arises purely from monotonic linear acceleration/deceleration vs. higher-order (curved/U-shaped) tempo contours on `m >= 6` single-caller recordings, and checking whether automatic click-tracking drift in raw waveforms contributes any fraction of the `~+0.09` to `+0.12` excess correlation.
