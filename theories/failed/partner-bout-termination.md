# Partner Coda Duration and Type Match Do Not Predict Focal Bout Termination

- **Verdict:** `NULL_OR_NO_ANSWER_ARTIFACT` (pre-registered listener-frontier test on reused `S19A`; zero listener claim supported)
- **Frozen plan:** [`experiments/partner-bout-termination/plan.md`](../../experiments/partner-bout-termination/plan.md) (`b3c72be59d`)
- **Full report & code:** [`report.md`](../../experiments/partner-bout-termination/report.md) · [`score.py`](../../experiments/partner-bout-termination/score.py) · [`check.py`](../../experiments/partner-bout-termination/check.py) · [`results.json`](../../experiments/partner-bout-termination/results.json)
- **Inputs:** Reused `S19A` (`dswp-2014-2016-retagged-maor-2025.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, deduplicated via `tools/coda-pairs.csv` + single-tag duplicate check) and `S01` (`sperm-whale-dialogues.csv` `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`, `DominicaCodas.csv` `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` for `tools/no_answer.py` null-world generation).

## Summary

In Dominica DTAG exchanges (`S19A`), we tested whether a non-focal partner coda received within `0 < lag <= 10 s` after a focal whale's coda predicts whether the focal whale terminates its bout (`stop = 1` if focal's next coda is `> 30 s` away or absent). Controlling for `(Date, Tag)` fixed effects and focal bout position (`ln(pos_in_bout)` and `(ln(pos_in_bout))^2`) across **`729`** deduplicated focal-with-partner events (`17` dates, `20` `(Date, Tag)` strata, baseline termination rate `0.0700`):

- **Partner duration (`ln_dur_partner`):** `beta = -0.00103`, date-cluster bootstrap 95% CI `[-0.07525, +0.06685]`, within-`(Date, Tag)` permutation `p = 0.9700`, LODO same sign `False` (`[-0.01720, +0.03640]`). Null calibration: `0/20` `turned`, `0/20` `family`.
- **Partner coda-type match (`type_match`, `guy_coda_type`):** `beta = -0.00673`, date-cluster bootstrap 95% CI `[-0.04412, +0.06595]`, within-`(Date, Tag)` permutation `p = 0.7333`, LODO same sign `False` (`[-0.01730, +0.01279]`). Null calibration: `1/20` `turned`, `0/20` `family`.

All pre-registered sensitivities (`T_stop = 15 s` and `60 s`, `decision_tree_coda_type`, `+ ln(Duration_focal) + lag` controls, ridge-stabilized logistic regression, and pre-timeline cross-tag deduplication) agree: neither partner duration nor partner coda-type match/switch predicts focal bout termination (`T_stop = 15 s`: `ln_dur_partner` `p = 0.4306`, `type_match` `p = 0.4555`; `T_stop = 60 s`: `ln_dur_partner` `p = 0.3916`, `type_match` `p = 0.0889`).

## Interpretation and Next Step

The 40-world `tools/no_answer.py` calibration (`0/20` and `0/20` for `ln_dur_partner`; `1/20` and `0/20` for `type_match`) confirms the test is well-calibrated and free of bout-end or truncation artifacts. On real `S19A`, both estimated effects are near zero with wide confidence intervals spanning zero. Next: test whether partner-call acoustic features or overlap timing predict focal dive/movement transitions on independent multi-tag datasets with verified caller identities and continuous posture/depth.
