# T-2960 · Ascent vs. Descent Transit Click-Pause Asymmetry Across Seven Regions (`S429C`)

- **PR:** [#2960](https://github.com/DenisSergeevitch/whales2human/pull/2960) (`@kviz781`)
- **Stage:** Stage 3 (within-dive transit acoustic duty-cycle asymmetry across 7 regions; zero listener claim)
- **Frozen plan:** [`experiments/s429c-ascent-descent-pause-asymmetry/plan.md`](../../experiments/s429c-ascent-descent-pause-asymmetry/plan.md) (committed and pushed at `61f93fe90` before scoring)
- **Verdict:** **`TRANSIT_PAUSE_ASYMMETRIC`** — during strict transit (`z <= 0.75 * max_dive_z`) of deep foraging dives (`max_dive_z >= 200 m`), sperm whales spend **`+11.10` percentage points more transit time in click pauses (`> 2.50 s`) on ascent (`29.85%`) than on descent (`18.75%`)** across `106` listed `S429C` tags (`507` dives, `70/106` positive, `p_tag = 0.0001`, `95% CI [+0.0651, +0.1575]`, **`7/7` regions positive**, equal-region `+0.1567`, exact `p_region = 0.0156`), persisting under longer silences (`> 5.0 s`: `+0.1092`, `p = 0.0001`), depth-matched mid-water transit (`200 <= z <= 0.75 z_max`: `+0.0833`, `p = 0.0003`), and all `138` `clall.txt` tags (`+0.1261`, `p = 0.0001`).

## 1. Motivation and Scope

Previous `S429C` analyses showed that regular search clicks run ~`9.5%` faster on strict-transit ascent than descent ([T-2463](ascent-descent-click-pace.md)), while initial descent accelerates strongly with depth ([PR #2943](https://github.com/DenisSergeevitch/whales2human/pull/2943), still open). Here we test a complementary axis of transit acoustics: the **fraction of transit time spent in click pauses (`gap > 2.50 s`)** — capturing silent glides, intermittent clicking, and opportunistic mid-water foraging pauses — comparing ascent vs. descent within the same dive across all 7 global regions.

## 2. Dataset, Filtering, and Verification

- **Sources:** Pinned `S429C` files verified by SHA-256 at runtime (never committed): `clall.txt` (`26606776...`) and `ListOfTagsUsed.txt` (`47565640...`).
- **Self-test & independent verification:**
  - `score.py --self-test`: symmetric null gave `d_tag = +0.0019` (`p_tag = 0.5959`); planted `+0.10` ascent pause fraction gave `d_tag = +0.1168` (`p_tag = 0.0001`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 4 cohorts and equal-region means to `max abs diff = 2.776e-17 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

| Cohort / Guard | Tags | Dives | Mean Descent Pause | Mean Ascent Pause | `d_tag` (`asc - desc`) | Pos / Total | `p_tag` | 95% Tag Bootstrap CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`P1` transit `> 2.5 s` (listed)** | **106** | **507** | **0.1875** | **0.2985** | **`+0.1110`** | **70 / 106** | **`0.0001`** | **`[+0.0651, +0.1575]`** |
| `G1` transit `> 5.0 s` (listed) | 106 | 507 | 0.1784 | 0.2876 | `+0.1092` | 68 / 106 | `0.0001` | `[+0.0640, +0.1561]` |
| `G2` mid-water `200..0.75 z_max` | 105 | 546 | 0.1665 | 0.2498 | `+0.0833` | 61 / 105 | `0.0003` | `[+0.0421, +0.1258]` |
| `G3` all `clall.txt` tags `> 2.5 s` | 138 | 748 | 0.2162 | 0.3423 | `+0.1261` | 94 / 138 | `0.0001` | `[+0.0891, +0.1657]` |

### Regional Breakdown (`P1`, 7/7 Regions Positive; Equal-Region Mean `+0.1567`, Exact `p_region = 0.0156`)

| Region | Tags | Mean `d_tag` | Pos / Total Tags |
| --- | ---: | ---: | ---: |
| Azores | 28 | `+0.1577` | 25 / 28 |
| Delaware | 6 | `+0.1101` | 4 / 6 |
| Dominica | 31 | `+0.0089` | 13 / 31 |
| GoM | 20 | `+0.0855` | 11 / 20 |
| Kaikoura | 6 | `+0.1859` | 5 / 6 |
| Mediterranean | 6 | `+0.4482` | 6 / 6 |
| Norway | 9 | `+0.1003` | 6 / 9 |

## 4. Interpretation and Limits

1. **Asymmetric acoustic duty cycle during transit (zero listener claim):** Across all seven regions, ascending sperm whales pause clicking for a markedly larger share of transit time than descending whales (`29.85%` vs. `18.75%`), and nearly the entire difference (`+0.1092` of `+0.1110`) resides in extended silences `> 5.0 s`. Because the asymmetry survives depth-matching to `200 <= z <= 0.75 * max_dive_z` (`G2: +0.0833`, `p = 0.0003`), it is not merely an artifact of whales ceasing clicks early near the surface.
2. **Regional heterogeneity:** Dominica is nearly symmetric (`+0.0089`, 13/31 positive) whereas Mediterranean (`+0.4482`, 6/6) and Azores (`+0.1577`, 25/28) show strong ascent silencing, consistent with lower search motivation or intermittent social/silent gliding on return to the surface.
3. **Next evidence needed:** Pair with raw audio/buzz labels (`S299R`/`S744A`) to separate true silent ascents from feeding-buzz pauses during ascent transit.
