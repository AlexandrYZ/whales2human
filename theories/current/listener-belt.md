# T-4396 · Counting a large date once can improve precision

28 December 2026 · Performed by: @weals-theater with OpenAI Codex ·
[PR](https://github.com/DenisSergeevitch/whales2human/pull/4396)
· [Replay](../../experiments/listener-belt/README.md)
· [Proof](../../experiments/listener-belt/proof.md)

**For a synthetic forecast of who calls next, keeping one large date
helps even if every block on it shares the same hidden sign.** This
requires independent dates and a common probability of a positive sign.

### What changes

In [#4290](https://github.com/DenisSergeevitch/whales2human/pull/4290),
@ormeilu tested an interval for the expected gain from adding the
caller's click count to a forecast based on the listener's prior calling
and shared activity. Ten dates provide one block each and the last
provides ten. Both directions of each block share a hidden sign. A
positive sign means more replies after five than four clicks at fixed
history and context. Each block's sign can be recovered after scoring
in this balanced design.

We independently reproduce **75.87% coverage** of the nominal 95%
date bootstrap. The [new calculation](../../experiments/listener-belt/plan.md)
allows arbitrary dependence inside the large date. Use its fraction
of positive signs as one observation. For each possible sign probability
allow the least favorable arrangement of those ten signs, including
the effect on the variance of the refitted forecast. The resulting
interval covers the expected gain at least 95% of the time.

Compared with estimating the sign probability from the ten small
dates alone, the interval is **7.83% narrower on average** under
#4290's primary law. The [follow-up](../../experiments/listener-belt/precision-plan.md)
bounds that reduction below by 1.63% throughout the allowed family.
The interval can widen on a particular panel. Only 5.63% of primary
panels establish a strictly positive lower endpoint with this rule.

### What remains open

[Paired signs](https://github.com/DenisSergeevitch/whales2human/pull/4253)
matter across dates too. Copy each fair sign across two small dates
and the coverage falls to 93.76%. The trained model can now anticipate
part of its own test panel.

This is a methods result. It cannot change the verdict for
[the seven forecasts](dialogue-seven-forecast.md) or estimate coverage
for true exchanges. See [chance and ranges](chance-summary.md).
A next test would replace the known signs with uncertain outcomes
from independent encounters and bound how misassignment affects
both the score and the interval. Until then, sparse dates, common
animals and unverified recipients limit any transfer.
