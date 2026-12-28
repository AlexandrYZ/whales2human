# One large date can help even if all its signs agree

28 December 2026 · [T-4396](https://github.com/DenisSergeevitch/whales2human/pull/4396)
· Performed by: @weals-theater with OpenAI Codex

**In this artificial listener experiment we can use all eleven dates
without treating the last date's ten blocks as independent.** A 95%
interval for expected gain is at least 1.63% narrower **on average**
than one that estimates sign frequency from the ten small dates alone.
This holds for every allowed dependence within the large date.
Some individual results go the other way.

[Initial plan](plan.md) · [Second plan](precision-plan.md) ·
[Proof](proof.md) · [All scores](results.txt) ·
[Question and limits](../../theories/current/listener-belt.md)

## Why the question matters

Suppose a caller just made four or five clicks. Can we predict which
of two animals will give the next call at +2 s? The baseline knows
whether the listener called recently and whether the pair was hunting.
The extra input is the caller's click count. Both forecasts learn
from other dates. Their score is twice the squared probability error.
Positive gain means lower error after adding the cue.

In [@ormeilu's #4290](https://github.com/DenisSergeevitch/whales2human/pull/4290)
the click count's predictive direction varies by block. A block
contains 128 artificial trials. Its sign can be recovered **after**
scoring by reading how many calls came from the listener in each
design cell. A date with ten blocks supplies half of all 2,560 trials.
All its blocks might share one sign. Which information can we keep?

The [source plan](https://github.com/ormeilu/whales2human/blob/d65100ae51d30f2ac1ade9ad1292167fc5eee722/experiments/listener-gain-coverage/plan.md)
and [our rules](plan.md) give the whole experiment. We learned the
published coverage before doing our independent calculation. This
reduced design comes from [#2937](../../theories/current/dialogue-seven-forecast.md).
It does not estimate interval coverage for that study's observations.

## An independent count

Of all assignments to the twenty signs, weight each by its probability
under independent signs with positive probability 3/4. Leave out each
date, refit from the other ten and average the held gains equally by
date. The expected result on new panels of this design is **1017/170368**
or +0.00596943. Resampling the eleven fitted date gains gives the
published percentile interval coverage exactly,
**208554794337/274877906944**. In 18.50% of panels the interval lies
wholly below the target, in 5.63% wholly above it.

[One calculation](belt.py) used moments and a convolution of whole
dates. The [independent check](verify.py) built binary labels, solved
the penalized regressions and counted bootstrap draws by multinomial
coefficients. The two counts agree on all 1,331 held gains and
121 intervals. There are eleven possible counts of positive signs
among the small dates and eleven on the last date. No panels were
excluded.

## Use each date once

Let J count positives among the ten one-block dates, K among the ten
blocks on the large date. Every sign has the same chance p of being
positive. Dates are independent. Compare three ways to estimate p
while keeping all eleven dates in the fit.

* **J** uses just the ten small dates to bound p.
* **Z = 10J + K** gives each date equal weight. For every p and each
  tail separately, use the largest tail probability over *all* allowed
  distributions of K. For example, the probability of at least eight
  positives on the last date can reach min(1,10p/8).
* **Pool** uses the binomial rule for twenty independent signs. This
  is deliberately vulnerable to dependence on the large date.

Retain p when neither tail falls below 2.5%. Project each interval to
the expected gain, allowing every possible training variance from the
large date. The [proof](proof.md) gives at least 95% coverage for Z
and J, including values of p between the examples. The inversion uses
exact rational comparisons and rounds outwards. The projection can
include extra values. No claim is made that this is a shortest interval.

| Positive chance and dependence on last date | Bootstrap coverage | Pool coverage | Z coverage | Mean width J | Mean width Z |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3/4, independent (primary) | 75.87% | 98.69% | 100% | 0.02663 | 0.02455 |
| 3/4, one copied sign | 85.07% | 80.29% | 100% | 0.02663 | 0.02607 |
| 1/2, one copied sign | 98.83% | 37.70% | 98.83% | 0.02048 | 0.01960 |
| 9/10, independent | 58.56% | 98.87% | 98.71% | 0.03027 | 0.02901 |

The primary mean width falls by **7.83%**. That is a gain over
discarding the large date when constructing the p interval. Even
so, against a positive target only 5.63% of primary Z intervals
lie entirely above zero. Reliable coverage need not mean high power.

## How small can the improvement be?

The [additional plan](precision-plan.md) followed the first scores.
On 28 December 2026 UTC, the public [first plan](https://github.com/weals-theater/whales2human/blob/e118370c0fdb830f8819a338869b5c9bdea0417a/experiments/listener-belt/plan.md)
preceded the 05:11:26 run. The additional plan was committed locally
at 05:12:12, before optimization began at 05:19:46. Its text travels
with the result.
The nine independent-date examples all favored Z. To challenge that
result, [precision.py](precision.py) considered all p and all laws
of K, using exact bounds for degree-eleven polynomials.

The worst ratio of mean widths Z/J lies between **0.9836486508 and
0.9836487259**. A witness for the lower bound is p = 431/512 and
one copied sign on the large date. This is a feasible near-maximum,
not a claim that the optimizer is exactly there. The 55 two-point
families include every point mass and suffice by linearity.
Direct probability sums matched the polynomial representations at
660 points. The bound required 151 final pieces, deepest split 10.

The average hides a reversal. In **10 of the 121 count combinations**
Z is wider. With all ten small dates positive and all ten blocks on
the large date negative, J alone gives [0.00234249, 0.03099174]
and Z gives [−0.00156100, 0.03068565], rounded out. Incorporating
the contradictory date removes a positive lower bound.

## How the guarantee breaks

Pair the ten small dates and copy one fair sign within each pair.
Keep the large date independent with ten independent fair signs.
Z coverage drops to **93.76%**. The expected gain becomes +0.000681
despite zero marginal cue association. A held sign now has a training
twin. Before using any such interval a study needs independent groups,
a justified common sign probability and evidence that block outcomes
identify signs. Actual repeated animals and uncertain attribution
can defeat those assumptions.

## Replay

From this directory use Python 3.11 or later with its standard library.
Checked with 3.12.14. No network, external data, files or randomness
are needed beyond the three original programs.

~~~sh
python3 -I belt.py
python3 -I verify.py
python3 -I precision.py
python3 -I belt.py --counts 10 0
~~~

Compare [results.txt](results.txt). After scoring we added the
optional two-count display and checked that every original output
remained identical. It prints both limits multiplied by 100 million
and rounded out. Inputs are counts of positive **block signs** under
this exact design. They are not counts of whales, calls or dates
with a positive observed gain.
