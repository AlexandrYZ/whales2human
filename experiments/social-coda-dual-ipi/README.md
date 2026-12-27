# `social-coda-dual-ipi` — T04 (Track B.2): `< 3.74 ms` Social-Coda Dual-Path IPI & `T-2994` Bridge

Experiment code and derived blind tables for [theories/current/social-coda-dual-ipi.md](../../theories/current/social-coda-dual-ipi.md).

## Contents

- [plan.md](plan.md) — Pre-registered protocol, overlap exclusions, dual `h_bot` rules, and verdict thresholds (frozen before any blind audio access).
- [build_schedule.py](build_schedule.py) — Deterministic NOAA GCS metadata-only schedule builder (zero audio downloaded; supports `.tsv` and `.tsv.gz`).
- [schedule.tsv.gz](schedule.tsv.gz) — Frozen blind schedule (`4,923` rows: `A = 2,700`, `B = 2,220`, `C = 3`, gzipped `< 200 KB` for PR hygiene).
- [pipeline.py](pipeline.py) — Stage-A 30 s range screener, Stage-B HARP rest-aware & `block_utc`-guarded coda+echo tracker + 4-half coherent cepstrum + exact-geometry seabed probe + quiet-window noise control, and Stratum C exact-click (`who-calls-next/calls.csv`) single-coda extractor.
- [score.py](score.py) — Pure-stdlib scorer (direct-path-only cohort, 5 mutually exclusive echo outcomes, exact stationary seabed-reflection interval over `[h_lo, h_hi]`, PR `#3794` dual-`h_bot` moving-bottom check, `block_utc` overlap guard, week-aware permutation test, verdicts).
- [check.py](check.py) — Independent Python 3 stdlib verifier (zero imports from `pipeline.py`, `score.py`, or `build_schedule.py`; 42-digit `Decimal` half-plane PR `#3794` & exact-geometry seabed checks; fail-closed on missing files/exchanges).
- [test_offline.py](test_offline.py) — 9 offline synthetic unit tests (maternal codas, quiet noise, grazing & large-`dt` stationary seabed bounces, intermediate `h=15 m` DCLDE shift, moving seabed bounces verified not excluded by `T-3794`, `float64` spike immunity, HARP rest splitting, direct `extract_bridge_calls` test with bystander clicks, burst mask, `score.py` vs `check.py` parity, and echo-free dense-coda negative control).
- [results/](results/) — Complete derived blind outputs (`screen.tsv` slimmed to 8 columns, `processed.tsv`, `tracks.tsv`, `bridge_calls.tsv`, `results.json`; zero audio cached; every file `< 300 KB`).

## Instant Offline Replay & Independent Verification (Zero Network, `< 2 s`)

```sh
python3 -I experiments/social-coda-dual-ipi/score.py \
  experiments/social-coda-dual-ipi/results/tracks.tsv \
  experiments/social-coda-dual-ipi/results/bridge_calls.tsv \
  experiments/social-coda-dual-ipi/results/processed.tsv \
  > /tmp/t04_replay.json

python3 -I experiments/social-coda-dual-ipi/check.py \
  experiments/social-coda-dual-ipi/results/tracks.tsv \
  experiments/social-coda-dual-ipi/results/results.json \
  experiments/social-coda-dual-ipi/results/bridge_calls.tsv \
  experiments/social-coda-dual-ipi/results/processed.tsv
```

Expected output: `CHECK PASS (0 mismatches)`, `stratum_a_verdict = "UNDERPOWERED"`, `stratum_ab_verdict = "UNDERPOWERED"`, `n_stage_b_errors = 0`, `n_stratum_c_errors = 0`, `n_tracks_raw = 361`, `n_excluded_block_utc_overlap = 1`, `n_tracks_total = 360`, `n_bridge_calls = 11`.

## Offline Synthetic Unit Tests (Requires `numpy`, `scipy`, `soundfile`)

```sh
python3 experiments/social-coda-dual-ipi/test_offline.py
```

Expected output: `ALL 9 OFFLINE TESTS PASSED`.

## Full Network Replay from NOAA GCS (Requires `numpy`, `scipy`, `soundfile`, `flac` CLI)

```sh
python3 experiments/social-coda-dual-ipi/pipeline.py \
  --schedule experiments/social-coda-dual-ipi/schedule.tsv.gz \
  --out-dir /tmp/t04_full_replay
```
