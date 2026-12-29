# Repertoire concentration, Pielou evenness & Zipf slope across three oceans (`S02`, `S782M`, `S01`): `MIXED_OR_DATE_DEPENDENT`

- **Status:** Pre-registered exploratory reanalysis of three familiar public coda catalogues ([S02](../../SOURCES.md#s02-pacific-codas), [S782M](../../SOURCES.md#s782m-mediterranean-dialects), [S01](../../SOURCES.md#s01-dominica-dialogues)) — **does not alter any discovery or the translation progress bar**.
- **Plan & full report:** [plan.md](../../experiments/clan-repertoire-evenness/plan.md) (frozen at `feee7df2ec`) · [report.md](../../experiments/clan-repertoire-evenness/report.md) · [score.py](../../experiments/clan-repertoire-evenness/score.py) · [check.py](../../experiments/clan-repertoire-evenness/check.py) · [render_docs.py](../../experiments/clan-repertoire-evenness/render_docs.py) · [inputs.sha256](../../experiments/clan-repertoire-evenness/inputs.sha256) · [results.json](../../experiments/clan-repertoire-evenness/results.json).
- **Owner:** `@lebedevilya` with Antigravity · 2026-12-29.
- **Verdict:** **`MIXED_OR_DATE_DEPENDENT`** (`theories/failed/clan-repertoire-evenness.md`).

## Concise Summary

Across `34,560` cleaned, deduplicated codas (`38,247` raw rows) covering **11/11** qualifying cohorts (`N >= 500`) across three oceans (7 Pacific clans in `S02`, 2 Mediterranean cohorts in `S782M`, 2 Caribbean clans in `S01`), the hypothesis of a narrow universal repertoire-evenness / Zipf concentration regime (`UNIVERSAL_CONCENTRATION`) was **rejected**, while the clean cross-cohort divergence hypothesis (`COHORT_DIVERGENT`) also failed two pre-registered robustness gates, yielding **`MIXED_OR_DATE_DEPENDENT`**:

| Regime / Scope | `C` | Mean `J` | `SD_between(J)` | `ratio_vs_raref(J)` | `ratio_vs_boot(J)` | `I^2(J)` | `p_Q(J)` | Key conclusion |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `RAREF_500` · All 11 cohorts | 11 | `0.7359` | `0.1221` | `9.143x` | `4.129x` | `91.5%` | `1.47e-20` | `J` spans `0.4349` (`S01:EC2`) to `0.8623` (`S02:SH`) |
| `RAREF_500` · Within `S02` (7 clans) | 7 | `0.7919` | `0.0476` | `4.348x` | `1.916x` | `77.6%` | `0.0002` | **Fails `COHORT_DIVERGENT` gate** (`ratio_vs_boot < 2.0`) |
| `RAREF_300` · All 11 cohorts | 11 | `0.7541` | `0.1253` | `6.926x` | `3.960x` | `90.5%` | `5.43e-18` | Similar to `N = 500` |
| `DATE_BALANCED_1PER_DATE` · All 11 | 11 | `0.8805` | `0.0800` | `1.766x` | — | — | — | **Fails `COHORT_DIVERGENT` gate** (`ratio_vs_raref < 2.0`) |
| `DATE_BALANCED_1PER_DATE` · `S02` | 7 | `0.9264` | `0.0239` | `0.779x` | — | — | — | Within-`S02` dispersion disappears under 1/date sampling |
| `LLDO` (omit top date) · All 11 | 11 | `0.7423` | `0.1126` | `9.310x` | `3.938x` | `91.7%` | `5.33e-21` | `S02:REG` rises `0.7347` -> `0.7702` without `2000-04-09` |
| `S02_NUMERIC_ID` · All 11 | 11 | `0.7303` | `0.1187` | `8.850x` | `3.887x` | `90.5%` | `5.90e-18` | Within-`S02` `ratio_vs_boot = 1.689x` |
| `S02_NO_COARSE_1992_93` · All 11 | 11 | `0.7370` | `0.1228` | `9.324x` | `4.098x` | `90.8%` | `7.81e-19` | Coarse-step window exclusion leaves pattern intact |

## Per-Cohort `RAREF_500` Estimates

| Cohort | Ocean | Calls (`D` dates) | Rarefied `K` | Rarefied `J` (boot 95% CI) | `Top-1` | `Top-3` | Zipf `s` (boot 95% CI) | Date-bal. `J` |
| --- | --- | ---: | ---: | --- | ---: | ---: | --- | ---: |
| `S02:FP` | Pacific | 2,479 (27) | `54.13` | `0.8260` `[0.7808, 0.8477]` | `14.16%` | `31.11%` | `1.288` `[1.204, 1.435]` | `0.9469` |
| `S02:PALI` | Pacific | 2,045 (15) | `48.97` | `0.7927` `[0.7552, 0.8171]` | `19.45%` | `38.07%` | `1.339` `[1.233, 1.466]` | `0.9440` |
| `S02:PO` | Pacific | 1,982 (15) | `38.92` | `0.7556` `[0.7011, 0.7979]` | `22.20%` | `43.37%` | `1.556` `[1.451, 1.695]` | `0.9160` |
| `S02:REG` | Pacific | 8,102 (50) | `41.59` | `0.7347` `[0.6431, 0.7899]` | `24.62%` | `48.03%` | `1.538` `[1.458, 1.688]` | `0.8771` |
| `S02:RI` | Pacific | 1,740 (19) | `63.15` | `0.8234` `[0.7602, 0.8693]` | `17.92%` | `32.61%` | `1.203` `[1.079, 1.407]` | `0.9333` |
| `S02:SH` | Pacific | 4,542 (53) | `64.06` | `0.8623` `[0.8180, 0.8855]` | `10.26%` | `25.55%` | `1.165` `[1.061, 1.301]` | `0.9317` |
| `S02:SI` | Pacific | 1,131 (16) | `50.64` | `0.7485` `[0.7003, 0.7918]` | `18.65%` | `44.87%` | `1.386` `[1.264, 1.539]` | `0.9357` |
| `S782M:BAL` | Mediterranean | 2,562 (71) | `18.80` | `0.7185` `[0.6477, 0.7888]` | `33.06%` | `60.20%` | `1.891` `[1.635, 2.133]` | `0.7958` |
| `S782M:HEL` | Mediterranean | 2,299 (41) | `31.43` | `0.7989` `[0.7634, 0.8413]` | `21.57%` | `46.30%` | `1.474` `[1.311, 1.593]` | `0.9038` |
| `S01:EC1` | Caribbean | 6,829 (91) | `21.50` | `0.5994` `[0.5304, 0.6690]` | `49.00%` | `74.17%` | `1.649` `[1.494, 1.858]` | `0.7045` |
| `S01:EC2` | Caribbean | 849 (6) | `14.23` | `0.4349` `[0.3654, 0.5532]` | `73.29%` | `85.22%` | `1.933` `[1.700, 2.319]` | `0.7961` |

## Why It Failed & Key Caveats

- **Both universal concentration and clean cohort divergence fail:** `UNIVERSAL_CONCENTRATION` fails decisively on `RAREF_500` (`SD_between(J) = 0.1221`, `ratio_vs_boot(J) = 4.129x`, `I^2 = 91.5%`, `p_Q = 1.47e-20`; Zipf `s` `ratio_vs_boot = 2.854x`; `Top-1` `4.470x`; `Top-3` `4.540x`). Yet `COHORT_DIVERGENT` also fails two pre-registered gates: date-balanced sampling reduces all-11 `ratio_vs_raref(J)` to `1.766x` (`< 2.0`), and within-`S02` alone gives `ratio_vs_boot(J) = 1.916x` (`< 2.0`).
- **Richness–evenness correlation is date-burst dependent:** Under `RAREF_500`, rarefied richness `K` correlates strongly with evenness (`rho(K, J) = +0.8455`, `p_perm = 0.0016`) and inversely with Zipf slope (`rho(K, s) = -0.9636`, `p_perm = 5.00e-05`) and `Top-1` share (`rho(K, Top-1) = -0.9455`, `p_perm = 1.00e-04`). Under `DATE_BALANCED_1PER_DATE`, `rho(K, J)` collapses to `+0.0636` (`p_perm = 0.8610`).
- **Dominant-date leverage:** Omitting `REG`'s burst day `2000-04-09` (`1,961` calls, `24.2%`) raises `S02:REG` rarefied `J` from `0.7347` to `0.7702`. `S01:EC2` spans only `6` dates (`9/1000` bootstrap fallbacks).
- **Taxonomy-pipeline confound:** `S02` (OPTICS/hierarchical clustering), `S782M` (GMM clustering), and `S01` (DSWP rhythm labels) split codas at different granularities, preventing cross-ocean attribution of concentration differences to vocal ecology rather than clustering definitions.
- **Next:** Measure repertoire concentration in a **taxonomy-free / unified acoustic representation** (e.g., density-equalized relative-ICI kernel entropy or matched-bandwidth embedding dispersion) within single localized callers across `>= 20` independent recording dates per cohort on unseen deployments.
