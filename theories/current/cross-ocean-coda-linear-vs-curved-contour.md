# T-2957 · Linear Ramp vs. Curved Contour Variance Share in Within-Coda Timing Residuals (`S02`, `S782M`, `S01`, `S19A`)

- **PR:** [#2957](https://github.com/DenisSergeevitch/whales2human/pull/2957) (`@kviz781`)
- **Stage:** Stage 2 (within-coda motor-timing contour decomposition across 3 ocean archives + single-wearer tag control; zero listener claim)
- **Frozen plan:** [`experiments/cross-ocean-coda-linear-vs-curved-contour/plan.md`](../../experiments/cross-ocean-coda-linear-vs-curved-contour/plan.md) (committed and pushed at `e835aea07` before scoring)
- **Verdict:** **`LINEAR_RAMP_DOMINANT`** — after removing each `(date, group, coda_type, m)` cell's rhythm template and each coda's global multiplicative tempo, individual sperm whale codas concentrate **`+7.8%` to `+10.7%` excess variance** (above the exact permutation baseline `1/(m-1)`) in the **monotonic linear tempo ramp** across all `3/3` ocean archives (`S02 +0.0948`, `p = 0.0001`; `S782M` `clean` `+0.1069`, `p = 0.0098`; `S01 +0.0782`, `p = 0.0001`) and single-wearer Dominica tags (`S19A +0.0834`, `p = 0.0244`), whereas the orthogonal **quadratic arch/U-curve** (`G2_quad`) shows **zero excess variance** (`S02 -0.0095`, `S782M +0.0122`, `S01 -0.0254`, `S19A +0.0100`).

## 1. Motivation and Scope

Open PR [#2955](https://github.com/DenisSergeevitch/whales2human/pull/2955) (still open) showed universally positive adjacent-gap residual correlation inside single codas across three oceans and single-wearer tags. Here we decompose double-centered within-coda log-gap residuals `R_{i,k}` onto the exact orthonormal **linear ramp** (`u_k`) and **quadratic arch/U-curve** (`v_k`) basis vectors in the `(m-1)`-dimensional zero-sum subspace, comparing each variance share against its exact permutation expectation `1 / (m - 1)`.

## 2. Dataset Hygiene and Verification

- **Pinned SHA-256 verified inputs (never committed):** `pacific_coda_data.csv` (`S02`), `med.csv` (`S782M`, strictly `codacontam == 'clean'`), `DominicaCodas.csv` (`S01`, parsing both `DD/MM/YYYY` and `DD-MM-YYYY`), and `S19A.csv` (`S19A`, `Focal in {'1', '1.0'}`, modal tag date via `S01` `codaNUM2018`, excluding **both** copies of cross-tag duplicates within `(date, m)` at `<= 0.002 s`).
- **Self-test & independent verification:**
  - `score.py --self-test`: exchangeable null gave `lin = +0.0002` (`p = 0.9859`), `quad = +0.0005` (`p = 0.9574`); planted linear ramp gave `lin = +0.3884` (`p = 0.0001`); planted quadratic arch gave `quad = +0.3711` (`p = 0.0001`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 24 dataset × metric counts and means to `max abs diff = 5.690e-16 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

### Primary (`P1_lin`: `R^2_lin - 1/(m-1)`, `m >= 4`, `n >= 10`) vs. Orthogonal Quadratic (`G2_quad`: `R^2_quad - 1/(m-1)`)

| Dataset | Dates | Cells | Codas | **`P1_lin`** (pos dates, `p_date`, 95% CI) | **`G2_quad`** (pos dates, `p_date`, 95% CI) |
| --- | ---: | ---: | ---: | --- | --- |
| **`S02` (Pacific)** | 118 | 331 | 10,117 | **`+0.0948`** (98/118, `0.0001`, `[+0.0781, +0.1118]`) | `-0.0095` (54/118, `0.1340`, `[-0.0210, +0.0034]`) |
| **`S782M` (Med `clean`)** | 10 | 17 | 276 | **`+0.1069`** (9/10, `0.0098`, `[+0.0544, +0.1580]`) | `+0.0122` (5/10, `0.5332`, `[-0.0225, +0.0488]`) |
| **`S01` (Dominica)** | 75 | 140 | 6,259 | **`+0.0782`** (59/75, `0.0001`, `[+0.0560, +0.1008]`) | `-0.0254` (28/75, `0.0154`, `[-0.0458, -0.0056]`) |
| **`S19A` (Single-wearer)** | 13 | 27 | 1,010 | **`+0.0834`** (11/13, `0.0244`, `[+0.0166, +0.1480]`) | `+0.0100` (7/13, `0.7593`, `[-0.0483, +0.0750]`) |

### Linear-Ramp Guards (`G1` `>50 ms`, `G3` Even vs. Uneven, `G4` `m >= 5`)

| Guard | `S02` (`p_date`, dates) | `S782M` (`p_date`, dates) | `S01` (`p_date`, dates) | `S19A` (`p_date`, dates) |
| --- | --- | --- | --- | --- |
| **`G1` (`min_ICI > 50 ms`)** | **`+0.0930`** (`0.0001`, 104 d) | `+0.0902` (`0.2500`, 5 d) | **`+0.0729`** (`0.0001`, 75 d) | **`+0.0842`** (`0.0247`, 13 d) |
| **`G3` (`even`, ratio `<= 1.5`)** | **`+0.1096`** (`0.0001`, 64 d) | `+0.0796` (`1.0000`, 2 d) | **`+0.0761`** (`0.0001`, 48 d) | **`+0.1070`** (`0.0156`, 7 d) |
| **`G3` (`uneven`, ratio `> 1.5`)** | **`+0.0913`** (`0.0001`, 70 d) | **`+0.1027`** (`0.0234`, 9 d) | **`+0.0913`** (`0.0001`, 52 d) | `+0.0662` (`0.0820`, 10 d) |
| **`G4` (`m >= 5`, `>= 6` clicks)** | **`+0.1067`** (`0.0001`, 91 d) | `+0.1591` (`0.1250`, 4 d) | **`+0.0897`** (`0.0225`, 11 d) | `+0.0870` (`1.0000`, 1 d) |

## 4. Interpretation and Limits

1. **Monotonic linear tempo ramps explain the within-coda smoothness (zero listener claim):** Across `17,662` codas spanning three oceans and single-wearer tags, within-coda timing residuals carry a consistent `+7.8%` to `+10.7%` excess variance share in the monotonic linear ramp (holding equally in `even` and `uneven` codas, under `min_ICI > 50 ms`, and for `m >= 5`), whereas the orthogonal quadratic arch/U-curve carries zero excess variance (`-0.0254` to `+0.0122`).
2. **Motor-production implication:** Beyond a discrete coda-type rhythm template and global multiplicative tempo, sperm whale codas carry an active **first-order (linear) acceleration/deceleration degree of freedom** (a continuous tilt of click rate from opening to closing) rather than curved higher-order tempo contours.
3. **Next evidence needed:** Test on raw-waveform single-caller deployments whether the linear ramp correlates with instantaneous dive/pitch/air-sac pressure changes during vocalization, and whether individual callers maintain consistent ramp magnitudes across encounters.
