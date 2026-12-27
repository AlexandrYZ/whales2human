# `< 3.74 ms` Social-Coda Dual-Path IPI & Bridge to `T-2994`

27 December 2026 · `@rskvazh` · `Stage 1 · HEAR` (Track B.2) · Verdict: **`UNDERPOWERED`** (primary blind `< 3.74 ms` social cohort: `0` direct-cohort / `0` echo-clear tracks in both Stratum A and Stratum A+B; `0` Stratum C single-call bridge verifications; no discovery or progress check changed).

- **Frozen pre-scoring plan:** [experiments/social-coda-dual-ipi/plan.md](../../experiments/social-coda-dual-ipi/plan.md)
- **Replay & data tables:** [experiments/social-coda-dual-ipi/README.md](../../experiments/social-coda-dual-ipi/README.md) · [`results.json`](../../experiments/social-coda-dual-ipi/results/results.json) · [`tracks.tsv`](../../experiments/social-coda-dual-ipi/results/tracks.tsv) · [`bridge_calls.tsv`](../../experiments/social-coda-dual-ipi/results/bridge_calls.tsv) · [`processed.tsv`](../../experiments/social-coda-dual-ipi/results/processed.tsv) · [`schedule.tsv`](../../experiments/social-coda-dual-ipi/schedule.tsv)
- **Sources:** NOAA PIFSC [`SPIPAN200`](../../SOURCES.md#spipan200-pacific-islands-seabed-recordings-at-full-quality) (25 Pacific `200 kHz` HARP deployments) and [`S2873D`](../../SOURCES.md#s2873d-dclde-2018-recordings) (3 `DCLDE 2018` `200 kHz` HF deployments).

## 1. Question & Pre-Registered Design

Following PR `#3412` (where `@crimeacs` showed hard-bottom seabed bounces at `~2.0–3.2 ms` contaminate shallow direct clicks on USWTR Onslow Bay and shift upward by `+(2 * h_bot / z_h) * dt` on the surface echo) and PR `#3794` (moving-source single-pulse seabed-bounce bound `G(d, R, r)`), this study tested two pre-registered questions before opening any blind test audio:

1. **Primary blind question (Track B.2):** On deep seafloor `200 kHz` HARPs (`z_h >= 500 m`, `dt >= 35 ms`) outside all prior IPI / second-pulse files and dates, does a dedicated short-window (`1–90 s`, `ICI < 0.30 s` permitted) coda-plus-echo tracker recover `< 3.74 ms` social-coda IPIs that agree across **all four** chronological disjoint halves (`D1`, `D2`, `E1`, `E2`) within `0.15 ms`, while rejecting both stationary seabed shifts and PR `#3794` moving-source seabed bounces?
2. **Exploratory bridge to `T-2994` ("One whale or two?", Stratum C — not pooled into A/B):** On three reused `T-2994` recordings holding deep level-caller exchanges (`enc 32`, `enc 33`, `enc 51`, `143–227 ms` surface echo), can single-coda dual-path coherent cepstrum (`min_cuts = 5`) verify individual call IPIs and separate simultaneous callers differing by `>= 0.30 ms`?

### Strict Split, Controls & Independent Verification

- **DEV-only calibration (excluded from all blind counts):** `PHR_A_04_110618_095000.x.flac` (`z_h = 540 m`, `h_bot = 10 m`).
- **Pre-scoring freeze & overlap exclusions:** `schedule.tsv` (`4,923` rows: `A = 2,700` across 16 deployments, `B = 2,220` across 12 deployments, `C = 3`) was frozen before any blind audio access with zero exact-file or `±1 day` overlap against all listed prior 200 kHz whale files/stretches (`T-2994`, `T-3086`, `T-3247`, `T-3250`, `T-2959`, `T-2639` `seabed-echo.csv`, `T-2220` `weber-openwhale`) and all listed 10 kHz PIPAN event UTC dates (`T-2639`, `T-2636`, `quake-silence`), plus exact-object exclusions for `peak-spacing` and `bin-origin`. Multi-day 10 kHz cadence/echo scans on some of the same PIPAN deployments and `T-2176`'s unverified automated fastscan on `DCLDE 2018` (zero IPI measured) are disclosed in [plan.md](../../experiments/social-coda-dual-ipi/plan.md).
- **Direct-path-only cohort & seabed-bounce defenses:** Cohort membership depends strictly on direct halves (`min(d1_q, d2_q) >= 2.0`, non-edge `2.24 < lag < 9.96 ms`, `|d1 - d2| <= 0.15 ms`, stratified by `max(d1, d2) < 3.74 ms`). Every direct-cohort track is partitioned into five mutually exclusive echo outcomes (`matched_4h`, `shifted_seabed`, `disagreed_other`, `partial_agree`, `echo_unclear`). Dual mooring heights are enforced where uncertain (`{10, 20} m` for `DCLDE 2018`; `{10, 14.5} m` for `phr_b_*` per `experiments/seabed-copy/region.py`).
- **Fail-closed execution & independent recount:** `pipeline.py` completed with **0 errors** across `4,920` Stage-A 30 s range screens and **0 errors** across `120` Stage-B/C full `.x.flac` downloads (`361` tracks, `11` Stratum C bridge calls). Independent pure-stdlib 42-digit `Decimal` verifier [`check.py`](../../experiments/social-coda-dual-ipi/check.py) returned **`CHECK PASS (0 mismatches)`** against [`score.py`](../../experiments/social-coda-dual-ipi/score.py).

## 2. Primary Blind Results (`UNDERPOWERED`)

| Metric | Stratum A (`social`, `< 3.74 ms`) | Stratum A+B (`social`, `< 3.74 ms`) | Stratum A+B (`all` classes, `< 3.74 ms`) | Stratum A+B (`foraging`, `>= 3.74 ms`) |
| --- | ---: | ---: | ---: | ---: |
| Stage-A files screened (`errs = 0`) | 2,700 (392 pass, 287 fast) | 4,920 (499 pass, 342 fast) | 4,920 | 4,920 |
| Stage-B full files processed (`errs = 0`) | 60 (14 deployments) | 117 (26 deployments) | 117 | 117 |
| Extracted tracks in class | 17 | 64 | 291 | 100 |
| Direct cohort (`min(d1_q, d2_q) >= 2.0`) | **0** | **0** | 11 (`6 foraging`, `5 mixed`) | 8 |
| `n_e_clear` (`matched + shifted + disagreed`) | **0** | **0** | 2 | 3 |
| `matched_4h` | **0** | **0** | 0 | 1 |
| `shifted_seabed` | **0** | **0** | 0 | 0 |
| `disagreed_other` | **0** | **0** | 2 | 2 |
| `partial_agree` (1 clear echo half agrees) | **0** | **0** | 4 | 1 |
| `echo_unclear` | **0** | **0** | 5 | 4 |
| Co-reported `T-3412` 2-half (`compat_2h`) | 0 / 0 | 0 / 0 | **11 / 14 (78.6%)** | 4 / 9 (44.4%) |
| Quiet-window noise control (`tested_4h / clear / match`) | 10 / 0 / 0 | 28 / 0 / 0 | — | — |
| **Pre-registered verdict** | **`UNDERPOWERED`** | **`UNDERPOWERED`** | *(secondary diagnostic)* | *(secondary diagnostic)* |

- **Primary verdict (`UNDERPOWERED` on both Stratum A and Stratum A+B):** Both strata had `n_e_clear = 0 < 10` (and `n_dates = 0 < 4`), triggering the pre-registered `UNDERPOWERED` gate without relaxing any threshold.
- **Why `64` blind `social` tracks (`fast_gap_frac >= 0.25`) produced `0` direct-cohort IPIs:** Across all `64` A+B social tracks (`36` in `kauai_a_05`, `8` in `phr_a_02`, `5` each in `tinian_a_07` and `wake_s_03`, `2` each in `palmyra_ns_09`, `ladd_d_03`, `phr_b_12`, and `1` each in `palmyra_ns_07`, `gofmx-dt_08`, `wake_s_05`, `saipan_a_03`), **not a single track** cleared `min(d1_q, d2_q) >= 2.0` (`max(min(d1_q, d2_q)) = 1.709`, edge-pinned at `2.200 ms`). In dense social bouts (up to `449` pairs in `89.8 s` at `dt = 40.2 ms`), overlapping callers in the same depth band mix inside a single `90 s` arrival-time Hough track, incoherently smearing the coherent cepstrum across chronological halves.

## 3. Secondary Pre-Registered Diagnostics (`direct_only_ab`, `compat_2h`, and `all_low`)

Although the primary `social` 4-half test was underpowered, the pre-registered secondary readouts across **all** A+B track classes (`foraging` + `mixed` + `social`) reveal two concrete mechanisms:

1. **Zero seabed-shift detections (`0 / 11` in `all_low`, `0 / 15` in `direct_only_ab`), vs high 2-half and `q >= 1.5` echo agreement:**
   - **`direct_only_ab` (`@crimeacs q >= 1.5` audit, `< 3.74 ms`):** `21` direct pairs across `ladd_d_03`, `palmyra_ns_07`, `saipan_a_03`, and `phr_b_11`; `15` had clear echoes (`q >= 1.5`), of which **`14 / 15` (`93.3%`) agreed within `0.15 ms`** and **`0 / 15` shifted to the seabed-bounce lag**.
   - **`compat_2h` (`T-3412`-compatible 2-half readout, `< 3.74 ms`):** **`11 / 14` (`78.6%`)** matched within `0.15 ms` across `ladd_d_03` (`2009-05-29`, `2009-07-08`), `phr_b_11` (`2017-10-08`, `2017-11-18`), and `phr_a_01` (`2010-02-15`).
2. **Why `stratum_ab_all_low` had `0 / 11` `matched_4h` despite `11 / 14` `compat_2h` and `14 / 15` `direct_only_ab`:**
   - Cutting `<= 90 s` tracks into 4 halves leaves too few echo cuts per half for *both* `e1_q >= 2.0` and `e2_q >= 2.0` simultaneously: `4 / 11` were `partial_agree` (3 halves `q >= 2.0` agreeing within `0.12 ms`, 4th half `q = 1.03–1.74`, e.g., `Ladd_D_03_090529_084230` at `dt = 274.6 ms`, `D = (3.16, 3.12)`, `E = (3.16, 3.14)`, `bs = 5.08 ms`, PR `#3794` excluded even at `20 m/s` stress) and `5 / 11` were `echo_unclear`.
   - The `2 / 11` `disagreed_other` rows (both `Ladd_D_03_090529_084230` foraging tracks) missed the `0.15 ms` 4-half spread cutoff by `0.01–0.05 ms` — **not** by shifting toward the seabed-bounce lag (`+5.09` to `+5.60 ms`):
     - `dt = 275.38 ms` (`bs = +5.09 ms`): `D = (3.32:3.48, 3.38:5.08)`, `E = (3.22:6.17, 3.18:4.65)` (spread `0.200 ms`, `E` slightly *below* `D`, PR `#3794` excluded at nominal and `20 m/s` stress).
     - `dt = 303.07 ms` (`bs = +5.60 ms`): `D = (3.02:5.91, 3.04:3.29)`, `E = (3.18:2.37, 3.06:1.80)` (spread `0.160 ms`, PR `#3794` excluded at nominal and stress).
   - Similarly, in Stratum B (`PHR_B_11_171118_033230`, `mixed`, `z_h = 590 m`, `dt = 224.73 ms`, `bs = +11.05 ms` at `h_bot = 14.5 m`), all four halves landed at `D = (3.14:2.88, 3.18:1.71)`, `E = (3.16:4.98, 3.14:2.12)` (spread `0.040 ms`, PR `#3794` excluded at nominal and stress), missing the direct cohort only because `d2_q = 1.71 < 2.0`.

## 4. Stratum C — Exploratory Bridge to `T-2994` ("One Whale or Two?")

- **Pre-registered single-call bridge extractor (`bridge_calls.tsv`):** **`0 / 11`** listed `T-2994` deep level-caller codas (`5` in `enc 32`, `2` in `enc 33`, `4` in `enc 51`) reached `min(dir_q, echo_q) >= 2.0`. Six of `11` calls yielded only `3–4` paired direct/echo clicks (`< 5` minimum cuts), and the `5` calls with `5–10` paired cuts peaked at `dir_q <= 1.865` and `echo_q <= 1.408`.
- **Methodological conclusion:** Single-coda coherent cepstrum on 5–10 click deep codas is too short to verify individual caller IPIs on a single seafloor hydrophone.
- **Exploratory observation (not counted toward any blind verdict):** Running the full-file `<= 90 s` tracker on Stratum C file `PHR_B_16_240315_144230.x.flac` (`enc 51`) recovered two distinct verified-or-near-verified IPI clusters in the same depth band (`dt = 154–182 ms`): three `matched_4h` foraging/mixed tracks at `3.66–3.78 ms` (`blk 0, 3, 5`) and adjacent `social`/`mixed` tracks at `2.52–2.66 ms` (`blk 0` simultaneous with the `3.72 ms` whale; `blk 6` `t = 231.7–284.1 s` `partial_agree` `D=(2.58:7.69, 2.60:3.00), E=(2.62:3.14, 2.66:1.25)` overlapping the `enc 51` `2073–2074 s` exchange window). This suggests multi-caller presence in `enc 51` at the encounter level, while leaving individual-coda caller attribution unresolved.

## 5. What Would Settle This Next

1. **For `< 3.74 ms` dual-path IPI on single deep HARPs (`Stage 1 · HEAR`):**
   - Separate isolated maternal/juvenile foraging/mixed tracks (`>= 180–300 s` windows, so each chronological half holds `>= 40–80` clean echo cuts) from overlapping social-chorus bouts; a `90 s` window cap starves 4-half `q >= 2.0` power even when `14 / 15` (`93.3%`) of `q >= 1.5` echoes agree without seabed shift.
   - Lift the `6 files/deployment` Stage-B cap on high-yield deep deployments (`ladd_d_03`, `phr_b_11`, `gofmx-dt_08`, and unused `PIPAN_200` dates) in a fresh pre-registered run.
2. **For `T-2994` ("One whale or two?"):**
   - Single-coda coherent cepstrum (`5–10` clicks) is a dead end; settling caller count inside deep level exchanges requires either single-click high-SNR waveform/cross-correlation IPI extraction validated on known multi-tag ground truth or multi-hydrophone bearing/TDOA separation.
