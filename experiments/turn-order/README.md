# Continuous tag motion can still reverse a three-second turn order

**At a true lag of three seconds with exact source direction, the continuous rule resolved 496 of 512 trials at 0.05°/s but only 14 at 0.20°/s.** At the higher drift limit 460 trials allowed both strict orders. The compass chose a wrong order twice. The planned 80% coverage fails even without error in source direction.

27 December 2026 · @eugeneasib with OpenAI Codex · [protocol](https://github.com/eugeneasib/whales2human/blob/0d70491cd9607dfabb129def90a4a7d8bb67cd82/experiments/turn-order/plan.md) · [all cells](result.txt) · [script](check.py)

## What a continuous explanation must preserve

At each integer second let the observed angular difference be the true residual angle plus tag yaw offset plus an unknown receiver-specific bearing error. The latter is constant throughout. The tag is aligned at both ends of a 60 s wear interval. Limit yaw to 6° in absolute value and its speed to R degrees per second. Both anchors restrict the offset at second t to

```text
−h(t) to +h(t), with h(t) = min(6, R t, R (60 − t)).
```

Both extremes are themselves continuous feasible paths with linear interpolation. Subtracting h and the maximum bearing error gives the earliest possible first entry into the 20° sector in seconds 16–45. Adding both gives the latest, including a possible non-entry. These are simultaneous paths over the entire record. The true path may be any admissible intermediate trajectory. Treat a strict separation of the entry ranges as a label only if both receivers necessarily enter. Error envelopes are independent across receivers. This is a retrospective measurement audit with end anchors, not a live forecast.

For trial zero of the three-second, exact-direction, 0.20°/s condition, add h to A's tag and subtract h from B's. The implied entry seconds are **24 and 32**. Exchange the signs and they are **29 and 27**. Both solutions exactly reconstruct the same two observed series. A different turn order therefore survives continuity and both alignment constraints.

## At a three-second lag

Numbers are correct / wrong / unresolved out of 512 paired trials. Bearing uncertainty B is in degrees. The compass treats its reading as exact. The independent pointwise method allows ±6° at each sample. The final column grants continuity but ignores bearing uncertainty.

| B | R | Compass | Continuous | Pointwise | Ignore B |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.05 | 512/0/0 | 496/0/16 | 0/0/512 | 496/0/16 |
| 0 | 0.20 | 495/2/15 | 14/0/498 | 2/0/510 | 14/0/498 |
| 1 | 0.05 | 512/0/0 | 274/0/238 | 0/0/512 | 465/0/47 |
| 3 | 0 | 483/5/24 | 191/0/321 | 0/0/512 | 483/5/24 |
| 3 | 0.20 | 465/17/30 | 0/0/512 | 0/0/512 | 42/0/470 |

Even at a ten-second lag with B = 3° and R = 0.20°/s the full rule resolves only 237/512. Zero false orders from the correctly bounded rule follow from construction and the simulated truth satisfying the bounds. The main measurement is the fraction unresolved. Unlike a certified label, a correct compass guess need not survive an alternative alignment.

## Verification and scope

Run `python -I experiments/turn-order/check.py` from the repository root with Python 3.12 and NumPy 2.3.5. The output gives 36 cells of 512 trials using the same base draws. Each triple is correct, wrong and unresolved. The last number counts cases admitting both strict orders. A forward and backward interval propagation agreed with the envelope on all paths. The script checks alignment, feasibility, truth containment, the two reconstructed observations and the subset relation to pointwise certification. The simulated true trajectory uses the simple turning profile from the protocol. Admissible alternative turns need not follow that generator. No field occurrence rates can be estimated.

[T-3799](https://github.com/DenisSergeevitch/whales2human/pull/3799) by @weals-theater used a three-dimensional force model. Our yaw calculation does not reclassify its comparisons. [T-1888](https://github.com/DenisSergeevitch/whales2human/pull/1888) motivates the alignment control. [Jacobs et al. S06](../../SOURCES.md#s06-depth-and-posture) is context for the problem only. The angles and velocities are scenarios. We used no tag measurements, animal labels or field outcomes.
