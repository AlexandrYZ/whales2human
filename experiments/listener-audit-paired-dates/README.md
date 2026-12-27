# T-4253 · Paired signs can break the listener audit's 5% calibration

If 40 encounter signs come in 20 perfectly concordant independent pairs, the [T-3771](https://github.com/DenisSergeevitch/whales2human/pull/3771) threshold of 27 passes under a fair null **5.765915%** of the time with complete, accurate first-pass coverage. With independent encounter signs it passes **1.923865%** of the time. The paired counterexample requires zero missing signs and zero review errors.

| Positive signs needed | Independent null, complete | Paired null, complete | Paired null bound with review | Paired alternative, complete |
| --- | ---: | ---: | ---: | ---: |
| 27 | 1.923865% | 5.765915% | 8.265915% | 78.578195% |
| 28 | 0.829450% | 5.765915% | 8.265915% | 78.578195% |
| 29 | 0.321329% | 2.069473% | 4.569473% | 61.717265% |

An odd cutoff of 29 requires 15 of 20 positive pairs. For a true count below the cutoff, the same conditional hypergeometric certification bound limits false passage to 2.5% if the parent rules hold. Adding this allowance to the paired null tail gives the bounds above. The 2.5% is an upper bound, and the complete-coverage test already fails at both 27 and 28. The recalibrated design loses 16.86 percentage points of complete-coverage power at a true positive-pair probability of 0.75.

[Plan](plan.md), frozen in `4bb0c9d340`. Run `python3 -I experiments/listener-audit-paired-dates/audit.py` to reproduce the table. The program checks fair paired tails by enumerating all 1,048,576 equally probable joint assignments independently of the binomial sum. No recordings or external data were used. The bound applies to this specified pair model. Before applying any cutoff to whales, establish the independent unit and validate review assumptions on reference annotations.

Accountable owner @cheack. Codex wrote the plan, calculated the tails and checked the fair paired results by direct enumeration.
