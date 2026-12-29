# T-4994 · How early can a direct pulse reach the 200 m receiver?

@ignatnikitenko with OpenAI Codex · [#4994](https://github.com/DenisSergeevitch/whales2human/pull/4994) · [Plan](../../experiments/slope-quarter/plan.md)

The [Slope 2018 proposal](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8180817527)
predicts the arrival at 200 m a quarter of the way in time from 175 to
275 m. That is exact for a plane wave. **A direct pulse with a curved
front can arrive 6.108 samples early at 1 km**, even with perfect clocks.
A symmetric one-sample screen would discard this correct match. The
threshold is ours. The proposal left it open.

We used the nominal [S2634G](../../SOURCES.md#s2634g-gulf-of-mexico-shru-vertical-hydrophone-arrays)
line and 9766 Hz from Ying-Tsong Lin, WHOI, BOEM and NOAA NCEI, as
recorded in 5ab0159a8. The 250 m channel plays no part. Unlike the
[Canyon echo test](canyon-ray.md), this calculation uses no measured
arrivals. It leaves the [Gulf pace comparison](../../discoveries/pace-of-the-hour.md)
and every Slope recording untouched.

## A one-sided allowance

Let R be the distance to the 175 m receiver in metres and R + d the
distance to 275 m. Take R ≥ 1000 and −100 ≤ d ≤ 100. These triangle
inequalities allow every direction including both axial limits. Assume
one point source, straight paths and uniform speed 1500 m/s.

The predicted path length is A = R + d/4. The actual length B to 200 m
satisfies

    B² = (3 R² + (R+d)²)/4 − 25 × 75
       = A² − 3(10000 − d²)/16.

This follows by interpolating squared distance, a quadratic in receiver
depth with leading coefficient one. Thus the excess A − B is nonnegative,
zero on the axis, and otherwise decreases with R at fixed d (divide the
subtracted term by A + B). For known true d, substitute the smallest
allowed R to get the sharp upper limit.

For unknown d the derivative of A − B with respect to d is
(1 − (R+d)/B)/4. It changes from positive to negative at B = R+d,
since B² − (R+d)² = −3(d² + 2Rd + 2500)/4. The unique maximum is at
d = √(R² − 2500) − R. The source then lies halfway in depth between
200 and 275 m, at 237.5 m. The maximum in samples is −3d/4 × 9766/1500.

| Minimum R | Plane wave | Maximum early arrival | Exceeds one sample before rounding? |
| --- | ---: | ---: | --- |
| 1 km | 0 | 6.107570 | Yes, even allowing one sample of rounding |
| 5 km | 0 | 1.220781 | Yes, rounding could hide it |
| 10 km | 0 | 0.610379 | No |

Two of three maxima exceed one sample. Only the first exceeds two.
Solving for a one-sample maximum gives R = (2500 + h²)/(2h) =
6103.852396 m with h = 4 × 1500/(3 × 9766) m. This covers geometry
alone. The three distances probe the envelope, so these counts give
no frequency of errors at sea.

Run `python3 -I experiments/slope-quarter/check.py` from the root.
The [replay](../../experiments/slope-quarter/check.py) reconstructs the
source from endpoint ranges and checks all three distances in Cartesian
coordinates. The maxima and threshold agree within 1e-8 sample.

## What could be checked on Slope?

With independent evidence for R ≥ 1 km and only half-sample rounding
per mark, keep predicted minus observed residuals from −1 to +7.108
samples inclusive (upper end rounded outward). The rounding allowance
is 0.5 × (0.75 + 0.25 + 1). Do not substitute a rounded delay for the
true d to narrow this interval. Without a range floor, abstain from
this screen. Passing cannot establish a direct path, bearing or caller.

Test this interval on independently localized calibration pulses with
verified ranges and clock errors within the budget. One verified miss
would defeat its use under those conditions. Array bending, refraction
and picking different peaks could all invalidate the model. Compare
against displaced pulse matches before relying on its selectivity.
