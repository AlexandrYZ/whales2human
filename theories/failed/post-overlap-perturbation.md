# Post-overlap acoustic and coda-type perturbation in focal sperm whales (`S19A`)

**Verdict:** `NULL_OR_NO_ANSWER_ARTIFACT` (exploratory reanalysis of familiar Dominica DTAG exchanges `S19A`; no discovery or progress-bar check changed).
**Author:** @lebedevilya · **Frozen plan:** [`experiments/post-overlap-perturbation/plan.md`](../../experiments/post-overlap-perturbation/plan.md) (`9db184f471`) · **Full report:** [`report.md`](../../experiments/post-overlap-perturbation/report.md) · **Scorer / verifier:** [`score.py`](../../experiments/post-overlap-perturbation/score.py) · [`check.py`](../../experiments/post-overlap-perturbation/check.py)

## Question and Method

When a focal whale's (`Focal == 1.0`) coda `i` in `S19A` is overlapped in time by a non-focal whale's coda on the same tag (`TsTo_other < TsTo_i + Dur_i` and `TsTo_other + Dur_other > TsTo_i`), does the focal whale's immediately following coda `i+1` (`0 < gap <= 10.0 s` within the same `(Date, Tag, Bout, Whale)`) shift in tempo (`P1`), show larger absolute tempo perturbation (`P2`), or switch coda type more often (`P3`) than matched non-overlapped focal codas in the same `(Date, Tag, CodaType_i)` stratum?

- Two-tag copies from `tools/coda-pairs.csv` (`454` S19A lines mapped via unique `codaNUM2018`) are retained when detecting overlap on each tag and excluded when counting focal transitions (`103` transitions excluded; `0` single-tag near-duplicates).
- Eligible deduplicated transitions: `1090` (`545` overlapped, `545` non-overlapped), yielding `56` informative `(Date, Tag, CodaType_i)` strata (`979` transitions across `17` `Date` strings).
- Pre-calibrated BEFORE unblinding on 20 `--world turned` and 20 `--world family` `tools/no_answer.py` null worlds (recomputing timestamp overlap from moved non-focal calls).

## Results

| Estimand | `Delta` | Date-Cluster 95% CI | `p_perm` | `turned` FA | `family` FA | LODO Range | Supported? |
| --- | ---: | --- | ---: | ---: | ---: | --- | --- |
| P1 (`Delta_tempo`) | +0.015521 | `[-0.012026, +0.041683]` | `0.1889` | `0/20` | `0/20` | `[+0.006575, +0.022315]` | No |
| P2 (`Delta_abs_tempo`) | +0.004102 | `[-0.012733, +0.021527]` | `0.6982` | `2/20` | `1/20` | `[-0.001058, +0.006667]` | No |
| P3 (`Delta_switch`) | +0.008696 | `[-0.024899, +0.046029]` | `0.7186` | `0/20` | `0/20` | `[+0.001283, +0.014688]` | No |

All three estimands passed null-world calibration (`<= 2/20` false alarms in both `turned` and `family` worlds), and all three real-data contrasts are null (every 95% CI spans `0`, every `p_perm >= 0.1889` vs Bonferroni `alpha = 0.0167`). Sensitivity checks (`decision_tree_coda_type`, `gap <= 5.0 s`) agree. Next: test sub-coda click-level timing or inter-coda gap shifts on independent paired-tag recordings with verified caller identity rather than coda-level duration or type switches in `S19A`.
