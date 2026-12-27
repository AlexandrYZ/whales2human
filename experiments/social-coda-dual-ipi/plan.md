# Plan · T04 (Track B.2): `< 3.74 ms` Social-Coda Dual-Path IPI & Bridge to `T-2994`

27 December 2026 · `@rskvazh` · Pre-registered before opening any blind test audio.

## 1. Question & Context

- **Acoustic distinction:** Sperm whale inter-pulse interval (IPI, `2.20–10.00 ms`, specifically `< 3.74 ms` putative females/juveniles/social groups) measured coherently across strictly chronological disjoint direct clicks (`D1`, `D2`) and surface-reflected echoes (`E1`, `E2`) at `dt >= 35 ms`.
- **Prediction / Claim (Track B.2, `Stage 1 · HEAR`):**
  1. On single deep seafloor `200 kHz` HARPs (`z_h >= 500 m`, `dt >= 35 ms`), a dedicated coda-plus-echo tracker that permits short `1–90 s` bouts and rapid inter-click intervals (`ICI < 0.30 s`) recovers genuine `< 3.74 ms` social-coda IPIs that agree across **all four** chronological disjoint halves (`D1`, `D2`, `E1`, `E2`) within `0.15 ms`.
  2. This 4-disjoint-half rule combined with a `T-3794` moving-source seabed-bounce bound and a `+(2 * h_bot / z_h) * dt` seabed-shift check rejects both stationary seabed bounces (PR `#3412` Track B.1 / `@crimeacs`) and moving-source single-pulse seabed bounces (PR `#3794`).
  3. **Exploratory bridge to `T-2994` ("One whale or two?"):** On three reused `T-2994` recordings holding deep level-caller exchanges (`143–227 ms` surface echo), dual-path IPI asks whether simultaneous/adjacent calls at the same depth share one spacing or show distinct verified dual-path spacings differing by `>= 0.30 ms`.
- **Unit of comparison:** Primary unit is a coda-echo track (`1–90 s` bout with `>= 16` disjoint `(D, E)` pairs). Encounter (`6 h` gap per deployment), `date_utc`, `iso_week`, and `deployment` breakdowns are all reported so correlated bouts are never treated as independent animals.
- **Strongest competing explanations:**
  1. **Stationary hard-bottom seabed bounce (`@crimeacs`, PR `#3412`):** At shallow grazing angle, a `2.0–3.2 ms` seabed bounce contaminates direct clicks and shifts upward by `+(2 * h_bot / z_h) * dt` on the surface echo.
  2. **Moving-source single-pulse seabed bounce (PR `#3794`):** Source translation between chronological halves `1` and `2` lets `D1` and `E2` match by accident while `D2` and `E1` diverge.
  3. **Harmonic / edge-pinning / noise artifact:** Cepstral peak pinned to `2.20 ms` search floor or driven by ambient noise.
  4. **Overlapping coda click contamination:** Adjacent coda clicks (`ICI ~ 40–100 ms`) leaking into the `[−2, +20] ms` cepstrum window.
  5. **IPI non-uniqueness (`@abarsegov`, PR `#3412`):** Matching IPIs across two calls cannot prove *one* whale (two similar-sized whales can share an IPI); only *divergent* verified dual-path IPIs (`>= 0.30 ms`) can support `>= 2` callers.
- **Who qualifies / when to abstain:**
  - Any file missing a valid XWAV `harp` metadata block, failing HTTP status/MD5 checks, or failing FLAC decode fails closed (`error` logged, excluded from scoring).
  - Tracks crossing any HARP rest gap (`> 0.05 s` discrepancy between consecutive raw piece timestamps) are forbidden.
  - Cuts with another detected click (`>= 8.0 dB`, `|t_other - t_c| > 0.002 s`) inside `(t_c - 0.0025, t_c + 0.0205)` s are excluded before cepstrum estimation.
  - Each of the 4 halves (`D1`, `D2`, `E1`, `E2`) requires `>= 8` clean cuts (`>= 5` only in the separate Stratum C single-coda bridge extractor).
  - Cepstral picks with `ipi <= 2.24 ms` or `ipi >= 9.96 ms` are flagged `edge_pinned` and excluded from `< 3.74 ms` confirmation counts.
  - `T-3794` bound abstains (`None`) whenever shifted lag falls outside `[0, 2 * h_bot)` or surface delay falls outside `[0, 2 * z_h)`; abstentions count **against** exclusion (never treated as passing).

## 2. Data Already Examined & Strict Split / Overlap Rules

