# Experiment Report: Response Latency Under Vocal Type Matching vs. Switching (`match-response-latency`)

- **Verdict:** `NULL_OR_NO_ANSWER_ARTIFACT`
- **Destination:** [`theories/failed/match-response-latency.md`](../../theories/failed/match-response-latency.md)
- **Frozen pre-registered plan:** [`plan.md`](plan.md) (commit `6d44f4b2e0`)
- **Framing:** Exploratory reanalysis of familiar Dominica DTAG exchanges ([S19A](../../SOURCES.md#s19a-retagged-deployment)); no discovery or progress-bar check changed.

---

## 1. Input Verification and Deduplication

- **S19A (`dswp-2014-2016-retagged-maor-2025.csv`):** SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` (`3,933` rows).
- **S01 companion tables (for `tools/no_answer.py`):** `sperm-whale-dialogues.csv` (`1856c8bf915c...`), `DominicaCodas.csv` (`53dd44fbfb00...`).
- **Two-tag deduplication (`tools/coda-pairs.csv`):** `454` second-tag duplicate rows excluded as listener codas (mapped via unique `codaNUM2018` so identical exclusions apply across real data and `tools/no_answer.py` null worlds).
- **Single-tag duplicate audit:** `78` rows flagged for consecutive within-tag onset gap `< 0.05 s` with identical click count; `62` rows flagged for `click_twice` (`ICI = 0` or `< 15 ms`). Sensitivity `no_single_tag_dup` excludes all pairs touching either flag.

---

## 2. Pre-Calibration on 20 `tools/no_answer.py` Null Worlds

Before evaluating real-data conclusions, the exact primary pipeline (`B_boot = 1000`, `B_perm = 2000`) was run on `20` `--world turned` and `20` `--world family` null worlds.

| Null world | Worlds | False alarms (gate `<= 2/20`) | Match-faster FA | Switch-faster FA | Mean `E3b` | SD `E3b` | Range `E3b` | Real more negative than |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| `turned` | 20 | **0/20** (PASS) | 0 | 0 | `-0.0181` | `0.0891` | `[-0.1226, +0.1319]` | `20/20` |
| `family` | 20 | **2/20** (PASS) | 1 | 1 | `+0.0066` | `0.1404` | `[-0.2829, +0.3902]` | `18/20` |

False-alarm calibration passes (`0/20` in `turned`, `2/20` in `family`). However, real-data `E3b = -0.1816` is more negative than only `18/20` `family` worlds (below the pre-registered `>= 19/20` separation requirement).

---

## 3. Primary Real-Data Results (`0 < lag <= 10 s`, offset-to-onset)

Qualifying deduplicated non-overlapping focal/non-focal response pairs: **N = 837** across **17 dates** and **19 tags** (`435` matches, `402` switches, match rate `51.97%`).

| Estimand | Description | Estimate (`ln lag`) | Latency ratio (`exp`) | 95% Date-Cluster Bootstrap CI | Permutation `p` (2-sided) |
| --- | --- | ---: | ---: | --- | ---: |
| `E1` | Pooled within-`(Date, Tag)` (`18` strata) | `-0.0380` | `0.963x` | `[-0.4272, +0.2590]` | `0.6717` |
| `E2` | Equal-date within-`(Date, Tag)` (`15` dates) | `+0.0973` | `1.102x` | `[-0.2341, +0.4501]` | `0.5752` |
| `E3a` | Within-`(Date, type_B)` (`24` cells) | `+0.0026` | `1.003x` | `[-0.3802, +0.4248]` | `0.9845` |
| **`E3b` (Primary)** | **`(Date, type_A, type_B)` fixed-effects OLS** | **`-0.1816`** | **`0.834x`** | **`[-0.4161, +0.2107]`** | **`0.2609`** |
| `E4` | `E3b` + causally prior listener pace (`N = 690`, `beta_pace = +0.1915`) | `-0.1850` | `0.831x` | `[-0.4447, +0.2912]` | — |

- **Leave-One-Date-Out (LODO) on `E3b`:** range `[-0.2470, +0.0053]` (`same_sign = False` — sign reverses when a single influential date is omitted).
- **Leave-One-Date-Out (LODO) on `E1`:** range `[-0.2211, +0.0516]`.
- **Primary trigger met:** `False`.

---

## 4. Pre-Registered Sensitivity Analyses

| Sensitivity | N | `E1` | `E3a` | `E3b` | `E3b` 95% CI | `E3b` perm `p` | `E4` |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| `win_5s` | 785 | `+0.0026` | `-0.0031` | `-0.2504` | `[-0.4702, +0.1741]` | `0.1504` | `-0.2003` |
| `win_20s` | 845 | `-0.0651` | `-0.0015` | `-0.1975` | `[-0.4311, +0.1889]` | `0.2259` | `-0.2058` |
| `onset_lag_nonoverlap` | 831 | `-0.0046` | `-0.0230` | `-0.1220` | `[-0.2462, +0.0976]` | `0.1339` | `-0.1014` |
| `onset_lag_all` | 1463 | `+0.1108` | `+0.0514` | `+0.2148` | `[+0.0811, +0.4432]` | `0.1219` | `+0.3340` |
| `dt_type` | 837 | `-0.0549` | `-0.0723` | `-0.2006` | `[-0.4704, +0.2124]` | `0.1919` | `-0.2617` |
| `all_diff_whale` | 1213 | `-0.0086` | `+0.0314` | `-0.0166` | `[-0.2467, +0.2825]` | `0.8851` | `-0.0946` |
| `pre_dedup` | 838 | `-0.0329` | `+0.0066` | `-0.1782` | `[-0.4165, +0.2124]` | `0.2604` | `-0.1808` |
| `no_single_tag_dup` | 782 | `-0.0290` | `-0.0271` | `-0.2260` | `[-0.4895, +0.2008]` | `0.2089` | `-0.2470` |

---

## 5. Reproduction

```bash
python3 -I experiments/match-response-latency/score.py --self-test
python3 -I experiments/match-response-latency/score.py --data-dir "$D" --json-out experiments/match-response-latency/results.json
python3 -I experiments/match-response-latency/check.py --data-dir "$D" --results-json experiments/match-response-latency/results.json
```
