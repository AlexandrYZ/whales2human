# Coda Click-Count Jump Locality and Up-vs-Down Asymmetry Across Oceans

- **Verdict:** `HETEROGENEOUS_OR_NULL` (destination: [`theories/failed/coda-click-count-transitions.md`](../../theories/failed/coda-click-count-transitions.md))
- **Framing:** Exploratory reanalysis of familiar public sperm-whale coda catalogues (`S19A`, `S782M`, `S02`); no discovery or progress-bar change.
- **Frozen plan:** [`plan.md`](plan.md) (committed at `f8de8dae15` prior to writing or running `score.py`)
- **Scorer & independent verifier:** [`score.py`](score.py) (seed `20261228`, `M=2000` permutations, `B=2000` date-cluster bootstraps, `R=20000` MC sign-flips when `K > 20`) · [`check.py`](check.py) (independent stdlib-only verifier, zero imports from `score.py`, `CHECK_PASS`)
- **Results artifact:** [`results.json`](results.json)

## 1. Pinned Inputs and Hygiene Summary

| Corpus | Role | SHA-256 | Raw rows | Kept rows | Key drops |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `S19A` | Primary 1 (Dominica, chronological, `Focal == 1`, `<= 10 s` bout gap) | `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` | 3,933 | 1,299 | 2,510 non-focal, 124 `coda-pairs.csv` cross-tag dups, 0 single-tag dups |
| `S782M` | Primary 2 (Mediterranean, recording-file order, `clean`) | `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71` | 5,291 | 4,849 | 412 contaminated, 30 T-3340 dups (incl. all 19 exact Balearic dups), 0 extra exact dups |
| `S02` | Secondary (Pacific, encounter-order without timestamps) | `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf` | 24,237 | 20,394 | 36 bad dates, 3,077 missing/invalid `coda_number`/`duration`, 730 exact dups |

`S01/DominicaCodas.csv` is excluded because T-3592 proved its row order is sorted by ascending click count.

## 2. Primary, Sensitivity, and Secondary Results