- **DEV (strictly excluded from all blind counts):** `phr_a_04` (`PHR_A_04_110618_095000.x.flac`, `z_h = 540 m`, `h_bot = 10 m`). Inspected to confirm: (a) HARP XWAV `harp` block offsets match `experiments/deep-callers/rests.py` (30 × 75 s pieces, 0.0 s gaps, 2250.0 s total); (b) HARP 75 s disk-write bursts have `10–20 ms` gaps, whereas maternal codas have `40–150 ms` gaps (motivating the fine-grid burst mask below); (c) `T-3086` maternal codas at `1033–1350 s` sit near the surface with `10.4–12.6 ms` seabed bounces and `~2.44–2.62 ms` direct peaks; (d) Stage-A `[370..400], [1030..1060], [1140..1170], [1330..1360] s` windows yield `59–94` burst-masked clicks and `47–69` fast gaps (`30–250 ms`), vs `11` clicks / `2` fast gaps at `[0..30] s`.
- **Prior studies checked for overlap:** `T-3412` (`mbarc_onslowbay`, `mbarc_ps`, `mbarc_socal` — zero overlap with `PIPAN_200` or `DCLDE 2018`), `T-2994` (`deep-callers/recordings.csv`), `T-3086` (`who-calls-next/recordings.csv`), `T-3247` (`echo-tells-who/recordings.csv`), `T-3250` (`own-clicks/recordings.csv`).
- **Known archive faults applied:**
  - `Palmyra_NS_07_000101_*` (3 files with bogus `2000-01-01` timestamps per `SOURCES.md`) are excluded unconditionally.
  - All `PIPAN_200` duty-cycled recordings use `harp` raw-piece UTC placement (`> 0.05 s` rest split).
  - Running energy uses chunk-local `float64` prefix sums (`10 s` chunks, `50 ms` overlap) to eliminate 32-bit drift (`T-2975` / `T-2994`).
  - `DCLDE 2018` metadata leaves `DEPLOY_BOTTOM_DEPTH` blank, so `h_bot = 20.0 m` is used as a conservative upper mooring height in the schedule and **both** `10.0 m` and `20.0 m` are checked during `T-3794` anti-seabed scoring. `PIPAN_200` metadata explicitly gives `h_bot = |DEPLOY_BOTTOM_DEPTH - DEPLOY_INSTRUMENT_DEPTH| = 10.0 m`.

### Strata (Frozen in `schedule.tsv` before blind audio access)

- **Stratum A — Primary Blind (100% Virgin Deployments):**
  Zero files in `T-2994`, `T-3086`, `T-3247`, `T-3250`, or `T-3412`.
  - *Gulf of Mexico (`DCLDE 2018`):* `gofmx-dt_08` (`z_h = 1189 m`, up to 240 evenly-spaced files across all 5 HF folders).
  - *Western North Atlantic (`DCLDE 2018`):* `hat-a_04` (`z_h = 840 m`, up to 240 across all 6 HF folders), `jax-d_11` (`z_h = 800 m`, up to 120 across all 6 HF folders).
  - *Tropical / Central / Western Pacific (`PIPAN_200`, `h_bot = 10 m`):* `equator_a_01` (`1256 m`, 240), `kingman_a_01` (`849 m`, 240), `palmyra_ns_07` (`1075 m`, 180), `palmyra_ns_08` (`708 m`, 120), `palmyra_ns_09` (`690 m`, 180), `palmyra_ns_10` (`690 m`, 180), `palmyra_wt_03` (`540 m`, 120), `palmyra_wt_05` (`510 m`, 120), `palmyra_wt_06` (`589 m`, 120), `tinian_a_07` (`990 m`, 180), `wake_s_03` (`876 m`, 120), `wake_s_05` (`839 m`, 120), `ladd_d_03` (`1082 m`, 180).
- **Stratum B — Secondary Blind (Unused Dates of Partially-Touched `PIPAN_200` Deployments):**
  Every file falling on a `date_utc` within `±1 day` of any file listed in `deep-callers`, `who-calls-next`, `echo-tells-who`, or `own-clicks` for that deployment is excluded.
  - `phr_b_08` (`935 m`, 180), `phr_b_09` (`935 m`, 180), `phr_b_10` (`905 m`, 180), `phr_b_11` (`590 m`, 180), `phr_b_12` (`1090 m`, 180), `phr_a_01` (`743 m`, 180), `phr_a_02` (`742 m`, 180), `kauai_a_05` (`707 m`, 240), `saipan_a_03` (`690 m`, 180), `saipan_a_05` (`776 m`, 180), `saipan_a_06` (`776 m`, 180), `saipan_a_07` (`776 m`, 180).
