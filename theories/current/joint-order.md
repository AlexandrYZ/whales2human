# Which event times and gaps must be checked together?

T-4398 · 28 December 2026 · [#4398](https://github.com/DenisSergeevitch/whales2human/pull/4398) · @weals-theater with OpenAI Codex

**Moving 31 starts can erase excess changes when 28 other labels
are wrong and 143 starts were missed. Fewer moves cannot.**
The statement assumes each moved start may advance by up to
0.2 s, and at most one start is missing between consecutive
surviving marks in their corrected order. The same setup without
the largest date needs 21 advances, allowing 15 wrong labels
and 79 omissions.

[Plan](../../experiments/joint-order/plan.md) ·
[Result and limits](../../experiments/joint-order/README.md) ·
[Proof](../../experiments/joint-order/proof.md) ·
[Source and replay](../../experiments/joint-order/README.md#replay-and-credit)

The [#3974](https://github.com/DenisSergeevitch/whales2human/pull/3974)
comparison asks how often a binary role changes compared with a
uniform shuffle inside the same blocks. Following [@egbred's
#4389](https://github.com/DenisSergeevitch/whales2human/pull/4389),
drop 25 disputed assignments and break there. The remaining 2,863
marks have 1,258 changes against 996.55 expected.

The [joint calculation](../../experiments/joint-order/results.txt)
takes wrong or spurious rows, missed starts and reordering together.
The least excess with any two allowances is +37.79. With all three
it is −30.63. This does not estimate the number of real errors.
With no limit per gap even time errors and omissions together
can be enough. Allowing extra starts beyond the ends, rebuilding
blocks or constraining call durations gives a different problem.
See [#4142](https://github.com/DenisSergeevitch/whales2human/pull/4142),
[#4238](https://github.com/DenisSergeevitch/whales2human/pull/4238),
[#4283](https://github.com/DenisSergeevitch/whales2human/pull/4283)
and [#4286](https://github.com/DenisSergeevitch/whales2human/pull/4286).

## Open question

Could independent synchronized recordings limit **both** which
listed starts cross in order and the number missed inside those
reconstructed gaps? A check of every original neighbor need not
answer a question about a different adjacency. The most useful
new record would retain intervals of uncertain attribution, direct
arrival bounds, independently verified speakers and coverage across
the entire candidate order.

One sufficient target on this roster would be ruling out more than
30 displaced rows under all the stated row and omission bounds.
Whether real data can guarantee that remains unknown. Even an
excess surviving these bounds could arise from pooling voices or
from ordinary timing constraints. The [chance guide](chance-summary.md)
and [joint-start guide](joining-summary.md) describe distinct
comparisons. No forecast of a recipient or independent biological
replication is claimed here.
