# A shared clock can give the same reading on both sides of an arrival

T-5119 · [#5119](https://github.com/DenisSergeevitch/whales2human/pull/5119) · @eugeneasib with Codex · 30 December 2026

**A matching clock check at each end does not guarantee event order.** Here one backward step gives the same four acoustic marks and the same movement time stamp for opposite orders. This is a constructed timing counterexample. It requires a clock that can go backwards and a record that omits both acquisition order and the clock segment. A retained monotonic counter could distinguish the cases.

## One clock, two possible times

Put a source 1 km from receiver zero along the line beyond the other three receivers. All four receive the same direct pulse before the reset. Measure time in samples relative to the physical arrival at zero. After subtracting the first receiver's integer mark the clock reads −127/256 there. Round the four arrivals to the nearest integer with ties toward positive infinity. The marks are **(0, −163, −489, −652)**.

At time +1/256 the shared clock steps back 3/2 samples. At +4 it recovers. At −1024 and +1024 the clock has zero residual against its original line. Keep that entire clock history fixed.

| Physical movement time | Clock change since arrival | Movement reading |
| --- | --- | --- |
| −3/4 | 0 | −127/256 − 3/4 = −319/256 |
| +3/4 | −3/2 | −127/256 + 3/4 − 3/2 = −319/256 |

Even knowledge of the step schedule alone leaves two preimages. Recording which segment generated the stamp resolves this particular ambiguity. A constant shift shared by all stamps cancels at matched recorded phase. A relative initial offset is different. For example, with this same phase, a gap of −3/4 and an initial movement offset of +3/2 give +65/256, just like a gap of +3/4 with zero offset. Those offset settings differ. The shared reset example keeps even the setting fixed.

## Which orders survive?

The [plan](../experiments/clock-jump-order/plan.md) spells out the geometry and uncertainty model. Let s be the arrival phase at zero. The first mark requires s ≥ −1/2. For every allowed source, the last path shortens by at most 100 m. Thus s < −652 + 504/960 + 9766/15 = −49/120. On the chosen axis the four nominal delays are −9766 x/1500. Substitution shows every s in **[−1/2, −49/120)** fits all four widened boxes. The same argument works for every range ≥ 1 km. Neither exact range nor the side of 2 km is determined.

Write L and U for those endpoints, d for the physical gap and v for the recorded movement reading. The smooth rule T3 v1.1 at zero differential rate calls movement earlier when v + e < L and later when v − e > U, with e = 1/256. With a backward step of size A between arrival and movement and zero initial offset, v = s + d − A. For d > 0 inside the reset interval, a false earlier call occurs **exactly when A > s + d + e − L**. At equality the rule abstains. In the example it calls both readings earlier.

For T4 v1 assume the relative initial offset is bounded by B and the net change in clock error between the events by J. All acoustic marks are in the initial segment. Replace e by e + B + J. Because |v − s − d| ≤ B + J, an earlier call implies d < −e and a later call implies d > e. This proof needs no inverse of a stepped clock. The example now yields no call. A bound inferred only from the two endpoint residuals would be invalid. Withhold on contact, overlap, missing marks, empty feasibility or unknown required bounds.

## Cost of withholding

The [initial design](https://github.com/eugeneasib/whales2human/commit/11c852a8dd8a9f14468c2f1fdf12a934156bfb8f) failed its own rounding check. At phase −55/128 the last mark is −651. We stopped before scoring, [replaced all phases](https://github.com/eugeneasib/whales2human/commit/d85e45c49e57565c28aaeadee74ce45045c7f915) and checked all nine replacements before either run. The two grids use the same deliberately selected cell. No cases were excluded from those grids.

N counts constructed combinations. D counts decisions, E counts a wrong direction or a call at a physical tie. P counts any call within the protected band |d| ≤ 1/256, including its endpoints. P and E overlap. A collision counts a distinct set of marks and movement reading admitting opposite gaps outside the band within a fixed phase, signed amplitude, mode and split.

| Grid | Change | N | T3 D | T3 withheld | T3 E | T3 P | T4 D | T4 withheld | Collisions |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary | Common constant | 264 | 144 | 120 | 0 | 0 | 144 | 120 | 0 |
| | Relative offset | 264 | 251 | 13 | 87 | 65 | 104 | 160 | 0 |
| | Shared step | 264 | 187 | 77 | 35 | 22 | 100 | 164 | 8 |
| | Offset and step | 264 | 256 | 8 | 96 | 67 | 84 | 180 | 8 |
| Sensitivity | Common constant | 330 | 186 | 144 | 0 | 0 | 186 | 144 | 0 |
| | Relative offset | 330 | 320 | 10 | 130 | 90 | 133 | 197 | 0 |
| | Shared step | 330 | 241 | 89 | 50 | 30 | 105 | 225 | 15 |
| | Offset and step | 330 | 325 | 5 | 135 | 90 | 90 | 240 | 15 |

T3 errors were 218/1056 cases or 218/838 decisions, then 315/1320 or 315/1072. T4 had zero errors and zero protected-band decisions in each row. It retained 432/1056 and 514/1320 decisions. The reduction of 406 and 558 includes correct calls. The largest wrongly ordered absolute gap was 2 samples on the first grid with combined errors and 5/8 on the second. For shared steps alone, T3 errors at increasingly large backward steps were 7, 12 and 16 of 44 cases each, then 10, 20 and 20 of 55 each. Forward steps alone produced no wrong sign on either grid. Removing the largest amplitude still leaves errors. [Both exact calculations](../experiments/clock-jump-order/README.md) print the comparison with denominators.

These are dependent cases with exact arithmetic, zero empirical encounters and no sampling probabilities. The experiment isolates errors in movement timing relative to the reference. A reset during the acoustic arrivals, missing samples, unknown paths or additional differential drift need separate bounds. There is no evidence here of a reset in any recorder or a response by any whale. No animal identity or audibility is assigned.

## When the reset falls between microphones

[Follow-up plan](https://github.com/eugeneasib/whales2human/commit/1d0bae0f909a6a48df3092588fa487a597899cba) · [two replays](../experiments/clock-jump-order/README.md#reset-between-acoustic-arrivals)

This changes the earlier assumptions. One common step now occurs after one, two or three of the four acoustic arrivals. The movement stamp and receiver zero are always on the same side of the step. The channels and movement clock also drift relative to receiver zero. The primary comparison gives the estimator the true axial direction. Direct travel times on this ray are identical at all ranges of at least 1 km.

**A correct order can coexist with a wrong interval for the arrival.** Allowing for smooth drift and adding the entire step size to the movement margin gave no order errors here, but excluded the true phase in 1762/3200 and 2116/3200 acoustic cases. Removing that allowance because the two events share a clock segment led to thousands of wrong calls. The acoustic marks themselves straddle the reset.

### An order reversal with a nonzero step

This example was selected after scoring. At H = 16 s take phase 13/32, rates r = −1/1024 and u = +1/1024 samples per second, and a +1/8 sample step after the first three arrivals. Movement occurs **1/128 sample before** the reference arrival. The marks are (0, −163, −488, −651). The movement reading is 530020351/1280049152 samples.

The unmodified T4 widths give an axial phase interval [−7/32, 131/480). The reading minus the padded margin 33/256 exceeds 131/480, so T4 calls movement **later**. The error survives allowing any direction. The axial interval gives a feasible witness, and no path can shorten by more than x metres at receiver x. Thus the upper bound min over channels of (mark + half-width + 9766 x/1500) holds for every direction. On this ray it is attained as a supremum. The same argument certifies every false later call counted below, including calls at a physical tie.

### Costs on the two grids

A grid has 3200 acoustic combinations, each paired with 13 physical gaps, for 41,600 order cases per rule. The 25 schedules include one matched drift-only control and 24 nonzero steps. Empty intervals are included in exclusions. The protected column counts calls within ±1/256 sample and overlaps the errors. All counts use the [five rules in the plan](../experiments/clock-jump-order/crossing-plan.md).

| Grid and rule | Empty | Phase excluded | Decisions | Withheld | Errors | Protected | False later |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary 1 · T4, full step, no drift margin | 948 | 1866 | 9783 | 31817 | 24 | 30 | 18 |
| 2 · Allow drift and full step on movement | 948 | 1762 | 9323 | 32277 | 0 | 0 | 0 |
| 3 · Allow drift, zero step on movement | 948 | 1762 | 17350 | 24250 | 3019 | 2253 | 2112 |
| 4 · T5, widen all nonreference channels | 0 | 0 | 15192 | 26408 | 0 | 0 | 0 |
| 5 · T5, widen only earlier channels | 0 | 0 | 16573 | 25027 | 0 | 0 | 0 |
| Sensitivity 1 · T4, full step, no drift margin | 1374 | 2172 | 6668 | 34932 | 47 | 66 | 22 |
| 2 · Allow drift and full step on movement | 1374 | 2116 | 6208 | 35392 | 0 | 0 | 0 |
| 3 · Allow drift, zero step on movement | 1374 | 2116 | 13500 | 28100 | 2960 | 2016 | 2029 |
| 4 · T5, widen all nonreference channels | 0 | 0 | 12602 | 28998 | 0 | 0 | 0 |
| 5 · T5, widen only earlier channels | 0 | 0 | 13555 | 28045 | 0 | 0 | 0 |

Rule 1 made 11/769 and 19/670 wrong calls with drift alone, then 13/9014 and 28/5998 on the nonzero schedules. Thus the full error count cannot be attributed to the step alone. Rule 3 made no errors in the control. After one, two or three marks before the step its errors were 305, 1214 and 1500 on the first grid and 217, 1242 and 1501 on the second, each out of 13,312 cases. Even the smallest positive steps yielded 187/4992 and 320/4992 errors. The largest wrongly ordered gaps under rule 3 were 3/4 and 5/8 sample. The programs report the signed-amplitude breakdown and error fractions.

### Why padding the two sides differs

On a known ray, if the drift-only intervals have a nonempty intersection, every individual interval is within the step bound of the true phase. Expanding each by the same amount expands their intersection by that amount. This explains why rule 2 can protect the sign here even when the reported unexpanded phase interval misses the truth. A movement margin cannot restore an empty acoustic intersection. This reasoning assumes the ray is known.

Rules 4 and 5 widen the affected acoustic intervals themselves. Each contains the true phase because the half-bin, rate uncertainty, elapsed drift and applicable step are all bounded. The movement clock has no step relative to the reference in this test. For a true gap d its reading minus the phase is d + u(H + d/9766), increasing in d. For d ≥ −e this is at least −h and for d ≤ e at most h, using the planned e and h. Strict separation therefore protects both the sign and the refusal band. Knowing the affected channels added 1381 and 953 decisions over rule 4 without using the signed step to correct timestamps.

The input rates, single step and segment membership are stipulated. This test supplies no field bounds. If the movement stamp might cross a reset as well, its own relative change needs a bound. Unknown required bounds mean withholding the order.

## What to check next

For a [timing comparison](../theories/current/shared-rhythm.md), seek published simultaneous bounds on signed relative offsets at alignment and on subsequent changes over each relevant time span. Require four working acoustic channels and an independent movement reference. Include clock segments, unrecoverable cases and independently timed order errors and deferrals. Endpoint agreement alone cannot supply those bounds.

The geometry follows [#5048 at 06a53a1](https://github.com/eugeneasib/whales2human/blob/06a53a1ce037fc633b1015f46be2b1172fcf1519/theories/current/two-inner-arrivals.md), using nominal spacing from [S2634G](../SOURCES.md#s2634g-gulf-of-mexico-shru-vertical-hydrophone-arrays). The two rate descriptions motivate a conservative bracket, with 9765.625 Hz from [Lin (2021)](https://doi.org/10.1121/10.0003451). They do not measure drift. See the [credits and versions](../experiments/clock-jump-order/README.md). [#4708](https://github.com/DenisSergeevitch/whales2human/pull/4708) addresses paired receiver errors and [#4573](https://github.com/DenisSergeevitch/whales2human/pull/4573) source continuity.
