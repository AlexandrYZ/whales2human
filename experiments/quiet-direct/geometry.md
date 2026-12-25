# A tighter lower limit on the lead

25 December 2026, 13:01 JST. Retrospective change on the same selected S1812G example and [original plan](plan.md). Same encounter as T-2560 and [#2826](https://github.com/DenisSergeevitch/whales2human/pull/2826). The two local time gaps put the direct arrival at least 4.667 ms before the putative bottom arrival at ±125 μs. The upper bound on the level ratio was 0.56913 under the main noise allowance and 1.67502 at the higher control. At ±250 μs the broad interval overlapped the observed peak. Only 6 of 16 settings gave a level bound. A second implementation has already reproduced this. Can the same geometry delimit a nonoverlapping direct window at ±250 or even ±500 μs? Separate two effects that previously let the gaps imply an unrealistically late direct path. Keep all earlier results.

1. Use the same h in both factors of A. With u the upper bound on g_O W, the expression 2(1−h/H_min)(h−u) is a lower bound on A. It is concave in h, so use the lesser endpoint and clip below at zero. If the expression is negative at either end, zero remains safe. The original bound for A_max remains.
2. Additionally bound any *decrease* in m between O and P. At horizontal range r the mean of the two image distances is

       [√(r²+(x−H)²) + √(r²+(x+H)²)] / 2,   x=h+z−H.

   This is even and convex in x. Here x is positive because g_O>0, so submerging a receiver by Z at fixed horizontal location cannot decrease this mean. Horizontal displacement can reduce the mean by at most √(L²−Z²). Hence the numerator of W is at most

       Z+q√(L²−Z²) ≤ L√(1+q²),   q=g_P,max c_max/(2H_min).

   The last inequality is Cauchy–Schwarz. Take the smaller of this bound and the original, using an upper square root on the original grid. Leave the lower bound on W unchanged. Use the smaller W_max in both p_max and u.

Report both steps, with no other change in the pressure score, sensitivities, exclusions or criteria. Repeat the original geometric simulation with all three envelopes, counting abstentions including nonpositive gap order. The prior run used a (100000,4) matrix of timing errors in O then P order before dropping the 5293 cases exceeding 102 m. Also give the original envelope result drawing errors after dropping those cases (another reading of the plan). Neither reading can produce a missed true lead among informative cases. Keep the original failure at half strength and the higher noise allowance visible even if timings improve.

## Keep the same timestamp when computing both the gap and the direct window

13:03 JST after the two checks above. At 250 μs in the broad box, the smaller windows now clear the bottom peak. At 500 μs they still overlap, with only 32 ticks between nearest centers. A separate calculation on these same arrivals found a way to close this gap (41 ticks, ratio about 0.61244) by accounting for an additional dependence. Reproduce it. This is a post hoc check of an already observed result. No change to the original decision rule.

So far we allowed the bottom peak b at O to be both early (to make g_O large) and late (to delay the direct arrival). Instead keep the same b in both expressions. Write M=L√(1+q²) from step 2 rounded out as before, j the lower g_P, and s_max the upper s at O. Then W≤M/(j−g_O). Since p≤W the original equation implies

    l ≥ A/(2W) = (1−h/H)(h/W−g_O)
      ≥ (1−h/H_min) [ h j/M − (1+h/M)(s_max−b) ] = F(h,b).

The last step uses g_O≤s_max−b and remains safe if the bracket becomes negative because l≥0. Thus the latest possible direct center including measurement error is at most

    e + max [ b − F(h,b) ].

Evaluate just the four corners of the h,b box. The maximand is affine in b and convex in h since j>s_max−b. Intersect this bound with the existing upper endpoint before rounding and padding. All other rules are unchanged. The interval for the lead alone remains that of step 2. In the same synthetic cases verify that the true direct time is no later than the new bound **before** adding a direct-pick error. Keep all original scores and all three refinements in order.
