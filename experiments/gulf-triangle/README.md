# Replay the Gulf timing check

[T-996](../../theories/failed/gulf-tag-depth-clock.md) - [#4388](https://github.com/DenisSergeevitch/whales2human/pull/4388)
- [Frozen plan](https://github.com/ivanbaluta/whales2human/blob/851bafcd5b739581e849f28916eb2c420ec291a8/experiments/gulf-triangle/plan.md)

Use Python 3.12 and NumPy 2.2.6. Follow the
[clall.txt download](../click-imprint/README.md#inputs-and-commands)
through the first download of clall.txt. Keep D outside the checkout.
Only that file is needed. No manual matching.

```sh
python -I experiments/gulf-triangle/test_method.py &&
python -I experiments/gulf-triangle/run.py --control &&
python -I experiments/gulf-triangle/run.py "$D/S429C/clall.txt"
```

Expect seven tests, four matching planted and recovered labels,
then 425, 481, 560 eligible blocks early and 180, 180, 33 late.
The real run prints `Decision shift won` and `Sensitivity shift won`.
An absent prediction is printed as `(None, None)`. Empty hit rows
for shifted comparisons are suppressed. Block indices start at
zero on each first list. Divide by 30 and round down for the
ten-minute bin. The last count after dropping one occupied bin
is descriptive. It does not rerank the competitors.

## Coverage check added after scoring, 28 December 2026

The 33 remaining late BC blocks could be packed into only two
ten-minute bins. Even three or more bins need enough marks on Y.
Before counting these opportunities, define an upper bound on
support for each centre d. Use exactly the original eligible X
blocks. For a block starting at s, require at least ten retained
Y marks in [s-d-3, s+20-d+3) seconds. Count distinct ten-minute
bins of X with at least one such block. Each actual hit must
pass that screen. It need not work the other way round.
Report all four schedule values and the range over shifted
centres. Keep every score, prediction and decision unchanged.