- **Stratum C — Exploratory Bridge (Reused `T-2994` Deep Level-Caller Exchanges, NOT pooled into A/B):**
  Three exact `T-2994` recordings from `experiments/deep-callers/every-deep-caller.csv`:
  - `PHR_B_13_200603_054500.x.flac` (`z_h = 990 m`, `h_bot = 10 m`, `enc 32`: 4 level calls in 72 s at `224–227 ms` + 5th call at `217 ms`).
  - `PHR_B_13_200607_214615.x.flac` (`z_h = 990 m`, `h_bot = 10 m`, `enc 33`: 2 level calls in 9 s at `143 ms`).
  - `PHR_B_16_240315_144230.x.flac` (`z_h = 1163 m`, `h_bot = 10 m`, `enc 51`: 4 level calls in 111 s at `155–165 ms`).

## 3. Exact Frozen Pipeline Rules & Constants

### Stage A — Remote 30 s Social-Coda Range Screen
- HTTP Range GET `bytes=0-8388607` (`8 MiB`), verify HTTP `200`/`206` and non-empty decode via `flac -d -F -s --stdout --force-raw-format --endian=little --sign=signed -`. Any HTTP error or decode failure records `screen_err` (never cached as a quiet file; fail run if error rate `> 5%`).
- Cap decoded PCM to first `30.0 s` (`6,000,000` samples at `200 kHz`). Reject if decoded `< 15.0 s`.
- Bandpass `2,000–14,000 Hz` (`lo`) and `25,000–60,000 Hz` (`hi`), 4th-order Butterworth `sosfiltfilt`.
- Chunk-local `float64` running mean power (`1.0 ms` boxcar, `10 s` chunks with `50 ms` overlap), decimated to `10 kHz` (`0.1 ms` grid).
- Noise floor = median of `lo` power over the `30 s` window.
- **Fine-grid burst mask:** `find_peaks(elo, height = med * 10^(11/10), distance = 8 ms)`. Any peak with `>= 6` peaks within `±0.05 s` marks a burst center; mask all detections within `±0.30 s` of any burst center (removes `10–20 ms` HARP disk-write bursts and feeding buzzes while preserving `40–150 ms` social codas even in the presence of a `10.9 ms` seabed bounce).
- **Sperm-like click peaks:** `find_peaks(elo, height = med * 10^(12/10), distance = 24 ms)`, outside burst mask, requiring `max(elo[±1.5 ms]) > max(ehi[±1.5 ms])`.
- **Stage-A pass rules:** `screen_pass = 1` if `screen_sw_clicks >= 10`. Stage-B selection prioritizes `screen_fast_gaps >= 8` (gaps in `[0.030, 0.250] s`) sorted by `(-screen_fast_gaps, date_utc, file_name)`, picking at least 1 hit per active `(deployment, iso_week)` before adding extras, capped at **6 files per deployment** and **60 files per stratum** (remaining `screen_pass = 1` files fill spare slots if fewer fast-gap hits exist).

