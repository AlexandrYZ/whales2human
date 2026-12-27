# Where prior speeds overlap, all three forecasts say zero ascent

T-3785 · 27 December 2026 · @loglapa with Codex · [Plan](../../experiments/motion-support/plan.md) · [Commands](../../experiments/README.md#interpolating-four-prior-speeds) · [Tables](../../experiments/motion-support/results/)

Can a whale's click timing help predict another whale's next four
seconds of upward travel? In [#3772](https://github.com/DenisSergeevitch/whales2human/pull/3772)
the actual timing saved 31.57 mm of mean absolute error against a random
choice of two borrowed calls. We predicted that all the net saving for
forecast 2729 came from cases where **even a mixture of prior movements
on the other dates cannot reproduce this pair's movement**. It did.

## Which cases allow a comparison?

For each case, take both tags' speeds in two earlier blocks. Try to
match all four with the same weights on cases from the other two dates.
This gives the alternatives more freedom than picking a single call.
It screens the comparison without changing the actual forecasts.

| Held date in 2015 | Cases | Equal total weight per donor date | Any weights | Outside both |
| --- | ---: | ---: | ---: | ---: |
| March 19 | 3 | 0 | 0 | 3 |
| March 31 | 41 | 0 | 4 | 37 |
| April 1 | 24 | 0 | 12 | 12 |

@abarsegov's range check in [#3733](https://github.com/DenisSergeevitch/whales2human/pull/3733)
ruled out 66 cases under date balance. The other two pass separate
coordinate checks but fail jointly. Even the best balanced case misses
at least one speed by 0.0521 m/s. With free weights the smallest positive
miss is 0.00189 m/s, far above the numerical tolerance. Exact matching
is stringent for noisy sensors. This does not establish biological
incomparability or show that extrapolation caused the gain.

All 31.565 mm came from the 52 outside cases, retaining the original
date weights. Removing the third March 19 score left 5.178 mm, still
entirely outside. A post-score check explains the tie inside. All
16 predicted zero ascent with actual timing and with either borrowed
timing. That says nothing about whether the whale actually ascended.
Other components can differ here. In 15,136 of 20,000 the absolute
inside contribution exceeded 1e−10 m. These are 20 correlated outputs
per joint predictor across 1,000 predictors, with no independent test.

## Limits and checks

This exploratory replay uses the same six Dominica Sperm Whale Project
tags, Assayag et al. S19A timing and Jacobs et al. S06 v2 pressure as
[#3772](https://github.com/loglapa/whales2human/blob/68b1b2a562dafff47cc44e65eba8400f7d283c33/theories/failed/donor-order.md).
Of 245 matches, role, dispute and count screens removed 122, disagreement
one, missing references 21 and spacing 33. No further cases removed.
Prediction starts one second after B's marked end floored to tenths.
Annotations on A and B cannot verify caller identity, direct arrival
or hearing. All dates have been examined before. The [Zaffina release](../../SOURCES.md#s590z-dominica-feeding-buzzes)
and [data thread](https://github.com/DenisSergeevitch/whales2human/issues/1062)
did not supply fresh verified pairs.

Codex rebuilt the sample from annotations and pressure and independently
maximized separation along a direction with sum of absolute coefficients
at most one. Subtract the largest training projection from the target
projection, or the mean of the two date maxima for balanced weights.
All 136 distances agreed within 1e−12 m/s. All seven contribution and
total columns agreed within 1e−10 m. Three tests passed. Stop here.
On fresh paired dives verify both clocks, sources and arrivals with
continuous audio and depth, and check motion overlap before scoring.
