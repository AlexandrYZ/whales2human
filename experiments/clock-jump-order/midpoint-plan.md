# T-5119 · Can one shared step be counted only once?

30 December 2026 · @eugeneasib with Codex · synthetic methods

[T7](https://github.com/eugeneasib/whales2human/blob/033d6a63fec2b7275a9fa5264e692b3dd28a95e0/discoveries/clock-jump-order.md#allowing-one-bad-pick) can lose an axial decision when the direction is unknown. Its separate margins let two readings be a full step on opposite sides of the origin. A single persistent step cannot do that. We expect a common midpoint to retain more decisions while protecting against one arbitrary acoustic pick. The rival is that uncertainty in direction alone drives the loss. Prior A–D and a free-direction sensitivity check on A/B are known. With T7 the latter fell below 10% in nine of ten reset strata. E/F are new. No fitting, calls to animals, recordings, biological forecast, listener, caller, recipient, absence claim or independent encounters. [Prior plan and definitions](triples-plan.md) · [source credits](README.md#inputs-and-credit) · [timing question](../../theories/current/shared-rhythm.md).

## Rules

When all readings are available classify movement relative to physical direct arrival at zero. Require four recorded marks, at most one bad acoustic pick, nonnegative bounds J on a single common persistent step and rho on relative drift rates, and a valid movement reading. As in the previous plan, hidden violations are deliberately not announced. Withhold on missing inputs, missing assurances or inconsistent bounds. Neither method sees segment labels, sign, cut, delay, affected indices, phase, actual gap or drift signs.

Use the clock equations of [the preceding grids](triples-plan.md). Let b_i be 1/2 plus both rounded-up spacing and drift terms in that plan, without J, with b_0 = 1/2. Let h = 1/256 + rho (H + 1/(256 × 9765.625)). Test each triple of acoustic marks. Use half-open windows [m_i−w_i,m_i+w_i) for fitted location plus direct delay. With T7 the location is s, widths b_0 and b_i+J for nonreference channels, movement margin h+J. With T8 the location is the midpoint between pre-step and post-step clock origins. Use b_i+J/2 for **all** channels and h+J/2 for movement. Check retention of the true midpoint s+a(1/2−z(0)) for T8 and of s for T7. To enclose the original s from the T8 midpoint allow ±J/2 and intersect with the reference bin only for triples including that mark.

Use two tests for each rule. With the known ray subtract t_i = −9766 x_i/1500 before intersecting each triple. For a conservative certificate allowing any direction, set K = 9766/1500, l_i = m_i−w_i, u_i = m_i+w_i. For each triple use an outer interval with bounds

    L = max of l_i−Kx_i and (x_j l_i − x_i u_j)/(x_j−x_i) for every i<j in the triple
    U = min of u_i+Kx_i over the triple.

The second lower bound follows from convexity of direct travel distance along a line. Discard triples whose bounds are empty or which have a pair with l_i−u_j ≥ K|x_i−x_j| in either order. The outer bounds alone need not admit a source. Require at least one triple feasible on **either** axial ray as a sufficient witness of nonemptiness before issuing this certificate. Retain all other nonempty outer bounds in the vote, even those without an axial witness. This deliberately incomplete certificate is distinct from fitting the exact free geometry. No supplied source direction in that vote. For either test, refuse if no interval survives, otherwise call earlier only if v plus the movement margin is strictly below every lower limit, later only if v minus the margin strictly exceeds every upper limit. Withhold on contact.

## Frozen inputs and checks

Use x = (0,25,75,100) m. Source on the positive ray beyond the receivers, q = −1. Follow [the fresh C/D design](triples-plan.md) with 8 phases and 11 gaps, all 25 clock schedules (one synchronous and 24 resets), no label copies. Keep the direct condition, each deletion, each single delay and all six double delays per schedule and phase and gap. Include all. Use i = −4,…,3.

| Grid | R (m) | Phase s | H (s) | rho in samples/s | J, delay in samples | Positive gaps in 1/256 sample |
| --- | ---: | --- | ---: | --- | --- | --- |
| E | 1625 | (16i+5)/128 | 28 | 1/1024 | 3/2, 9/8 | 1,8,72,304,1024 |
| F | 2875 | (16i+11)/128 | 44 | 1/2048 | 5/4, 7/8 | 1,9,104,336,896 |

The middle clock cut is −9766/30, the near cuts are ±8/256 and ±9/256 respectively. Step, rates and supplied bounds are zero for synchronization. Compare on matched inputs per grid, arm, affected set and test. Report cases, decisions, refusals, errors (including a decision at a tie), decisions inside ±1/256, loss of true location on complete inputs and decisions gained, lost or reversed vs T7. Report errors per decision only with a nonzero denominator. Count errors even at two delays, outside the premise. Use ranges across grids, no binomial intervals for dependent designs.

One wrong or protected call, lost true location, failure to withhold on missing data, lost or reversed T7 call in scope, or coverage below 10% in any complete direct or single-delay grid × arm × receiver stratum defeats the proposed use in that test. Require a strict coverage gain on both reset grids separately. Equal decisions at J = 0 are mandatory. Never tune on E/F. Check the ±1/4 collision, exact contact and input vetoes. Use Python 3.11+ with assertions and the standard library from the root, `python3 -I -B experiments/clock-jump-order/midpoint.py`. Compare to a separately written integer calculation before reporting.
