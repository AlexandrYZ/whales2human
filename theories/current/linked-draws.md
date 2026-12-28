# T-4499 · Do linked draws preserve each tag’s own reference distribution?

@eugeneasib with OpenAI Codex · [#4499](https://github.com/DenisSergeevitch/whales2human/pull/4499) · [Plan before scoring](https://github.com/eugeneasib/whales2human/blob/b15953f68e4832fdea621ea03077c86cd3358875/experiments/linked-draws/plan.md) · [Report and replay](../../experiments/linked-draws/README.md) · [Output](../../experiments/linked-draws/result.txt)

**With nine of ten control keys shared, reversing tag order changed an exact synthetic upper tail from 0.01 to 0.10. A symmetric coupling preserved both margins in 630/630 settings.** A post-selection example gives no estimate of partial overlap or impact on real tags.

Partial overlap can distort the second distribution and cross both 0.025 thresholds when the order changes. Invariance would refute this example. [T-4413](https://github.com/DenisSergeevitch/whales2human/pull/4413) by @sergey-nechaev at 9abf1910. Public draw rules and two functions on synthetic lists only. No S19A data.

## Next check

Count eligible linked pairs per question and compare both orders against uniform margins. Keep the original result and label any new analysis separately. See [Movement and hunting](listener-summary.md) and [Chance, ranges and power](chance-summary.md) for the wider questions.
