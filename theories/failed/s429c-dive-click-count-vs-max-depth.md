# T-3629 · Within-whale maximum dive depth does not predict total usual-click count per dive in `S429C` (`70` tags, `55` recording days)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; individual foraging click budget; zero listener or social-call claim; reused recordings)
- **PR:** [#3629](https://github.com/DenisSergeevitch/whales2human/pull/3629)
- **Frozen plan:** [`experiments/s429c-dive-click-count-vs-max-depth/plan.md`](../../experiments/s429c-dive-click-count-vs-max-depth/plan.md) (committed in `959597072` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-dive-click-count-vs-max-depth/score.py) · [`check.py`](../../experiments/s429c-dive-click-count-vs-max-depth/check.py) (pure Python stdlib, max diff `5.265e-13`)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

Within an individual whale's deep foraging dives (`>= 6` dives/tag, `max_dive_z >= 200 m`, `dur >= 300 s`, `>= 30` clicks), do deeper dives produce systematically more or fewer total usual clicks? **No (`NOT_SUPPORTED`).** Across `70` qualifying listed tags (`55` recording days, `759` dives), within-tag Spearman `rho(max_dive_z, n_clicks)` is `+0.0716` (`37/70` pos, `p = 0.1620`, 95% CI `[-0.0297, +0.1685]`). Every pre-registered guard is likewise null: recording-day clustering (`G2`, `55` days: `+0.0952`, `p = 0.0770`), very deep dives `>= 400 m` (`G3`, `67` tags: `+0.0346`, `p = 0.5247`), dropping each tag's final dive (`G4`, `64` tags: `+0.0444`, `p = 0.4272`), and the secondary duration-controlled partial OLS (`G1`, `ln(n_clicks) ~ ln(max_dive_z) + ln(dive_dur)`: `-0.0319`, `p = 0.6696`).

## Observed results vs. pre-registered guards

| Spec | Metric | Unit | Units | Dives | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (`max_z >= 200 m`)** | Spearman `rho(max_z, n_clicks)` | Tag | 70 | 759 | `+0.0716` | `0.1620` | `37/70` | `[-0.0297, +0.1685]` |
| **`G1` (secondary: `ln(n) ~ ln(z) + ln(dur)`)** | Partial slope on `ln(max_z)` | Tag | 70 | 759 | `-0.0319` | `0.6696` | `31/70` | `[-0.1733, +0.1087]` |
| **`G2` (recording-day cluster)** | Spearman `rho` | Day (`70` tags) | 55 | 759 | `+0.0952` | `0.0770` | `31/55` | `[-0.0073, +0.1983]` |
| **`G3` (`max_z >= 400 m`)** | Spearman `rho` | Tag | 67 | 717 | `+0.0346` | `0.5247` | `34/67` | `[-0.0687, +0.1386]` |
| **`G4` (drop final dive)** | Spearman `rho` | Tag | 64 | 671 | `+0.0444` | `0.4272` | `33/64` | `[-0.0627, +0.1562]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `clall.txt` records usual clicks only (omitting foraging buzzes and silent pauses), so a deep dive with more buzzes can show fewer usual clicks even if total acoustic output is unchanged.
- **Next decisive test:** Repeat `rho(max_dive_z, total_clicks)` on multi-region DTAG records that count both usual clicks and buzz clicks alongside total dive duration from continuous pressure sensors.

## Reproduction

```bash
python3 -I experiments/s429c-dive-click-count-vs-max-depth/score.py --self-test
python3 -I experiments/s429c-dive-click-count-vs-max-depth/score.py --data-dir "$D" --json-out "$D/t3629.json"
python3 -I experiments/s429c-dive-click-count-vs-max-depth/check.py --data-dir "$D" --score-json "$D/t3629.json"
```
