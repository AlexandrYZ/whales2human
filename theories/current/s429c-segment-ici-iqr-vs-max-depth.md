# T-4089 · Within-segment click-pace spread IQR(ln ICI) vs. deepest listed click depth in S429C (`70` tags)

- **Verdict:** `SUPPORTED` (Stage 3; individual foraging click-segment dynamics; zero listener or social-call claim; reused recordings)
- **PR:** [#4089](https://github.com/DenisSergeevitch/whales2human/pull/4089)
- **Frozen plan:** [`experiments/s429c-segment-ici-iqr-vs-max-depth/plan.md`](../../experiments/s429c-segment-ici-iqr-vs-max-depth/plan.md) (committed in `d6bed665f` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-segment-ici-iqr-vs-max-depth/score.py) · [`check.py`](../../experiments/s429c-segment-ici-iqr-vs-max-depth/check.py) (pure Python stdlib, max diff `5.551e-17`)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

Within an individual tag's deep `> 120 s`-delimited click segments (`>= 6` segments/tag) in `S429C`, does within-segment click-pace spread (`IQR(ln ICI)` over `(0.20, 2.50] s` intervals) systematically widen or narrow with deepest listed click depth (`max_seg_z`)? Across `70` qualifying listed tags (`759` observations), `P1` is **`+0.2276`** (`46/70` positive tags, `p = 0.0001`, 95% CI `[+0.1246, +0.3320]`), with guards `G1` `+0.2360` (`p = 0.0001`), `G2` `+0.2069` (`p = 0.0012`), `G3` `+0.1997` (`p = 0.0006`), `G4` `+0.1230` (`p = 0.0005`), yielding **`SUPPORTED`** under the frozen `p < 0.01` rule across `P1` and `G1`–`G4`.

## Observed results vs. pre-registered guards

| Spec | Units | Observations | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All listed clicks (`max_seg_z >= 200 m`), by tag) | 70 | 759 | `+0.2276` | `0.0001` | `46/70` | `[+0.1246, +0.3320]` |
| **`G1`** (Rapid-click runs removed (`>= 5` consecutive ICIs `< 0.2 s` stripped before segmenting)) | 70 | 760 | `+0.2360` | `0.0001` | `46/70` | `[+0.1302, +0.3419]` |
| **`G2`** (Recording-day clustering (`tag[:-1]`)) | 55 | 759 | `+0.2069` | `0.0012` | `35/55` | `[+0.0833, +0.3277]` |
| **`G3`** (Deeper segments (`max_seg_z >= 400 m`)) | 67 | 717 | `+0.1997` | `0.0006` | `43/67` | `[+0.0896, +0.3028]` |
| **`G4`** (Partial OLS `IQR(ln ICI) ~ ln(max_seg_z) + ln(seg_dur)` controlling segment duration) | 70 | 759 | `+0.1230` | `0.0005` | `49/70` | `[+0.0589, +0.1902]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** `IQR(ln ICI)` over an entire segment pools descent, bottom, and ascent click-pace variation (so deeper dives with longer transit legs can mechanically broaden pace spread).
- **Next decisive test:** Test `IQR(ln ICI)` vs. maximum dive depth restricted strictly to the bottom phase of dives on continuous-pressure DTAGs.

## Reproduction

```bash
python3 -I experiments/s429c-segment-ici-iqr-vs-max-depth/score.py --self-test
python3 -I experiments/s429c-segment-ici-iqr-vs-max-depth/score.py --data-dir "$D" --json-out "$D/t4089.json"
python3 -I experiments/s429c-segment-ici-iqr-vs-max-depth/check.py --data-dir "$D" --score-json "$D/t4089.json"
```
