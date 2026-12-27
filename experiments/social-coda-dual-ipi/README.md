# `social-coda-dual-ipi` — T04 (Track B.2): `< 3.74 ms` Social-Coda Dual-Path IPI & `T-2994` Bridge

Frozen pre-scoring experiment for [theories/current/social-coda-dual-ipi.md](../../theories/current/social-coda-dual-ipi.md).

## Contents

- [plan.md](plan.md) — Pre-registered protocol, overlap exclusions, dual `h_bot` rules, and verdict thresholds (frozen before any blind audio access).
- [build_schedule.py](build_schedule.py) — Deterministic NOAA GCS metadata-only schedule builder (zero audio downloaded).
- [schedule.tsv](schedule.tsv) — Frozen blind schedule (`4,923` rows: `A = 2,700`, `B = 2,220`, `C = 3`).
- [pipeline.py](pipeline.py) — Frozen Stage-A 30 s range screener, Stage-B HARP rest-aware coda+echo tracker + 4-half coherent cepstrum + quiet-window noise control, and Stratum C single-coda extractor.
- [score.py](score.py) — Frozen pure-stdlib scorer (direct-path-only cohort, 5 mutually exclusive echo outcomes, PR `#3794` dual-`h_bot` moving-bottom check, week-aware permutation test, verdicts).
- [check.py](check.py) — Independent Python 3 stdlib verifier (zero imports from `pipeline.py` or `score.py`; 42-digit `Decimal` half-plane PR `#3794` feasibility check).
- [test_offline.py](test_offline.py) — 8 offline synthetic unit tests (maternal codas, quiet noise, stationary & moving seabed bounces, dual `h_bot`, `float64` spike immunity, HARP rest splitting, burst mask, `score.py` vs `check.py` parity).
- [results/](results/) — Complete derived blind outputs (`screen.tsv`, `processed.tsv`, `tracks.tsv`, `bridge_calls.tsv`, `results.json`; zero audio cached).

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

Expected output: `CHECK PASS (0 mismatches)`, `stratum_a_verdict = "UNDERPOWERED"`, `stratum_ab_verdict = "UNDERPOWERED"`, `n_stage_b_errors = 0`, `n_stratum_c_errors = 0`, `n_tracks_total = 361`.

## Offline Synthetic Unit Tests (Requires `numpy`, `scipy`, `soundfile`)

```sh
python3 experiments/social-coda-dual-ipi/test_offline.py
```

Expected output: `ALL 8 OFFLINE TESTS PASSED`.

## Full Network Replay from NOAA GCS (Requires `numpy`, `scipy`, `soundfile`, `flac` CLI)

```sh
python3 experiments/social-coda-dual-ipi/pipeline.py \
  --schedule experiments/social-coda-dual-ipi/schedule.tsv \
  --out-dir /tmp/t04_full_replay
```
