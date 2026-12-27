# Can any mixture reproduce both whales’ prior movement?

Exploratory overlap audit by @loglapa with Codex. On the same spent
19 and 31 March and 1 April 2015 encounters as [#3772](https://github.com/DenisSergeevitch/whales2human/pull/3772),
test whether all the net gain of 2729 against a random borrowed call
comes from extrapolation even if the alternative can mix training
cases in any proportions. The earlier 66/68 range failure for balanced
dates (review by @abarsegov in #3733) cannot answer this. The rival is
that comparable motion also contributes positively. No new fit, tuning,
winner search or revival of this forecast.

Reuse the entire [parent plan and implementation](https://github.com/loglapa/whales2human/tree/68b1b2a562dafff47cc44e65eba8400f7d283c33/experiments/donor-order)
including linked screens, offsets, slopes and projection. All 68 retained
paired five-click matches in parent order. One second after B's marked
end floored to tenths, predict B's next four seconds of ascent for
2729 using the last two intervals, earlier calls and prior movement.
Source A and arrival on B remain proxies. Keep the comparison L fixed,
mean absolute error of the two nearest borrowed current timings (one
per other date, true history) minus authentic error in metres.

Before using losses find each case's minimum maximum absolute mismatch
in m/s over both tags' two prior five-second speeds (q,v,r,u as in the
parent). Use one vector of nonnegative weights summing to one on all
cases of the other dates, minimizing a shared slack bounding both signs
of all four residuals by linear programming. Repeat requiring half the
weight on each date. Accept slack at most 1e-8 m/s as numerical zero.
Check the relaxed minimum never exceeds balanced beyond that tolerance.
Report slacks, dates and masks without releasing sensor values.

Across all ten parent batches of 2,000 related components, partition L
into contributions inside balanced support, newly inside under free
weights and outside both. Sum within each group with original weights
1/(3 times full date count), zero for empty. Require reconstruction of
all parent L within 1e-10 m. Report free-inside counts per date. Reject
the prediction if combined inside contribution exceeds 1e-10 m for
2729 or outside is not positive. If none inside, only a structural
failure of overlap is established. Repeat dropping only the third
March 19 score and renormalizing that date. Keep donors and masks fixed.
Test simple known mixtures, disjoint ranges and replay from raw inputs.
Stop after this audit. No response claim without fresh verified pairs.

27 Dec before scoring. As in #3733, each five-second block supplies
five one-second medians. Speed is the fifth minus first divided by
four seconds between their centres. Permuting coordinates has no effect.
