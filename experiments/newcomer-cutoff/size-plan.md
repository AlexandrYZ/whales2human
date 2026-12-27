# What size of correction could alter the point estimates?

27 December 2026 · @rocketmandrey with OpenAI Codex · post hoc
sensitivity after [the paired result](README.md), before calculating
these limits. Same test table, same [weights and splits](plan.md),
no additional observations or audio. This supplements the cost
estimate with a scale for evaluating a future reconstruction.
It does not estimate smoothing bias.

Take the **original pooled** score on 120, then the pooled paired
hunter score on 68. Allow changes to the estimated two-dimensional
common hunter velocity m at each affected occasion, holding all B
outcomes, weights, identities, eligibility, and the unrounded fixed
development slope s constant. Use four affected sets on each cohort.
First, all its cases. Second, only the 9–11 September 2018 run.
Third, all except that run. Fourth, only 6 July 2020, the logistics
example chosen by case count before the new calculation. In each
case the others are fixed. Do not optimize the choice of dates.

How much would corrected velocities have to move to eliminate
(a) the positive slope numerator and (b) the advantage of s·m
over zero on the **whole** cohort? Measure the change as a weighted
component RMS in m/s over affected rows. Write y for stacked B
velocities in B coordinates, x for stacked U_B m, and use the
diagonal B weights W throughout. For affected entries S let
||d|| be sqrt(sum W d²), report ||d||/sqrt(sum W over S).
Corrections can point in any direction at each occasion and even
depend on the outcome. They need not be physically attainable.

For (a) subtract a multiple of y_S from x_S. Cauchy–Schwarz
gives the minimal norm G/||y_S|| for G=sum W x y across all rows.
For (b) let r=y−s x and Z=||y||² over all rows. Move x_S against
r_S to increase its residual norm to sqrt(Z−||r_outside||²).
By the triangle inequality the shortest change has norm
(sqrt(Z−||r_outside||²)−||r_S||)/s. If a point target already
fails use zero. If a direction has zero norm report explicitly.
Check each bound by constructing the adverse change and recomputing
the same statistic, also at 99% of that distance. A slope with
zero denominator is undefined. Report any failed numerical checks.
Compare analytic and independent arithmetic. No new decision
threshold. Neither bound protects a rotation p-value or an interval,
or covers missing rows, reassigned clicks changing B, or a new fit
of s. An audit of one date cannot bound errors on unexamined dates.
