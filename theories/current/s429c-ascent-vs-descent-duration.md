# T-3521 · Post-peak acoustic duration is shorter than pre-peak acoustic duration in deep `S429C` dives (`94` tags, `69` recording days)

- **Verdict:** `SUPPORTED` (Stage 3; individual foraging dive timing; zero listener or social-call claim; reused recordings)
- **PR:** [#3521](https://github.com/DenisSergeevitch/whales2human/pull/3521)
- **Frozen plan:** [`experiments/s429c-ascent-vs-descent-duration/plan.md`](../../experiments/s429c-ascent-vs-descent-duration/plan.md) (committed in `757cff5b8` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-ascent-vs-descent-duration/score.py) · [`check.py`](../../experiments/s429c-ascent-vs-descent-duration/check.py) (pure Python stdlib, max diff `5.551e-17`)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags in `P1`, `G1`–`G3`; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

In deep foraging dives (`max_dive_z >= 200 m`, acoustic duration `>= 300 s`, `>= 30` usual clicks), is the acoustic time *after* reaching maximum dive depth (`t_post = t_last_usual - t_peak`) systematically shorter than the acoustic time *before* maximum depth (`t_pre = t_peak - t_first_usual`)? **Yes.** Across `94` qualifying listed tags (`851` dives, `69` recording-day clusters), the log-ratio `d_t = ln(t_post / t_pre)` averages **`-0.3008`** (`p = 0.0001`, `24/94` positive, `70/94` negative, 95% CI `[-0.3814, -0.2186]`, corresponding to geometric mean `t_post / t_pre = 0.740`, or ~26% shorter post-peak acoustic time). The asymmetry holds across every pre-registered guard — very deep dives `>= 400 m` (`-0.3207`, `p = 0.0001`), recording-day clustering (`69` days: `-0.3150`, `p = 0.0001`, `56/69` negative), dropping each tag's final dive (`-0.2609`, `p = 0.0001`, ruling out tag detachment), and all `150` `clall.txt` tags (`-0.2656`, `p = 0.0001`) — and is negative in all 7 regions (post-hoc descriptive breakdown).

**Post-hoc equal-depth check (added after review by `@crimeacs`):** Comparing both sides strictly between equal depths (`d = max(z_first, z_last)` on the exact same `851` dives, via `posthoc_equal_depth.py`) eliminates and slightly reverses the shortfall: `ln(after / before)` moves from **`-0.3008`** (`24/94` pos) to **`+0.1142`** (`52/94` pos, 95% CI `[+0.0249, +0.2086]`; `G1` `+0.1089`, `G2` `69` days `+0.1244`, `G3` drop-last `+0.1041`, `G4` all `124` tags `+0.0961`). Because the last click is deeper than the first in `93/94` tags (median tag-mean `+288.8 m`), **the deeper ascent stop (`T-2978`) accounts for the entire post-peak acoustic duration shortfall**; this is a consequence of `T-2978` rather than a second, separate dive-shape asymmetry (and the small post-hoc positive `+0.1142` across `52/94` tags is not treated as a separate finding).

## Observed results vs. pre-registered guards

| Spec | Unit | Units | Dives | `mean_dt` | `p_val` | Pos units | 95% boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (`max_z >= 200 m`)** | Tag | 94 | 851 | `-0.3008` | `0.0001` | `24/94` | `[-0.3814, -0.2186]` |
| **`G1` (`max_z >= 400 m`)** | Tag | 92 | 811 | `-0.3207` | `0.0001` | `24/92` | `[-0.4106, -0.2306]` |
| **`G2` (recording-day cluster)** | Day (`94` tags) | 69 | 851 | `-0.3150` | `0.0001` | `13/69` | `[-0.3976, -0.2334]` |
| **`G3` (drop final dive)** | Tag | 88 | 762 | `-0.2609` | `0.0001` | `25/88` | `[-0.3495, -0.1696]` |
| **`G4` (all `clall.txt` tags, incl. 32 unlisted sonar)** | Tag | 124 | 1,357 | `-0.2656` | `0.0001` | `33/124` | `[-0.3343, -0.2004]` |

### Post-hoc regional breakdown of `P1` (exploratory, not part of decision gate)

| Region | Tags | `mean_dt` | Pos tags |
| :--- | ---: | ---: | ---: |
| Delaware | 3 | `-0.7972` | `0/3` |
| Kaikoura | 4 | `-0.5589` | `0/4` |
| Mediterranean | 7 | `-0.5375` | `0/7` |
| Azores | 25 | `-0.3759` | `4/25` |
| GoM | 16 | `-0.3331` | `3/16` |
| Norway | 9 | `-0.3118` | `2/9` |
| Dominica | 30 | `-0.0783` | `15/30` |

### Post-hoc equal-depth comparison (added after review by `@crimeacs`)

*Chosen after seeing the frozen result; reproducible via `python3 -I experiments/s429c-ascent-vs-descent-duration/posthoc_equal_depth.py --data-dir "$D"` (separate from frozen `score.py`/`check.py`, which cover only the frozen result):*

| Cohort (same frozen dives) | Units | Dives (`eq`) | Mean `ln(after / before)` between equal depths | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `P1` equal-depth (`>= 200 m`, listed) | 94 tags | 851 | `+0.1142` | `52/94` | `[+0.0249, +0.2086]` |
| `G1` equal-depth (`>= 400 m`, listed) | 92 tags | 811 | `+0.1089` | `53/92` | `[+0.0106, +0.2071]` |
| `G2` equal-depth (recording-day cluster) | 69 days | 851 | `+0.1244` | `38/69` | `[+0.0378, +0.2210]` |
| `G3` equal-depth (drop final dive) | 88 tags | 762 | `+0.1041` | `49/88` | `[+0.0038, +0.2006]` |
| `G4` equal-depth (all `clall.txt` tags) | 124 tags | 1,355 | `+0.0961` | `66/124` | `[+0.0234, +0.1726]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** As shown by the post-hoc equal-depth check above, the `-0.3008` post-peak acoustic shortfall is **fully explained by whales stopping usual clicking deeper on ascent than they start on descent (`T-2978`, `93/94` tags stop deeper)** rather than by a separate physical dive-shape asymmetry; between equal depths, the shortfall disappears (`+0.1142`, `52/94` tags positive). In addition, `clall.txt` records depth only at click timestamps (no continuous pressure-sensor profile).
- **Next decisive test:** Pair continuous pressure-sensor dive profiles (`t_surface_start`, `t_peak_true`, `t_surface_end`) with usual-click boundaries on multi-region DTAGs to test whether full surface-to-surface dive profiles are symmetric once the silent ascent leg is included.

## Reproduction

```bash
python3 -I experiments/s429c-ascent-vs-descent-duration/score.py --self-test
python3 -I experiments/s429c-ascent-vs-descent-duration/score.py --data-dir "$D" --json-out "$D/t3521.json"
python3 -I experiments/s429c-ascent-vs-descent-duration/check.py --data-dir "$D" --score-json "$D/t3521.json"
python3 -I experiments/s429c-ascent-vs-descent-duration/posthoc_equal_depth.py --data-dir "$D"
```
