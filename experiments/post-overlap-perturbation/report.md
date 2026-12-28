# Post-Overlap Acoustic and Coda-Type Perturbation in Focal Sperm Whales (`S19A`)

**Verdict:** `NULL_OR_NO_ANSWER_ARTIFACT`
**Destination:** [`theories/failed/post-overlap-perturbation.md`](../../theories/failed/post-overlap-perturbation.md)
**Frozen plan:** [`plan.md`](plan.md) (commit `9db184f471`)
**Framing:** Exploratory reanalysis of familiar Dominica DTAG exchanges (`S19A`, 2014–2016; `S01` used solely as companion input to `tools/no_answer.py`). No discovery or progress-bar check changes.

## 1. Summary of Findings

When a focal sperm whale's (`Focal == 1.0`) coda `i` in `S19A` is overlapped in time by a non-focal whale's coda on the same tag, its immediately following focal coda `i+1` (`0 < gap <= 10.0 s` within the same `(Date, Tag, Bout, Whale)`) shows **no statistically significant post-overlap tempo shift, absolute tempo perturbation, or coda-type switch elevation** within `(Date, Tag, CodaType_i)` strata.

- **Pre-calibration passed on all three primary estimands** across 20 `--world turned` and 20 `--world family` `tools/no_answer.py` null worlds (`<= 2/20` false alarms in every cell):
  - `P1_Delta_tempo`: `0/20` (`turned`), `0/20` (`family`).
  - `P2_Delta_abs_tempo`: `2/20` (`turned`), `1/20` (`family`).
  - `P3_Delta_switch`: `0/20` (`turned`), `0/20` (`family`).
  - Any-estimand false-alarm worlds: `2/20` (`turned`), `1/20` (`family`).
- **Real `S19A` outcomes are null across all three primary estimands** (Bonferroni threshold `alpha = 0.016667`):
  - Every date-cluster bootstrap 95% CI includes `0`.
  - Every within-stratum permutation p-value is `>= 0.1889`.

## 2. Dataset, Deduplication, and Overlap Accounting

| Quantity | Value |
| --- | ---: |
| `S19A` SHA-256 | `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` |
| `S01` `sperm-whale-dialogues.csv` SHA-256 (`no_answer.py` only) | `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` |
| `S01` `DominicaCodas.csv` SHA-256 (`no_answer.py` only) | `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` |
| Total `S19A` rows | `3933` |
| Single-tag near-duplicates removed | `0` |
| Focal rows (`Focal == 1.0`, `Duration > 0`) | `1423` |
| `tools/coda-pairs.csv` S19A second-copy lines (`codaNUM2018` IDs) | `454` (`454`) |
| Focal transitions excluded as second-tag copies | `103` |
| Eligible deduplicated focal transitions (`0 < gap <= 10.0 s`) | `1090` |
| Timestamp-overlapped / non-overlapped eligible transitions | `545` / `545` |
| Diagnostic: transitions with non-empty `overlap_pair` column | `295` |
| Total `(Date, Tag, CodaType_i)` strata / informative strata | `109` / `56` |
| Informative transitions (overlapped / non-overlapped) | `979` (`521` / `458`) |
| Informative `Date` clusters (`B = 2000`, valid draws `2000`) | `17` |
| Total Cochran-Mantel-Haenszel stratum weight `sum w_s` | `212.3730` |

> **Transparent note on `S19A` `Date` strings:** Published `S19A` encodes March 2015 as numeric `03` on some tags (`02-03-2015`, `19-03-2015`, `31-03-2015`) and Hebrew `מרץ` on companion tags (`02-מרץ-2015`, `19-מרץ-2015`, `31-מרץ-2015`), yielding `17` raw `Date` strings across 14 calendar days. Because stratification is by `(Date, Tag, CodaType_i)`, point estimates and within-stratum permutation p-values (`0.1889`, `0.6982`, `0.7186`) are completely unaffected, and merging duplicate March strings can only widen bootstrap CIs that already span `0`.

## 3. Primary Results (`S19A`)

| Estimand | `Delta` (overlapped - non-overlapped) | Date-Cluster 95% CI | `p_perm` (`R=2000`) | LODO Range (Sign Kept?) | `turned` FA | `family` FA | Supported? |
| --- | ---: | --- | ---: | --- | ---: | ---: | --- |
| P1 (`Delta_tempo`) | +0.015521 | `[-0.012026, +0.041683]` | `0.1889` | `[+0.006575, +0.022315]` (Yes) | `0/20` | `0/20` | No |
| P2 (`Delta_abs_tempo`) | +0.004102 | `[-0.012733, +0.021527]` | `0.6982` | `[-0.001058, +0.006667]` (No) | `2/20` | `1/20` | No |
| P3 (`Delta_switch`) | +0.008696 | `[-0.024899, +0.046029]` | `0.7186` | `[+0.001283, +0.014688]` (Yes) | `0/20` | `0/20` | No |

