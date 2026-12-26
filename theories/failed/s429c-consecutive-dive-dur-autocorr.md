# T-3630 · Consecutive deep-dive acoustic duration is not serially autocorrelated in `S429C` (`48` tags, `40` recording days)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; individual foraging bout persistence; zero listener or social-call claim; reused recordings)
- **PR:** [#3630](https://github.com/DenisSergeevitch/whales2human/pull/3630)
- **Frozen plan:** [`experiments/s429c-consecutive-dive-dur-autocorr/plan.md`](../../experiments/s429c-consecutive-dive-dur-autocorr/plan.md) (committed in `527967722` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-consecutive-dive-dur-autocorr/score.py) · [`check.py`](../../experiments/s429c-consecutive-dive-dur-autocorr/check.py) (pure Python stdlib, max diff `1.388e-17`)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

Within an individual whale's foraging sequence (`>= 6` consecutive deep-dive pairs per tag, `max_dive_z >= 200 m`, `dive_dur >= 300 s`, `>= 30` clicks, separated by `120 < gap <= 3600 s`), does acoustic dive duration persist from one dive to the next? **No (`NOT_SUPPORTED`).** Across `48` qualifying listed tags (`40` recording days, `470` dive pairs), lag-1 Spearman `rho(dive_dur_k, dive_dur_{k+1})` is `+0.0696` (`28/48` positive, `p = 0.1858`, 95% CI `[-0.0289, +0.1683]`). Every pre-registered guard fails `p < 0.01`: Pearson `r` on `ln(dur)` (`G1`: `+0.1188`, `p = 0.0158`), recording-day clustering (`G2`, `40` days: `+0.0811`, `p = 0.1682`), very deep `>= 400 m` dives (`G3`, `45` tags: `+0.0422`, `p = 0.4207`), and depth-residualized duration (`G4`: `+0.0223`, `p = 0.6600`).

## Observed results vs. pre-registered guards

| Spec | Metric | Unit | Units | Pairs | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (`max_z >= 200 m`)** | Spearman `rho` | Tag | 48 | 470 | `+0.0696` | `0.1858` | `28/48` | `[-0.0289, +0.1683]` |
| **`G1` (Pearson `ln(dur)`)** | Pearson `r` | Tag | 48 | 470 | `+0.1188` | `0.0158` | `30/48` | `[+0.0270, +0.2101]` |
| **`G2` (recording-day cluster)** | Spearman `rho` | Day (`48` tags) | 40 | 470 | `+0.0811` | `0.1682` | `22/40` | `[-0.0307, +0.1908]` |
| **`G3` (`max_z >= 400 m`)** | Spearman `rho` | Tag | 45 | 433 | `+0.0422` | `0.4207` | `25/45` | `[-0.0572, +0.1430]` |
| **`G4` (depth-residualized)** | Spearman `rho` | Tag | 48 | 470 | `+0.0223` | `0.6600` | `27/48` | `[-0.0790, +0.1196]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** Short tag records (mean ~`10` qualifying dive pairs per tag) introduce negative finite-sample Kendall/Marriott-Pope bias on lag-1 autocorrelation (`~ -1/n`, i.e., `~ -0.10`), which could mask a modest positive persistence (`+0.15`–`+0.20`).
- **Next decisive test:** Compute lag-1 submergence-duration autocorrelation on multi-day archival tags (`>= 30` consecutive dives per whale, reducing finite-sample bias below `0.03`) with continuous pressure-sensor surface crossings.

## Reproduction

```bash
python3 -I experiments/s429c-consecutive-dive-dur-autocorr/score.py --self-test
python3 -I experiments/s429c-consecutive-dive-dur-autocorr/score.py --data-dir "$D" --json-out "$D/t3630.json"
python3 -I experiments/s429c-consecutive-dive-dur-autocorr/check.py --data-dir "$D" --score-json "$D/t3630.json"
```