### Stage B — Full-File Extraction & Coda-Plus-Echo Tracker
- Download full `.x.flac`, verify HTTP `200`, exact `size_bytes`, GCS `md5Hash` (base64), and compute `sha256`. Delete temporary audio file immediately after extraction (`finally`).
- Parse XWAV `harp` block into raw pieces `(start_s, end_s, utc_s, sr)`. Fail closed (`error="missing_or_invalid_harp"`) if absent or malformed. Split into strictly continuous segments wherever `sr` changes or `|utc_next - (utc_cur + dur_cur)| > 0.05 s`. Subdivide into `<= 300.0 s` analysis blocks (drop fragments `< 30.0 s`).
- **Click detection (`detect_clicks`):** 4th-order Butterworth `sosfiltfilt` `[2000, 14000]` Hz and `[25000, 60000]` Hz; chunk-local `float64` `1.0 ms` mean power (`10 s` chunks, `50 ms` overlap), decimated to `20 kHz` (`0.05 ms` grid); `10 s` local median noise floor; `CLICK_MIN_SNR_DB = 8.0`, `CLICK_MIN_DIST_S = 0.024`, margin `25 ms`, `max(elo[±1.5 ms]) > max(ehi[±1.5 ms])`. Fine-grid burst mask on `elo` (`>= 6` peaks `>= 11.0 dB` at `8 ms` spacing within `±0.05 s`, masking `±0.30 s`).
- **Pure arrival-time echo tracking (`find_echo_tracks`, zero IPI used):**
  - Scan `90.0 s` windows (`step = 30.0 s`; single window if block `<= 90.0 s`).
  - Anchor clicks: `snr >= 12.0 dB` (if `> 300`, keep top 300 by SNR).
  - Delay range: `dt_lo = 0.035 s`, `dt_hi = min(1.500, 2.0 * z_h / 1480.0 - 0.050)`.
  - Hough search: `slopes = -0.0030` to `+0.0030` step `0.0002`, bin `0.001 s`, two-bin sum `h2 = h[:-1] + h[1:] >= 6`, background `(sum41 - sum5) / 36` floored at `0.05`, `-log10(poisson.logsf(h2 - 1, bg)) >= 8.0`. Retain up to 5 non-chained peaks (`±5 ms` separation) per `(window, sign)` in descending score order so a chained regular coda `ICI` peak never masks a real surface echo in the same window.
  - Seed chaining rejection: reject if `> 0.25` of seed hits have another click within `±2.5 ms` of `t_echo + dt`, `t_dir - dt`, or all `m - 1` evenly spaced interior subdivisions `t_dir + q * dt / m` for any `m in {2, 3, 4, 5}` with `dt / m >= 24 ms` (eliminates regular-coda `k * ICI` self-pairing).
  - Greedy growth (`GROW_GATE_S = 0.0015`, `GROW_GAP_MAX_S = 15.0`, at least one click in pair `>= 12.0 dB`, strictly one-to-one disjoint clicks).
  - Track filters: `n_pairs >= 16`, `dur_s >= 1.0`, `dur_s <= 90.0` (split any longer track into contiguous non-overlapping `<= 90 s` chunks of `>= 16` pairs, dropping shorter remainder), grown-track chaining `<= 0.20`, `local_linear_roughness <= 0.0007 s` (`±10 s` window, MAD).
  - Classification (purely from direct-click gaps): `fast_gap_frac = mean(diff(t_D) < 0.30)`.
    - `social`: `fast_gap_frac >= 0.25` (primary Track B.2 target).
    - `mixed`: `0.05 <= fast_gap_frac < 0.25`.
    - `foraging`: `fast_gap_frac < 0.05` (also reject `dt_med` within `5%` of `1x` or `2x` `med_ici` for foraging tracks).
  - Block deduplication: sort by `(-n_pairs, dt_med_ms)`; drop a track if an already-kept track has `|dt_med_ms - kept_dt| <= 10.0 ms` AND time overlap (gap `< 15.0 s`).
- **Clean-cut isolation & 4-disjoint-half cepstrum:**
  - Split ordered pairs `(D_i, E_i)` chronologically at `n // 2` into `(D1, E1)` and `(D2, E2)`.
  - Clean-cut guard: drop any click `t_c` if any other detected click (`snr >= 8.0`, `|t_other - t_c| > 0.002 s`) falls in `(t_c - 0.0025, t_c + 0.0205)` s.
  - Primary cut: `[-2.0, +20.0] ms`, cosine fade-in `0.8 ms`, fade-out `1.5 ms`, `nfft = 16384`, strict `(1200, 10000)` Hz band, Hann frequency window, unit-RMS + radial cap `2.0`, coherent complex sum across cuts, `4.0 ms` median normalization floored at `1.0`, Gaussian `sigma = 0.08 ms`, lag grid `1.00–20.50 ms` step `0.02 ms`, peak search `2.20–10.00 ms`.
  - Quality `q = peak / max(3.0, max rival)` excluding `|l - ipi| <= 0.35`, `|l - 2*ipi| <= 0.45`, `|l - 3*ipi| <= 0.55` (never excluding `ipi/2`).
  - Secondary outputs: `alt` band `(2000, 14000)` Hz, truncated `[-2.0, +9.0] ms` cut (`1200–10000` Hz, avoids `10–13 ms` overhead seabed bounces), noise control shifted `-0.150 s`, `p2_ratio` at `2 * ipi ± 0.25 ms` over median of `q_r`, and **seabed-shift probe** (`bot_shift_pred_ms = (2.0 * h_bot / z_h) * dt_med_ms`; echo peak quality at `lag_D + bot_shift_pred_ms ± 0.50 ms` using the same rival floor `max(3.0, max rival)`).

## 4. Scoring, Seabed-Bounce Defense & Decision Rules

- **Primary 4-disjoint-half rule (`T04`):** Track is **4-half clear** if `min(d1_q, d2_q, e1_q, e2_q) >= 2.0`, **non-edge** (`2.24 < lag < 9.96` on all 4 halves), and `agree_4h = (max(d1, d2, e1, e2) - min(d1, d2, e1, e2) <= 0.15)`.
  - Stratified strictly by `max_all = max(d1, d2, e1, e2)`: **`< 3.74 ms`** vs **`>= 3.74 ms`**.
