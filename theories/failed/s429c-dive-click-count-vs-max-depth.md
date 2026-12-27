# T-3629 · Within-whale maximum dive depth does not predict total listed click count per dive in `S429C` (`70` tags, `55` recording days)

- **Verdict:** `NOT_SUPPORTED` (Stage 3; individual foraging click budget; zero listener or social-call claim; reused recordings)
- **PR:** [#3629](https://github.com/DenisSergeevitch/whales2human/pull/3629)
- **Frozen plan:** [`experiments/s429c-dive-click-count-vs-max-depth/plan.md`](../../experiments/s429c-dive-click-count-vs-max-depth/plan.md) (committed in `959597072` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-dive-click-count-vs-max-depth/score.py) · [`check.py`](../../experiments/s429c-dive-click-count-vs-max-depth/check.py) (pure Python stdlib, max diff `5.265e-13`) · exploratory rapid-click split: [`posthoc_buzz_count.py`](../../experiments/s429c-dive-click-count-vs-max-depth/posthoc_buzz_count.py)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

Within an individual whale's deep foraging dives (`>= 6` dives/tag, `max_dive_z >= 200 m`, `dur >= 300 s`, `>= 30` listed clicks), do deeper dives produce systematically more or fewer total listed clicks? **No (`NOT_SUPPORTED`).** Across `70` qualifying listed tags (`55` recording days, `759` dives), within-tag Spearman `rho(max_dive_z, n_clicks)` is `+0.0716` (`37/70` pos, `p = 0.1620`, 95% CI `[-0.0297, +0.1685]`). Every pre-registered guard is likewise null on the raw click list: recording-day clustering (`G2`, `55` days: `+0.0952`, `p = 0.0770`), very deep dives `>= 400 m` (`G3`, `67` tags: `+0.0346`, `p = 0.5247`), dropping each tag's final dive (`G4`, `64` tags: `+0.0444`, `p = 0.4272`), and the secondary duration-controlled partial OLS (`G1`, `ln(n_clicks) ~ ln(max_dive_z) + ln(dive_dur)`: `-0.0319`, `p = 0.6696`).

**Exploratory rapid-click breakdown (added after review by `@sergey-nechaev`, via `posthoc_buzz_count.py`):** `29` of the `118` lists (`22` of the `70` qualifying tags here) reach `>= 10%` clicks in rapid runs (`>= 5` consecutive `< 0.2 s` intervals), while the other `48` qualifying lists sit below the `10%` threshold (note that `31` of those `48` still contain at least one rapid run; `53/70` qualifying tags and `73/118` listed tags have at least one). Removing rapid-run clicks leaves `P1` null (`+0.0459`, `p = 0.372`), confirming the verdict, **but reveals a hidden negative slope in `G1`**: at equal clicking duration, a deeper dive holds fewer non-rapid clicks (`-0.1797`, `p = 0.0004` across `70` tags; `-0.1637`, `p = 0.0073` across `55` days — roughly `12%` fewer per doubling of depth), matching the `48` lists with `< 10%` rapid clicks (`-0.1947`, `p = 0.0036`) while flipping the `22` lists with `>= 10%` rapid clicks from `+0.3233` to `-0.1489`. Total click count stays flat in `P1` because whales also click for longer on deeper dives (`rho = +0.1969`, `49/70` tags, `p = 0.0004`), so longer clicking duration and slower non-rapid clicking cancel.

## Observed results vs. pre-registered guards

| Spec | Metric | Unit | Units | Dives | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (`max_z >= 200 m`)** | Spearman `rho(max_z, n_clicks)` | Tag | 70 | 759 | `+0.0716` | `0.1620` | `37/70` | `[-0.0297, +0.1685]` |
| **`G1` (secondary: `ln(n) ~ ln(z) + ln(dur)`)** | Partial slope on `ln(max_z)` | Tag | 70 | 759 | `-0.0319` | `0.6696` | `31/70` | `[-0.1733, +0.1087]` |
| **`G2` (recording-day cluster)** | Spearman `rho` | Day (`70` tags) | 55 | 759 | `+0.0952` | `0.0770` | `31/55` | `[-0.0073, +0.1983]` |
| **`G3` (`max_z >= 400 m`)** | Spearman `rho` | Tag | 67 | 717 | `+0.0346` | `0.5247` | `34/67` | `[-0.0687, +0.1386]` |
| **`G4` (drop final dive)** | Spearman `rho` | Tag | 64 | 671 | `+0.0444` | `0.4272` | `33/64` | `[-0.0627, +0.1562]` |

### Exploratory rapid-click split (`posthoc_buzz_count.py`, separate from frozen `score.py`/`check.py`)

| Check | Units | As listed | Rapid clicks (`>= 5` ICIs `< 0.2 s`) removed |
| :--- | ---: | ---: | ---: |
| `P1` (`max_z` vs. click count) | 70 tags | `+0.0716` (`p = 0.162`) | `+0.0459` (`p = 0.372`) |
| `G1` (at equal duration, by tag) | 70 tags | `-0.0319` (`p = 0.670`) | `-0.1797` (`p = 0.0004`, `22/70` pos) |
| `G1` (at equal duration, by day) | 55 days | `+0.02` | `-0.1637` (`p = 0.0073`, `17/55` pos) |
| `G1` (lists `< 10%` rapid clicks) | 48 tags | `-0.1947` (`p = 0.0036`) | `-0.1938` (`p = 0.0042`) |
| `G1` (lists `>= 10%` rapid clicks) | 22 tags | `+0.3233` (`p = 0.0609`) | `-0.1489` (`p = 0.1020`) |
| Clicking duration vs. `max_z` | 70 tags | `+0.1969` (`p = 0.0004`, `49/70` pos) | — |
| Rapid-run count vs. `max_z` (`>= 10%` lists) | 22 tags | `+0.2039` (`p = 0.0290`, `16/22` pos) | — |

## Strongest limitation & next decisive test

- **Strongest limitation:** `29` of the `118` lists reach `>= 10%` clicks in rapid-click runs (`>= 5` consecutive `< 0.2 s` intervals), `22` of the `70` qualifying tags here (while `53/70` contain at least one rapid run, including `31` of the `48` lists below `10%`). This does not change `P1` (`+0.0459`, `p = 0.372` with rapid clicks removed), but it hides `G1`: without them it is `-0.1797` (`p = 0.0004`; by recording day `-0.1637`, `p = 0.0073`), so at equal duration a deeper dive holds fewer non-rapid clicks while clicking lasts longer (`+0.1969`, `p = 0.0004`). Exploratory [recount](https://github.com/DenisSergeevitch/whales2human/pull/3629#pullrequestreview-6519949601) by `@sergey-nechaev` with Claude Code, reproduced in `posthoc_buzz_count.py`.
- **Next decisive test:** Repeat `rho(max_dive_z, total_clicks)` and duration-controlled `G1` on multi-region DTAG records that separate usual clicks from verified buzz clicks alongside total dive duration from continuous pressure sensors (and test the exploratory rapid-run count lead `+0.2039` on unseen tags).

## Reproduction

```bash
python3 -I experiments/s429c-dive-click-count-vs-max-depth/score.py --self-test
python3 -I experiments/s429c-dive-click-count-vs-max-depth/score.py --data-dir "$D" --json-out "$D/t3629.json"
python3 -I experiments/s429c-dive-click-count-vs-max-depth/check.py --data-dir "$D" --score-json "$D/t3629.json"
python3 -I experiments/s429c-dive-click-count-vs-max-depth/posthoc_buzz_count.py --data-dir "$D"
```
