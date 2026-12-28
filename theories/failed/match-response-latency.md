# Vocal Type Matching Does Not Reliably Shorten Response Latency in Dominica DTAG Exchanges

- **Verdict:** `NULL_OR_NO_ANSWER_ARTIFACT` (exploratory reanalysis of familiar Dominica DTAG exchanges, [S19A](../../SOURCES.md#s19a-retagged-deployment); no discovery or progress-bar check changed).
- **Pre-registered plan:** [`experiments/match-response-latency/plan.md`](../../experiments/match-response-latency/plan.md) (frozen at `6d44f4b2e0`).
- **Full report & verifier:** [`report.md`](../../experiments/match-response-latency/report.md) · [`score.py`](../../experiments/match-response-latency/score.py) · [`check.py`](../../experiments/match-response-latency/check.py).

## Summary

Across **837** two-tag-deduplicated (`454` duplicate rows excluded via [`tools/coda-pairs.csv`](../../tools/coda-pairs.csv)) non-overlapping focal/non-focal response pairs (`0 < onset_B - offset_A <= 10 s`, `17` dates, `19` tags, `435` matches / `402` switches), vocal type matching does **not** reliably reduce listener response latency (`ln lag`) once date and coda-type marginals are controlled:

- **Primary `(Date, type_A, type_B)` fixed-effects OLS (`E3b`):** `-0.1816` (`0.834x`), 95% date-cluster bootstrap CI `[-0.4161, +0.2107]`, within-date permutation `p = 0.2609`, LODO range `[-0.2470, +0.0053]` (`same_sign = False`).
- **Within-`(Date, Tag)` contrasts:** pooled `E1 = -0.0380` (CI `[-0.4272, +0.2590]`, `p = 0.6717`); equal-date `E2 = +0.0973` (CI `[-0.2341, +0.4501]`, `p = 0.5752`).
- **Within-`(Date, type_B)` contrast (`E3a`):** `+0.0026` (CI `[-0.3802, +0.4248]`, `p = 0.9845`).
- **Controlling for listener B's causally prior inter-call pace (`E4`, `N = 690`):** `-0.1850` (CI `[-0.4447, +0.2912]`), while B's own prior pace positively predicts latency (`beta_pace = +0.1915`).
- **`tools/no_answer.py` pre-calibration (20 worlds each):** false-alarm gate passes with `0/20` triggers in `turned` (`E3b` mean `-0.0181`, SD `0.0891`) and `2/20` triggers in `family` (`E3b` mean `+0.0066`, SD `0.1404`). Real `E3b` is more negative than `20/20` `turned` worlds and `18/20` `family` worlds (below the pre-registered `>= 19/20` `family` threshold).
- **Sensitivities:** All non-overlapping sensitivities remain null (`win_5s` `E3b = -0.2504`, `p = 0.1504`; `win_20s` `E3b = -0.1975`, `p = 0.2259`; `onset_lag_nonoverlap` `E3b = -0.1220`, `p = 0.1339`; `dt_type` `E3b = -0.2006`, `p = 0.1919`; `all_diff_whale` `E3b = -0.0166`, `p = 0.8851`; `pre_dedup` `E3b = -0.1782`, `p = 0.2604`; `no_single_tag_dup` `E3b = -0.2260`, `p = 0.2089`). Including overlapping pairs (`onset_lag_all`, `N = 1463`) reverses the point estimate to `+0.2148` (`p = 0.1219`).

## Why This Fails

After adjusting for date, caller type, and listener type, the slight negative point estimate (`-0.1816`) has a wide date-cluster bootstrap interval crossing zero (`[-0.4161, +0.2107]`), fails within-date permutation (`p = 0.2609`), flips sign under leave-one-date-out (`[-0.2470, +0.0053]`), disappears in the within-`(Date, type_B)` contrast (`+0.0026`, `p = 0.9845`) and when non-focal exchanges are included (`-0.0166`, `p = 0.8851`), and does not cleanly separate from `family` no-answer null worlds (`18/20`).

**Next:** Test response latency on independent multi-whale exchange datasets with verified caller/listener identities and acoustic propagation delays rather than further re-slicing Dominica `S19A`.