- **Co-reported `T-3412` 2-half readout:** Orientation `(D1, E2)` vs `(E1, D2)` by larger `min(q)` (ties `D1–E2`), `min(q) >= 2.0`, `|lag_D - lag_E| <= 0.15 ms`, stratified strictly by **`max(lag_D, lag_E) < 3.74 ms`** (`@crimeacs` correction).
- **Direct-only `@crimeacs` audit:** Tracks with `min(d1_q, d2_q) >= 1.5`, `max(d1, d2) < 3.74 ms`, `|d1 - d2| <= 0.15 ms`, reporting how many have echo agreeing at `D` (`±0.15 ms`), shifting to `D + bot_shift_pred_ms` (`±0.50 ms`), or disagreeing/unclear.
- **`T-3794` moving-bottom exclusion (`G(d, R, r)` Lipschitz bound):**
  Exact PR `#3794` formulas (`c = 1500.0 m/s`, `M = 1.5 m/ms`, `EPS = 1e-6 m`, `s0 = M * (dt_med_ms - 1.0)`, `s1 = M * max(0.0, dt_med_ms - dt_drift_ms - 1.0)`), evaluated at nominal `(V = 10 m/s, tol = 0.25 ms, pad = 0.01 s)` and stress `(V = 20 m/s, tol = 0.50 ms, pad = 2.01 s)` for: (i) `median_only`, (ii) `both_in_range`, and (iii) `union_with_same_half` (`D1/E1` + `D2/E2`). For `DCLDE 2018` files, report BOTH `h_bot = 10.0 m` and `h_bot = 20.0 m`.
- **Exhaustive within-stratum cross-week decoy:** All pairs of distinct `iso_week` tracks within the same `(stratum, class)` combining `(d1, d2)` from one track and `(e1, e2)` from the other, measuring 4-half `spread <= 0.15 ms` (both `< 3.74 ms` and all-lag) and exact one-sided Fisher test.
- **Primary Verdict on `< 3.74 ms` `social` tracks (evaluated on Stratum A alone, and separately reported on A+B):**
  - **`CONFIRMED`:** `n_clear >= 10`, `n_dates >= 4`, `n_deployments >= 2`, `agree_4h >= 75%`, excess over within-stratum cross-week decoy `>= +25 pp` (one-sided Fisher `p <= 0.01`), `>= 75%` of agreeing `< 3.74 ms` tracks excluded by `T-3794` nominal `union_with_same_half` bound (and not flagged `echo_prefers_shifted_seabed`), and noise-control clear-4-half agreement `<= 5%` (`0` noise `< 3.74 ms` false positives).
  - **`REFUTED`:** `n_clear >= 10`, `n_dates >= 4`, and (`agree_4h < 50%` OR `> 50%` of `< 3.74 ms` tracks fail `echo_prefers_shifted_seabed` / `T-3794`).
  - **`UNDERPOWERED / UNDECIDED`:** otherwise (never relax thresholds post-hoc).
- **Stratum C (`T-2994` exploratory bridge):** Extract each listed call's own direct clicks and surface-echo clicks at `call.echo_ms ± 4.0 ms` (using `[-2, +20] ms`, clean-cut guard, `min_cuts = 5`). Compare verified dual-path calls (`min(d_q, e_q) >= 2.0`, `|d_ipi - e_ipi| <= 0.15 ms`, non-edge) inside each exchange:
  - Pair differing by `>= 0.30 ms` -> supports `>= 2` callers.
  - Pair matching `<= 0.15 ms` -> consistent with 1 whale or similar-sized whales (non-unique).
  - Otherwise -> unresolvable by IPI.
  Also report full-file tracker tracks on those 3 files strictly as exploratory.

## 5. Independent Verification
- `check.py` uses **Python 3 stdlib only** (zero imports from `pipeline.py` or `score.py`), re-reads `tracks.tsv` and `bridge_calls.tsv`, recomputes all counts, 4-half/2-half strata, `T-3794` bounds via 42-digit `Decimal` arithmetic, exhaustive cross-week decoys, exact hypergeometric Fisher p-values, noise controls, and Stratum C pairwise verdicts, failing closed on any discrepancy `> 1e-9`.
- `test_offline.py` runs synthetic planted tests covering `< 3.74 ms` genuine maternal codas, stationary seabed bounce (`@crimeacs`), moving-source seabed bounce (`T-3794` Line 54 & `< 3.74 ms`), `float64` spike immunity, HARP rest-gap splitting & fail-closed missing header, `T-2994` two-whale separation, clean-cut isolation/edge-pinning/noise, and `score.py` vs `check.py` parity.
