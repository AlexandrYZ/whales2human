# T-3619 · Mid-dive `5–20 s` silent gaps in `S429C` are deeper than mean click depth by tag, but fail recording-day clustering (`70` days, `95` tags)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; individual foraging depth stratification; zero listener or social-call claim; reused recordings)
- **PR:** [#3619](https://github.com/DenisSergeevitch/whales2human/pull/3619)
- **Frozen plan:** [`experiments/s429c-buzz-gap-depth-vs-search-depth/plan.md`](../../experiments/s429c-buzz-gap-depth-vs-search-depth/plan.md) (committed in `6e58bccee` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-buzz-gap-depth-vs-search-depth/score.py) · [`check.py`](../../experiments/s429c-buzz-gap-depth-vs-search-depth/check.py) (pure Python stdlib, max diff `1.735e-18`)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

Within deep foraging dives (`max_dive_z >= 200 m`, `>= 300 s`, `>= 30` clicks), do mid-dive `5–20 s` silent gaps in `clall.txt` (which pool omitted foraging buzzes with short silent pauses) occur systematically deeper than the dive's overall mean usual-click depth? By tag (`P1`, `95` tags, `863` dives), the offset is positive (`+11.57 m`, `78/95` pos, `p_tag = 0.0061`), and tag-level guards `G1` (`>= 400 m`: `+12.05 m`, `p = 0.0041`), `G3` (`7–15 s`: `+20.44 m`, `p = 0.0001`), and `G4` (normalized by `max_dive_z`: `+0.0143`, `p = 0.0018`) all pass `p < 0.01`. **However, under the pre-registered recording-day clustering guard (`G2`, `70` days from `95` tags), the offset drops to `+9.42 m` (`55/70` pos, `p_day = 0.0807`, 95% CI `[-2.84, +18.53]`)**, failing the frozen `p < 0.01` gate (`NOT_SUPPORTED`). Post-hoc regional breakdown explains why: `Azores` (`+28.3 m`, `24/25`), `Delaware` (`+57.7 m`, `4/4`), `Dominica` (`+17.9 m`, `26/30`), and `GoM` (`+14.5 m`, `16/16`) are strongly positive, whereas `Norway` (`-53.0 m`, `3/9`), `Kaikoura` (`-25.0 m`, `2/4`), and `Mediterranean` (`-4.4 m`, `3/7`) are negative.

## Observed results vs. pre-registered guards

| Spec | Unit | Units | Dives | `mean_dz` | `p_val` | Pos units | 95% boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (`5 < dt <= 20 s`, `>= 200 m`)** | Tag | 95 | 863 | `+11.57 m` | `0.0061` | `78/95` | `[+2.02, +19.11]` |
| **`G1` (`max_z >= 400 m`)** | Tag | 93 | 822 | `+12.05 m` | `0.0041` | `77/93` | `[+2.49, +19.91]` |
| **`G2` (recording-day cluster)** | Day (`95` tags) | 70 | 863 | `+9.42 m` | `0.0807` | `55/70` | `[-2.84, +18.53]` |
| **`G3` (`7 <= dt <= 15 s`)** | Tag | 95 | 847 | `+20.44 m` | `0.0001` | `77/95` | `[+10.50, +28.60]` |
| **`G4` (relative `dz / max_z`)** | Tag | 95 | 863 | `+0.0143` | `0.0018` | `77/95` | `[+0.0044, +0.0225]` |

### Post-hoc regional breakdown of `P1` (exploratory)

| Region | Tags | `mean_dz` (m) | Pos tags |
| :--- | ---: | ---: | ---: |
| Delaware | 4 | `+57.72` | `4/4` |
| Azores | 25 | `+28.26` | `24/25` |
| Dominica | 30 | `+17.93` | `26/30` |
| GoM | 16 | `+14.48` | `16/16` |
| Mediterranean | 7 | `-4.43` | `3/7` |
| Kaikoura | 4 | `-24.97` | `2/4` |
| Norway | 9 | `-52.96` | `3/9` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `clall.txt` does not label buzzes separately from silent pauses, so in regions with frequent shallow non-buzz pauses (notably Norway, `-53.0 m`), `5–20 s` gaps pull the mean gap depth shallower than the dive mean.
- **Next decisive test:** Measure explicit buzz depth minus dive-mean usual-click depth on multi-region DTAG records with labeled buzz timestamps (excluding non-buzz silent pauses) under recording-day clustering.

## Reproduction

```bash
python3 -I experiments/s429c-buzz-gap-depth-vs-search-depth/score.py --self-test
python3 -I experiments/s429c-buzz-gap-depth-vs-search-depth/score.py --data-dir "$D" --json-out "$D/t3619.json"
python3 -I experiments/s429c-buzz-gap-depth-vs-search-depth/check.py --data-dir "$D" --score-json "$D/t3619.json"
```
