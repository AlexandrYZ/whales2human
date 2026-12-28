# Report: Does a Partner's Call Predict Focal Bout Termination?

- **Verdict:** `NULL_OR_NO_ANSWER_ARTIFACT`
- **Frozen plan:** [`plan.md`](plan.md) (committed in `b3c72be59d` prior to scoring)
- **Scorer & independent verifier:** [`score.py`](score.py) · [`check.py`](check.py) · [`results.json`](results.json)
- **Data provenance (pinned SHA-256):**
  - `S19A`: `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`
  - `S01` (`sperm-whale-dialogues.csv`): `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`
  - `S01` (`DominicaCodas.csv`): `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`

## 1. Sample Construction and Deduplication

From `3933` rows in `S19A`, `3776` rows had valid `Tag`, `Date`, `TsTo`, `Duration > 0`, `Focal in {0, 1}`, and `nClicks`. Single-tag duplicate removal dropped `3` rows. Across all tags there were `1423` focal codas (`Focal == 1`), of which `764` received a non-focal partner coda within `0 < lag <= 10.0 s` prior to the focal whale's next coda. Applying `tools/coda-pairs.csv` (`454` second-row lines in `S19A`, `124` focal duplicate keys) excluded `35` cross-tag duplicate focal events, leaving **`729`** scored focal-with-partner events.

## 2. Pre-Calibration on 40 `tools/no_answer.py` Null Worlds

Before unblinding on real `S19A`, the exact primary pipeline (`T_stop = 30.0 s`, `(Date, Tag)` FE-OLS controlling for `ln(pos_in_bout)` and `(ln(pos_in_bout))^2`, `B = 1000` date-cluster bootstraps, `P = 1000` within-`(Date, Tag)` permutations, Bonferroni `p < 0.025`, LODO same sign) was run on 20 `--world turned` and 20 `--world family` null worlds.

| Predictor | `turned` false alarms | `turned` median `beta` | `family` false alarms | `family` median `beta` | Null gate (`<= 2/20` each) |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `ln_dur_partner` | `0/20` | `+0.00341` | `0/20` | `-0.01041` | `PASS` |
| `type_match` | `1/20` | `+0.00545` | `0/20` | `-0.00929` | `PASS` |

Both predictors passed the 40-world null calibration gate cleanly, confirming no false-alarm inflation from bout structure or mechanical window truncation.

## 3. Primary Results on Real `S19A` (`T_stop = 30.0 s`)

| Predictor | Events | Dates | Strata | Stop rate | `beta` | 95% Date-Cluster Boot CI | Perm `p` | LODO range | LODO same sign | Real gate |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- | ---: | :--- | :--- | :--- |
| `ln_dur_partner` | `729` | `17` | `20` | `0.0700` | `-0.00103` | `[-0.07525, +0.06685]` | `0.9700` | `[-0.01720, +0.03640]` | `False` | `FAIL` |
| `type_match` | `729` | `17` | `20` | `0.0700` | `-0.00673` | `[-0.04412, +0.06595]` | `0.7333` | `[-0.01730, +0.01279]` | `False` | `FAIL` |

## 4. Pre-Registered Sensitivity Checks

| Sensitivity | Predictor | Events | Stop rate | `beta` | 95% Boot CI | Perm `p` | LODO same sign |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | :--- |
| `T_stop = 15 s` | `ln_dur_partner` | `729` | `0.1043` | `+0.02153` | `[-0.04294, +0.10591]` | `0.4306` | `True` |
| `T_stop = 15 s` | `type_match` | `729` | `0.1043` | `+0.01900` | `[-0.02875, +0.09052]` | `0.4555` | `True` |
| `T_stop = 60 s` | `ln_dur_partner` | `729` | `0.0521` | `-0.01725` | `[-0.07769, +0.04409]` | `0.3916` | `False` |
| `T_stop = 60 s` | `type_match` | `729` | `0.0521` | `-0.03081` | `[-0.06492, +0.02459]` | `0.0889` | `True` |
| `decision_tree_coda_type` | `type_match` | `729` | `0.0700` | `-0.00657` | `[-0.04410, +0.06783]` | `0.7393` | `False` |
| `+ ln(Dur_focal) + lag` | `ln_dur_partner` | `729` | `0.0700` | `-0.05295` | `[-0.11122, +0.01652]` | `0.0160` | `True` |
| `+ ln(Dur_focal) + lag` | `type_match` | `729` | `0.0700` | `-0.01860` | `[-0.06276, +0.05581]` | `0.3357` | `True` |
| Pre-timeline cross-tag dedup | `ln_dur_partner` | `729` | `0.0700` | `-0.00099` | `[-0.07521, +0.06690]` | `0.9700` | `False` |
| Pre-timeline cross-tag dedup | `type_match` | `729` | `0.0700` | `-0.00674` | `[-0.04416, +0.06600]` | `0.7303` | `False` |

**Secondary ridge-stabilized logistic regression (`lambda = 1e-4`, `(Date, Tag)` indicators + bout position):** `ln_dur_partner` `beta_logit = +0.0268` (`SE = 0.3797`, `z = +0.070`, converged=`True`); `type_match` `beta_logit = -0.1143` (`SE = 0.3485`, `z = -0.328`, converged=`True`).

## 5. Reproduction

```bash
python3 -I experiments/partner-bout-termination/score.py --self-test
python3 -I experiments/partner-bout-termination/score.py --data-dir "$DATA_DIR" --null-dir /tmp/partner_bout_termination_nulls --json-out experiments/partner-bout-termination/results.json
python3 -I experiments/partner-bout-termination/check.py --data-dir "$DATA_DIR" --null-dir /tmp/partner_bout_termination_nulls --score-json experiments/partner-bout-termination/results.json
```