## 4. Pre-Calibration on 40 `tools/no_answer.py` Null Worlds

Overlap was recomputed directly from moved non-focal `(TsTo, Duration)` intervals in every null world (never from stale `pair_category`), with identical `codaNUM2018` two-tag deduplication.

| World Family | Estimand | False Alarms (`<= 2/20` gate) | Null Median | Null Range | Max `|Delta_null|` | Nulls with `|Delta_null| >= |Delta_real|` |
| --- | --- | --- | ---: | --- | ---: | ---: |
| `turned` | P1 (`Delta_tempo`) | `0/20` (PASS) | +0.000102 | `[-0.013353, +0.014866]` | 0.014866 | `0/20` |
| `turned` | P2 (`Delta_abs_tempo`) | `2/20` (PASS) | +0.008206 | `[-0.005497, +0.032200]` | 0.032200 | `12/20` |
| `turned` | P3 (`Delta_switch`) | `0/20` (PASS) | -0.004299 | `[-0.021470, +0.040897]` | 0.040897 | `12/20` |
| `family` | P1 (`Delta_tempo`) | `0/20` (PASS) | +0.004856 | `[-0.013195, +0.013599]` | 0.013599 | `0/20` |
| `family` | P2 (`Delta_abs_tempo`) | `1/20` (PASS) | +0.005399 | `[-0.012157, +0.023651]` | 0.023651 | `15/20` |
| `family` | P3 (`Delta_switch`) | `0/20` (PASS) | +0.009654 | `[-0.040068, +0.041109]` | 0.041109 | `12/20` |

## 5. Secondary Pre-Registered Sensitivity Checks (Non-Decisive)

| Sensitivity Check | Estimand | Eligible (Informative Strata) | `Delta` | Date-Cluster 95% CI | `p_perm` |
| --- | --- | --- | ---: | --- | ---: |
| Stratify & switch on `decision_tree_coda_type` (`0 < gap <= 10 s`) | P1 (`Delta_tempo`) | 1090 (55 strata) | +0.023058 | `[-0.003776, +0.046918]` | `0.0425` |
| Stratify & switch on `decision_tree_coda_type` (`0 < gap <= 10 s`) | P2 (`Delta_abs_tempo`) | 1090 (55 strata) | +0.002368 | `[-0.018330, +0.021415]` | `0.8296` |
| Stratify & switch on `decision_tree_coda_type` (`0 < gap <= 10 s`) | P3 (`Delta_switch`) | 1090 (55 strata) | -0.006150 | `[-0.042727, +0.031875]` | `0.8161` |
| Tighter focal bout continuity (`0 < gap <= 5.0 s`, `guy_coda_type`) | P1 (`Delta_tempo`) | 954 (51 strata) | +0.015175 | `[-0.015704, +0.038825]` | `0.2079` |
| Tighter focal bout continuity (`0 < gap <= 5.0 s`, `guy_coda_type`) | P2 (`Delta_abs_tempo`) | 954 (51 strata) | +0.003624 | `[-0.017148, +0.019676]` | `0.7456` |
| Tighter focal bout continuity (`0 < gap <= 5.0 s`, `guy_coda_type`) | P3 (`Delta_switch`) | 954 (51 strata) | +0.010222 | `[-0.024702, +0.044486]` | `0.6867` |

Even under `decision_tree_coda_type`, `P1_Delta_tempo` (`+0.023058`, `p_perm = 0.0425`) has a date-cluster 95% CI spanning zero (`[-0.003776, +0.046918]`) and does not clear Bonferroni `alpha = 0.0167`.

## 6. Reproduction and Independent Verification

```bash
python3 -I experiments/post-overlap-perturbation/score.py --self-test
python3 -I experiments/post-overlap-perturbation/score.py --data-dir "$D"
python3 -I experiments/post-overlap-perturbation/check.py --data-dir "$D"
```

`score.py` and `check.py` use Python's standard library only; `check.py` has zero imports from `score.py` and independently verifies all hashes, two-tag deduplication, brute-force date-cluster bootstrap CIs, within-stratum permutation p-values, LODO ranges, sensitivity checks, all 40 null worlds, and the final verdict.
