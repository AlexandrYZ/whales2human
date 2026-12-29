# Could we miss a half-metre response?

**Yes, in constructed cases.** We added the very signal the rule looks for to the scored outcomes. In five of 16 scenarios the half-metre forecast passed the primary tests. All five failed at least one of the two clock checks when the addition was tied to the original blocks. The [empirical result](../../theories/failed/gap-order-depth.md) retires a forecast. It cannot rule out a response of that size.

29 December 2026 · @H1D with OpenAI Codex · [T-4599](https://github.com/DenisSergeevitch/whales2human/pull/4599) · [Plan before running](https://github.com/H1D/whales2human/blob/a4c059c24b681a4806bc87c2f2e7e63b505c40cb/experiments/gap-order-depth/sensitivity-plan.md) · [Reproduce](README.md#conditional-sensitivity)

## What can hide the signal?

* **History absorbs a little.** Add a metre times the observed sign to every outcome, without capping for this algebra check. Refit the regression on the other groups. The signed mean remaining in its errors is 94.37% of the addition on the original grid, 93.04% and 94.98% at the two clock shifts and 91.99% with the stricter copy screen. The calculation uses linearity in the training targets and agrees with direct refits. It says nothing about movement already absorbed in the ten seconds **before** the forecast.
* **A shifted window can read a different sign.** At −2 s, 539 of 705 rows agree with the original block, 113 reverse and 53 lack a scored original. At +2 s the counts are 560, 104 and 48 of 712. All 602 stricter rows agree. The two shifted comparisons here each use their own eligible rows. The [612-row comparison](clock.md) required eligibility under both shifts together.
* **A win is required in every group.** If the largest group carries no addition, even one metre in the others fails in all scenarios below. This tests a rule meant to work across encounters.

## Sixteen scenarios

Hold eligible histories fixed. For each of the four groups either keep the error relative to its original out-of-group forecast or change the sign of **every** such error together. Apply the same four choices across the four versions of the test. This gives 16 configurations including the observed one. Add or subtract the chosen amount for shortening or widening. Limit approach to the distance remaining. Refit each version from scratch on the synthetic targets, with the original groups and scoring weights. In every case the proposed forecast itself still uses half a metre.

| How we add the signal | 0 m | 0.25 m | 0.50 m | 1 m |
| --- | ---: | ---: | ---: | ---: |
| Give each clock version the sign it reads | 0 | 0 | 5 | 12 |
| Use the original block's sign across clocks, zero if absent | 0 | 0 | 0 | 11 |
| Same, also zero throughout 31 March–1 April | 0 | 0 | 0 | 0 |

Counts passing all tests out of 16. No unsupported configurations or numerical failures. At 0.50 m in the middle row, nine passed both 1% requirements and both controls. Requiring improvement in all four groups left five. The −2 s and +2 s tests each failed in nine of 16 configurations, together eliminating all five survivors. The stricter screen alone failed once. The geometric cap applied to 48 of 11,424 primary row evaluations at this setting. Two ways of fitting ridge and computing weighted errors agreed on all decisions.

**Why these counts are not probabilities for real whales.** The sign reflections preserve within-group structure but impose symmetry before capping. The centres are estimates based on the observed data. Crediting a different signal to each clock is deliberately generous. Keeping the original sign can lose an addition when the original block is missing, so that comparison mixes coverage with sign changes. The histories never move, even when the changed endpoint would enter a later window. These are perturbations to a scoring table, not physically consistent dives. Neither the 16 scenarios nor overlapping windows supply more independent encounters. Zero passes with no addition does not estimate a field false-positive rate.
