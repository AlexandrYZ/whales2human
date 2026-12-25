# T-2963 · Does Regular Search-Click Level Scale with Click Interval Beyond 3D Kinematics? (`S299R`)

- **PR:** [#2963](https://github.com/DenisSergeevitch/whales2human/pull/2963) (`@kviz781`)
- **Stage:** Stage 3 (single-whale echolocation range-compensation coupling on Norway baseline tags; zero listener claim)
- **Frozen plan:** [`experiments/s299r-rc-source-level-vs-pace/plan.md`](../../experiments/s299r-rc-source-level-vs-pace/plan.md) (committed and pushed at `0a5004dd6` before scoring)
- **Verdict:** **`INCONCLUSIVE`** — on strictly pre-exposure, unclipped (`zpeak0 < 187.9 dB`) regular search trains (`P1`, `11` day-clusters, `12` tags, `2,214` trains), click level scales positively with click interval beyond 3D kinematics (**`b_bar = +3.5568 dB per ln-unit ICI`**, `10/11` clusters positive, exact `p_cluster = 0.0059`, `p_shift = 0.0020`, `95% CI [+1.4702, +5.8417]`), and passes `G2` bivariate (`+5.1850 dB`, `11/11`, `p_cl = 0.0010`), `G3` including clipped rows (`+4.5519 dB`, `10/12`, `p_cl = 0.0049`), and `G4` all-`BP` (`+3.1007 dB`, `9/12`, `p_cl = 0.0137`). However, the frozen deep-foraging guard **`G1` (`depth_mean >= 200 m`, `10` clusters, `1,320` trains)** keeps the same magnitude (`+3.1401 dB`, `p_shift = 0.0020`, `CI [+0.5059, +6.1885]`) but yields `7/10` positive clusters (`p_cluster = 0.0801 > 0.025`), leaving the overall frozen verdict **`INCONCLUSIVE`**.

## 1. Motivation and Scope

Classical odontocete echolocation range-compensation theory predicts that when searching at longer ranges, whales lengthen their inter-click interval (`ln ICI_med`) and simultaneously increase click output level (`zpeak0`). Here we tested whether `zpeak0` scales positively with `ln(ICI_med)` within day-clusters on strictly pre-exposure, unclipped (`zpeak0 < 187.9 dB`) Norwegian `S299R` regular search trains after controlling for `depth_km`, `vspeed_mean`, `pitch_mean`, and `odba_rms`.

## 2. Dataset, Hygiene, and Verification

- **Source:** Pinned `S299R` `s299r_supplement.csv` (`SHA-256 6727f0d724cfdc52c54b620380b85d944ce3f41bfdc4be2b305550523005587d`, never committed).
- **Hygiene:** Deduplicated exact `(ind, sfromtot)` pairs (first kept); each tag cut strictly before its first `CAS`/`HPS`/`MPS` sonar row (`sfromtot < t_sonar`); excluded DTAG saturation/clipping (`zpeak0 >= 187.9 dB`) in `P1`, `G1`, `G2`, and `G4` (and retained clipped rows in `G3`).
- **Self-test & independent verification:**
  - `score.py --self-test`: AR(1) null gave `b_bar = +0.1566` (`p_cl = 0.8193`, `p_sh = 0.7413`); planted `+5.0 dB / ln-ICI` recovered `+5.6187` (`p_cl = 0.0000`, `p_sh = 0.0050`).
  - Independent pure-Python stdlib `check.py` (zero `numpy`/`scipy`) verified all 5 cohorts and exact `p_cluster` values to `max abs diff = 1.479e-13 < 1e-9`.

## 3. Frozen Results (Seed `20261224`)

| Cohort / Guard | Clusters / Tags / Trains | `b_bar` (`dB / ln-ICI`) | Pos / Total | Exact `p_cluster` | `p_shift` | 95% Cluster Bootstrap CI |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **`P1` pre-sonar unclipped partial** | **11 / 12 / 2,214** | **`+3.5568`** | **10 / 11** | **`0.0059`** | **`0.0020`** | **`[+1.4702, +5.8417]`** |
| `G1` `depth_mean >= 200 m` unclipped | 10 / 11 / 1,320 | `+3.1401` | 7 / 10 | `0.0801` | `0.0020` | `[+0.5059, +6.1885]` |
| `G2` bivariate (no kinematics) | 11 / 12 / 2,214 | `+5.1850` | 11 / 11 | `0.0010` | `0.0020` | `[+3.4869, +6.9584]` |
| `G3` incl. clipped rows (`>= 187.9 dB`) | 12 / 13 / 2,905 | `+4.5519` | 10 / 12 | `0.0049` | `0.0020` | `[+1.9468, +7.5762]` |
| `G4` all-`BP` unclipped | 12 / 13 / 3,729 | `+3.1007` | 9 / 12 | `0.0137` | `0.0020` | `[+0.9380, +5.6572]` |

## 4. Interpretation and Next Evidence Needed

1. **Strong lead, narrow deep-guard miss (zero listener claim):** Across `10/11` pre-sonar day-clusters, slower regular search clicking is associated with ~`+3.56 dB` higher received tag click level per `ln`-unit ICI (~`+2.47 dB` per doubling of ICI), surviving kinematic adjustment (`P1`), bivariate OLS (`G2: 11/11`), inclusion of clipped trains (`G3`), and all-`BP` rows (`G4`). Because `G1` (`depth >= 200 m`, `10` clusters) stays `+3.14 dB` (`p_shift = 0.0020`, `CI > 0`) but has `p_cluster = 0.0801` across 10 clusters, the frozen rule classifies the result as `INCONCLUSIVE`.
2. **Next evidence needed:** Replicate on `>= 20` independent non-clipped deep-foraging deployments outside Norway (e.g., Azores/Dominica DTAGs with calibrated off-axis/on-axis click levels and seafloor altitude) to verify whether deep-bottom range-compensation holds across `>= 80%` of individuals.
