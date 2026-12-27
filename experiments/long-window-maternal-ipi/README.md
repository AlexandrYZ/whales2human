# `long-window-maternal-ipi` — T261227-b201: Long-Window (`<= 300 s`) `< 3.74 ms` Dual-Path IPI on Deep Pacific HARPs

Pre-registered follow-up to `T04` (PR `#4172`, `experiments/social-coda-dual-ipi/`) testing untruncated `<= 300 s` isolated foraging/mixed tracks (`n_pairs >= 40`) on unused blind dates of 21 deep Pacific HARP deployments (`SPIPAN200`) with the `6 files/deployment` Stage-B cap lifted (`30 files/deployment`, `90/stratum`).

## Contents

- [plan.md](plan.md) — Pre-registered protocol, exact constants, overlap exclusions (`±1 day` on all 24 upstream ledgers + pinned `T04` PR `#4172` manifest), dual `h_bot` rules, and verdict thresholds (frozen before accessing any blind audio).
- [t04_exclusions.tsv](t04_exclusions.tsv) — Pinned `121`-row exclusion manifest (`120` Stage-B/C files from `T04` PR `#4172` `results/processed.tsv` + `1` extra duty-cycled `block_utc` date from `results/tracks.tsv`, commit `d976ad150d`).
- [build_schedule.py](build_schedule.py) — Deterministic NOAA GCS metadata-only schedule builder (zero audio downloaded).
- [schedule.tsv.gz](schedule.tsv.gz) — Frozen blind schedule (`4,693` rows: `A = 2,440` across 10 deployments, `B = 2,253` across 11 deployments; `0` overlaps with upstream ledgers or `t04_exclusions.tsv` `±1 day`).
- [pipeline.py](pipeline.py) — Stage-A 30 s foraging/mixed Range screener (`200 ms` refractory), Stage-B HARP rest-aware & `block_utc`-guarded untruncated (`<= 300 s`) echo tracker with global cross-`10 s`-seam `28 ms` refractory, 4-disjoint-half coherent cepstrum, exact-geometry seabed shift probe, and quiet-window noise control.
- [score.py](score.py) — Pure-stdlib scorer (direct-path-only cohort, 5 mutually exclusive echo outcomes under exact stationary seabed geometry, PR `#3794` dual-`h_bot` moving-bottom exclusion + `{10, 20} m` sensitivity, week-aware permutation test, long-window/no-ladd/signflip subgroups, verdicts).
- [check.py](check.py) — Independent Python 3 stdlib verifier (zero imports from `pipeline.py`, `score.py`, or `build_schedule.py`; 42-digit `Decimal` half-plane PR `#3794` & exact-geometry seabed checks; independent 24-ledger + `T04` overlap verification).
- [test_offline.py](test_offline.py) — 10 offline synthetic unit tests (zero network access).

## Offline Synthetic Unit Tests (Requires `numpy`, `scipy`, `soundfile`)

```sh
python3 experiments/long-window-maternal-ipi/test_offline.py
```

Expected output: `ALL 10 OFFLINE TESTS PASSED`.

## Full Blind Execution from NOAA GCS (Requires `numpy`, `scipy`, `soundfile`, `flac` CLI)

```sh
python3 experiments/long-window-maternal-ipi/pipeline.py \
  --schedule experiments/long-window-maternal-ipi/schedule.tsv.gz \
  --out-dir experiments/long-window-maternal-ipi/results

python3 -I experiments/long-window-maternal-ipi/score.py \
  experiments/long-window-maternal-ipi/results/tracks.tsv \
  experiments/long-window-maternal-ipi/results/processed.tsv \
  > experiments/long-window-maternal-ipi/results/results.json

python3 -I experiments/long-window-maternal-ipi/check.py \
  experiments/long-window-maternal-ipi/results/tracks.tsv \
  experiments/long-window-maternal-ipi/results/results.json \
  experiments/long-window-maternal-ipi/results/processed.tsv
```
