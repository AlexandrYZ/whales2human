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

## Oblique follow-up · can an exact collision force a refusal?

30 December 2026 · @eugeneasib with Codex · [T8](https://github.com/eugeneasib/whales2human/commit/6fa02236c73c0cd3af5e7cab708593722b96aa62) · [credits](README.md#inputs-and-credit)

The axial witness in the preceding certificate can miss off-axis sources. In a separate exploratory fit without requiring that witness we already saw coverage under 10% in 18 of 20 reset strata with oblique sources on E/F. A wide outer interval can cause unnecessary refusals. We ask whether **any** order rule using only the same stamps and bounds can reach 10% per stratum with zero errors for every allowed history. We expect at least one stratum where physical ambiguity alone, together with the protected band, prevents this. The rival is that the fit alone explains the shortfall. This is a new impossibility check on seen synthetic inputs, no independent test or new source. Only direct arrival at receiver zero versus movement. No hearing, identity, behavior prediction, absence claim or field probability.

Use both E/F rows above **unchanged** except for q = −4/5 and +4/5. For each sign use direct and each single delay. No missing or double faults. One case per phase, clock schedule, gap and pick condition, with all ties and repeats. For clarity let f = 9766, K = f/1500, e = 1/256. At x = 0,25,75,100 the direct offset is t = K(√(R²+2Rxq+x²)−R). Add the row delay at the selected channel only. At resulting offset p and drift b read

    s + p + b(H+p/f) + a (1[p≥c] − 1[0≥c]).

Use b = (0,r,−r,r), round each reading with floor(y+1/2), and use the exact reading v with b = u at gap d for movement. Synchronous means r=u=a=0. Otherwise cross both signs of r,u at rho, both signs of a at J and the three cuts c above (including the negative middle cut for either q). Gaps are zero and both signs of each listed magnitude. Unit of counting is a generated input, not a unique stamp vector. Report separately by grid, clock arm, q and pick condition.

A competing history must reproduce all four integers and v exactly with the opposite gap sign, both gaps strictly outside ±e. Target rules know f, geometry of the line, R ≥ 1000 m, the arm's bounds and at most one bad pick. They do not know which pick, the phase, gap, direction, range, drift signs, size or position of the possible single step. These facts can differ between histories. Test two promises separately. A permits one arbitrary mark. L permits one extra propagation delay from zero through four samples on any one channel, with the same clock evaluated at the delayed time. Originals meet both. Protected originals |d| ≤ e always require refusal and are counted separately.

For a reproducible **subset** of alternative histories use zero drift on all clocks, s′ = j/32 for integer j from −256 to 256 on the original time scale, a′ in {0,−J,+J} (zero only in sync), c′ in ±{1/512,64,260,460}. Use either open q′ band (3/4,17/20) or (−17/20,−3/4) and 0 < w = 1/R′ < 1/1000. Require e < |d′| < 16. Solve d′ from v using each step side and check its side. A bad reference need not restrict s′ to its bin in A. In L the delayed reference must match its mark. For each band all nonzero direct arrivals, even with four samples added, stay on the same side of each listed cut as sign(q′) times 130, 390, 520 respectively. Check these limits by squaring at both extreme cosines and range endpoints. At x = 0 apply the step at the actual pick, including equality as after.

For each possible omitted index require the other three direct marks to fit. In L require the omitted nonzero arrival to fit after some delay in [0,4], equivalently extend its lower time limit by four. Keep half-open bins at zero. For nonzero x require strict interior in both limits to simplify the search. With clock terms removed, turn each endpoint t into a line

    Q(t,x,w) = t/(Kx) + ((t/K)² − x²) w/(2x).

Require q′ above every lower line and below every upper line, including the band limits. Intersect all lower-versus-upper inequalities in w. Take rational interior points and check against the original clock equations by squaring. A missing witness is inconclusive. The two counts each use existence, never the number of fits. Count L within A.

Report N, protected P, certified opposite inputs C for each promise and the upper bound (N−P−C)/N on coverage for uniformly safe calls in that model. One bound strictly below 10% refutes the proposed floor for that promise. Otherwise leave feasibility open. Compare synchronization to resets. Give extrema and full counts, no confidence intervals from dependent grids. One bad witness, any L outside A, disagreement with a separate count or a protected case counted twice invalidates the calculation. Check cuts on equality, exact rounding and original inputs independently. Reproduce from the root with Python 3.11+ and assertions using `python3 -I -B experiments/clock-jump-order/midpoint.py --oblique`. The original command and rows stay unchanged.

## Bounded delay follow-up · is the floor attainable?

30 December 2026 · @eugeneasib with Codex · [opposite histories](https://github.com/eugeneasib/whales2human/commit/ab6cabd2265cb7633dfff7d3d8cae47f1ad70bb7) · [credits](README.md#inputs-and-credit)

The preceding upper bounds leave L open. A local exploratory fit of the midpoint intervals below by a continuous geometric projection made 14371 calls in 88000 cases on E–H, with zero wrong and a minimum 226/2112. A hidden early pick caused 6036 errors in 16785 calls on G/H. Those results are known. Check the same question with a self-contained integer enclosure. **Only I and J are new.** We expect at least 10% coverage in every direct or single-delay stratum without a wrong or protected call. The rival is that geometric or clock uncertainty still requires too many refusals. Synthetic timing only, no recordings, independent encounters, biological claim, listener assignment or test of absence.

Use the oblique generator above with both signs of q, the same coordinate line, 8 phases, 11 gaps, synchronization and 24 reset schedules. E and F as above. Other rows use phase (16i+off)/128 for i = −4,…,3. Units as above. The near cuts are plus and minus the second positive gap, the other cut stays −9766/30.

| Grid | R | abs(q) | off | H | 1/rho | J | delay | Positive gaps in 1/256 sample |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| G | 1950 | 3/5 | 7 | 24 | 1024 | 3/2 | 5/4 | 1,7,88,320,960 |
| H | 2375 | 7/10 | 9 | 40 | 2048 | 5/4 | 4 | 1,10,112,352,1024 |
| I | 1775 | 13/20 | 1 | 32 | 1024 | 3/2 | 1 | 1,6,96,312,992 |
| J | 2650 | 9/10 | 13 | 36 | 2048 | 5/4 | 4 | 1,11,120,344,960 |

As above count all direct and single-delay settings. Separately on G–J replace the selected pick with one **four samples early**, hiding the violation. Treat a declared violation, missing channel, absent movement reading or untrusted bounds as a mandatory refusal. Compare only after all readings are present. No segment hints, supplied direction, path index or simulated truth in the decision. Assume at most one delay of 0 to 4 samples, the stated drift and step bounds (both zero for sync), 9766 samples/s, R ≥ 1000 m and any cosine. Preserve the earlier conservative rounding allowances.

For each possible delayed index start with the midpoint windows above. In ticks of 1/960 sample the half-width at x is

    480 + 480 J + ceil(960 × 0.375 x / 1500) + ceil(960 rho (H+x/1500)).

Omit the last term at zero. At the selected index subtract 1920 ticks from the center and add 1920 ticks to the half-width. On a nonzero selected channel also add ceil(960 × 4 rho / 9765.625) ticks for drift during the delay. The step at the actual pick is already covered by J/2. Keep the movement margin e + rho (H+e/9765.625) + J/2, in samples.

Cover the unknown midpoint p by even integer ticks k. Test whether some q in (−1,1) and 0 < w < 1/1000 put k/960 plus each direct offset strictly inside the four windows **expanded by two ticks on both sides**. Use Q and the pair inequalities above. At x = 0 test k itself. Each successful test contributes [(k−1)/960,(k+1)/960]. Require at least one successful fit with no expansion as a witness of a nonempty window model. Keep every expanded piece for the order vote, across all four indices. The nearest even k differs by at most one tick. Expansion by two makes all inequalities strict, so a feasible boundary direction or range can move into the open domain by continuity. Withhold on contact. Compare v against the extreme retained limits with the movement margin. Also score the same reference window alone as a control, assuming zero may be delayed, without using the other marks to narrow it. Apply the same nonempty witness requirement.

For each grid, sign, clock arm and pick condition report N, calls, refusals, errors (including ties), protected calls and loss of the true midpoint in the union, with errors per decision undefined at zero calls. A single wrong or protected answer, a missing true midpoint or coverage below 10% in any in-scope group fails that use. Score the seen and fresh groups separately. Check that the E/F rule never calls on a certified L collision and that two calculations agree. Keep the old examples and counts. Use worst strata and ranges across these dependent inputs. A failure under the hidden early pick rules out treating the delay assurance as optional. No fitting. Replay with `python3 -I -B experiments/clock-jump-order/midpoint.py --late` from the root with assertions.

## Independent review of the order calls

30 December 2026 · @eugeneasib with Codex · [frozen L and reference control](https://github.com/eugeneasib/whales2human/commit/09f190bbc276e227a55b7e642543726d87e2de22) · [input credits](README.md#inputs-and-credit)

The bounded-delay replay gave 7689 versus 5334 calls in 44000 settings on I/J. Those synthetic results and the early-pick failures are known. Can a reviewer check what risk the extra decisions carry when some reference answers are unavailable? We expect separate worst-case rates to admit comparisons that a shared reference rules out. The rival is that the two rates alone are sufficient. This is a finite arithmetic check for a possible future independent timing audit, using no recordings, individual observations, hearing claims or new biological results.

Freeze the cohort, clocks, timing rule, conditions and independent reference protocol before scoring. Use one preselected opportunity per independent group, keeping all linked apparatus, sources, processing and repeats together before exclusions. Keep a separate summary for each fixed stratum and split. Never pool development, calibration and independent evaluation. Compare physical movement time to the direct arrival at zero with the guard ±1/256 sample. Apply the same four-channel eligibility, bounds, delay assurance and witness checks as in the preceding plan to both rules. Count unavailable inputs and abstentions in N. Never use reference outcomes in deciding. Withhold on absent assurances. Record assembly failures and missing or disputed references separately.

The control compares against the entire possible reference window. All full-fit intervals are inside that window. Both require the same witness. A control call must therefore also be a full call of the same sign. One violation invalidates this summary. Partition the N opportunities into C common calls, A additional full calls and R both withheld. For each of C and A count good, bad and unresolved calls. Bad means wrong sign or inside the guard, counted once. Good requires independently established correct sign outside the guard. If the reference permits both a good and a bad outcome, or is absent, mark unresolved. Keep the same outcome for each common call across both rules.

For a fixed table, complete the unknown common and extra outcomes in every possible way. Measure bad calls per decision for each rule and the full rate minus the control rate. Zero denominator is undefined. Compare the tight range of the difference to subtracting separate rate intervals. Require exact agreement with a separate enumeration and containment in the separate range. One missed endpoint, malformed partition accepted, defined rate at zero calls or nesting violation invalidates the procedure.

Enumerate N from 1 to 12, all nonnegative C,A,R summing to N, and every split of C and A among the three reference outcomes. Give each count table one vote. No simulation probabilities. Report total tables, tables with both rates defined, strictly narrower ranges, and cases where separately bounded rates allow a positive difference but no shared completion does. If there are no narrower ranges, the proposed advantage fails. Also count examples in which the full rule meets 10% coverage, has at least one resolved call and zero observed failures but an unresolved call can hide a failure. Compare to a fixed illustration with N=4000, C=300, A=100, no observed failures and one unresolved call, placing it first in C and then in A. This is a comparison of possible errors in a fixed cohort, without sampling guarantees. Count ranges do not verify independence or a delay bound.

Reproduce with Python 3.11+ and assertions from the root, `python3 -I -B experiments/clock-jump-order/midpoint.py --audit`. Check the nesting rule separately on every previously defined E–J input, including early picks. Retain the earlier 184 rows. Use only author-approved aggregate summaries for any external comparison. A passing arithmetic audit cannot clear the method for field use.