All metrics are computed strictly on **run-collapsed click-count jumps** ($n_t \neq n_{t+1}$) compared against the within-bout **run-collapsed valid-jump permutation null** (preserving each bout's exact multiset of run-collapsed states and forbidding adjacent equal states).

| Dataset / Subset | Dates | Elig. seqs | Jumps | Obs `|Δn|` | Null `|Δn|` | `Delta_step` | 95% Date-Boot CI | `p_step` | LODO `Delta_step` | `A_up` | 95% Date-Boot CI | `p_rev` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: | :--- | ---: | :--- | ---: |
| **`S19A` (Primary 1, 10 s)** | 13 | 78 | 200 | `3.0050` | `3.6012` | `-0.5962` | `[-0.9941, +0.0117]` | `0.0005` | `[-0.6754, -0.1022]` | `+0.0200` | `[-0.0633, +0.0735]` | `0.6113` (exact) |
| **`S782M` (Primary 2, pooled)** | 78 | 210 | 1,525 | `1.6538` | `1.7440` | `-0.0902` | `[-0.1335, -0.0471]` | `0.0005` | `[-0.0997, -0.0822]` | `+0.0020` | `[-0.0229, +0.0251]` | `0.9132` (mc) |
| `S19A` (gap `<= 5 s`) | 13 | 73 | 141 | `2.8936` | `3.5918` | `-0.6982` | `[-1.0833, -0.0381]` | `0.0005` | `[-0.7734, -0.1371]` | `+0.0213` | `[-0.1667, +0.0955]` | `0.7852` (exact) |
| `S19A` (gap `<= 20 s`) | 13 | 71 | 225 | `3.0133` | `3.6710` | `-0.6577` | `[-1.1058, +0.0135]` | `0.0005` | `[-0.7435, -0.1001]` | `+0.0133` | `[-0.1028, +0.0952]` | `0.8311` (exact) |
| `S782M` `BAL` (Balearic) | 38 | 105 | 451 | `1.2129` | `1.2306` | `-0.0178` | `[-0.0350, +0.0014]` | `0.1664` | `[-0.0243, -0.0120]` | `-0.0377` | `[-0.0753, +0.0000]` | `0.0856` (mc) |
| `S782M` `HEL` (Hellenic) | 40 | 105 | 1,074 | `1.8389` | `1.9593` | `-0.1204` | `[-0.1781, -0.0610]` | `0.0005` | `[-0.1369, -0.1097]` | `+0.0186` | `[-0.0090, +0.0472]` | `0.2332` (mc) |
| `S782M` `codamax >= 0.80` | 76 | 193 | 1,221 | `1.7387` | `1.8309` | `-0.0922` | `[-0.1461, -0.0443]` | `0.0005` | `[-0.1027, -0.0787]` | `+0.0025` | `[-0.0265, +0.0339]` | `0.9132` (mc) |
| `S02` (Secondary, encounter-order) | 192 | 192 | 10,606 | `2.5237` | `2.7130` | `-0.1893` | `[-0.2509, -0.1373]` | `0.0005` | `[-0.1955, -0.1755]` | `-0.0126` | `[-0.0211, -0.0043]` | `0.0023` (mc) |

## 3. Step-Size Distribution Profile (`|Δn| = 1`, `2`, `>= 3`)

| Dataset / Subset | `|Δn| = 1` (Obs vs Null) | `|Δn| = 2` (Obs vs Null) | `|Δn| >= 3` (Obs vs Null) | Up / Down jumps | MCMC bouts |
| :--- | :--- | :--- | :--- | ---: | ---: |
| `S19A` (Primary 1) | 64.5% vs 57.3% | 10.0% vs 11.0% | 25.5% vs 31.7% | 102 / 98 | 6 / 78 |
| `S782M` (Primary 2) | 65.7% vs 60.0% | 16.9% vs 20.0% | 17.4% vs 19.9% | 764 / 761 | 68 / 210 |
| `S782M` `BAL` | 84.5% vs 83.5% | 12.0% vs 12.9% | 3.5% vs 3.6% | 217 / 234 | 30 / 105 |
| `S782M` `HEL` | 57.8% vs 50.2% | 19.0% vs 23.0% | 23.2% vs 26.8% | 547 / 527 | 40 / 105 |
| `S02` (Secondary) | 41.0% vs 36.7% | 24.1% vs 24.6% | 34.9% vs 38.7% | 5,236 / 5,370 | 171 / 192 |

## 4. Pre-Registered Gate Evaluation and Interpretation

1. **Step-size locality (`Delta_step`):**
   - **Primary 1 (`S19A`, 10 s):** `Delta_step = -0.5962`, `p_step = 0.0005`, LODO `[-0.6754, -0.1022]`, **but** the date-cluster bootstrap 95% CI `[-0.9941, +0.0117]` crosses zero (`locality_replicated = False`). With only 13 tag-days and 200 focal jumps, between-date variance is large (dropping the strongest date pulls `Delta_step` from `-0.5962` to `-0.1022`). At the tighter `5 s` bout-gap sensitivity, `Delta_step = -0.6982` (95% CI `[-1.0833, -0.0381]`, `p = 0.0005`), while at `20 s` it is `-0.6577` (95% CI `[-1.1058, +0.0135]`).
   - **Primary 2 (`S782M`, pooled):** `Delta_step = -0.0902`, 95% CI `[-0.1335, -0.0471]`, `p_step = 0.0005`, LODO `[-0.0997, -0.0822]` (`locality_replicated = True`), and robust to `codamax >= 0.80` (`Delta_step = -0.0922`, 95% CI `[-0.1461, -0.0443]`). However, splitting by sub-basin shows the Mediterranean locality signal comes from **Hellenic (`HEL`)** (`Delta_step = -0.1204`, 95% CI `[-0.1781, -0.0610]`, `p = 0.0005`) and does **not** replicate in **Balearic (`BAL`)** (`Delta_step = -0.0178`, 95% CI `[-0.0350, +0.0014]`, `p = 0.1664`, where 84.5% of jumps are already `|Δn| = 1` vs 83.5% null).
   - **Secondary (`S02`, Pacific encounter-order without timestamps):** `Delta_step = -0.1893`, 95% CI `[-0.2509, -0.1373]`, `p_step = 0.0005`, LODO `[-0.1955, -0.1755]`.
2. **Up-vs-down directional asymmetry (`A_up`):**
   - **Primary 1 (`S19A`):** `A_up = +0.0200` (102 up vs 98 down), 95% CI `[-0.0633, +0.0735]`, exact `p_rev = 0.6113` (`K = 10` nonzero dates) — symmetric (`asymmetry_replicated = False`).
   - **Primary 2 (`S782M`):** `A_up = +0.0020` (764 up vs 761 down), 95% CI `[-0.0229, +0.0251]`, `p_rev = 0.9132` (`K = 59` nonzero dates) — symmetric (`asymmetry_replicated = False`). Neither `BAL` (`A_up = -0.0377`, `p_rev = 0.0856`) nor `HEL` (`A_up = +0.0186`, `p_rev = 0.2332`) shows replicated asymmetry.
   - **Secondary (`S02`, encounter-order without timestamps):** `A_up = -0.0126` (5,236 up vs 5,370 down), 95% CI `[-0.0211, -0.0043]`, `p_rev = 0.0023`. Because `S02` lacks per-coda timestamps and mixes multiple whales within encounter order, this small downward excess (`1.3%`) does not replicate in either primary chronological/recording-ordered ocean.
3. **Verdict:** Under the frozen pre-registration (`f8de8dae15`), because `S19A` fails the date-cluster bootstrap 95% CI locality gate (and `S782M` locality is heterogeneous between `HEL` and `BAL`) while directional asymmetry is null in both primary oceans, the pre-registered verdict is **`HETEROGENEOUS_OR_NULL`**, routed to [`theories/failed/coda-click-count-transitions.md`](../../theories/failed/coda-click-count-transitions.md).

## 5. Reproduction

```bash
python3 -I experiments/coda-click-count-transitions/score.py --self-test
python3 -I experiments/coda-click-count-transitions/score.py --data-dir "$D"
python3 -I experiments/coda-click-count-transitions/check.py --data-dir "$D"
```
