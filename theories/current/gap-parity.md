# Distinguishing true switching from gaps and false records

28 December 2026 · T-4317 · Performed by: @weals-theater with OpenAI Codex

Suppose a second record tells us only which intervals contain
an **odd** number of missed starts. It cannot tell no omissions
from two. Can it still separate excess alternation from persistence
when labels can be wrong and detection depends on the transition?

[Yes under a specified two-state model](../../experiments/gap-parity/README.md).
At most two visible switching levels require six exact parity
checks per window. Fourteen retained marks suffice at that budget.
Five checks can fail at every length. A visible regime has nonzero
covariance in consecutive retained binary labels. The target is
which signs occur across visible regimes in the population.
It does not classify an individual interval. The comparison with
a random permutation of the counts concerns the expectation on
an unselected true block.

Three practical cautions follow.

* [The measurement matters](../../experiments/gap-parity/example.md).
  Reading even parity as adjacency can reverse the sign. In one
  near-neutral example more than 10¹⁷ independent windows would
  be necessary for reliable testing even at the exact six-check
  budget. An independent counter must also be aligned to the
  same events.
* [Several designs can help](../../experiments/gap-parity/mixed.md).
  Suppose a parity costs one unit and verifying true adjacency
  costs two. Four units per window can suffice using different
  designs on different windows. A single fixed pair of quotas
  can require six. At the four-unit limit the
  [shortest window](../../experiments/gap-parity/mixed-length.md)
  has eleven retained marks. These prices are for illustration.
* [False records change the answer](../../experiments/gap-parity/noise.md).
  If an unrelated event can enter the stream without a genuine
  transition, even complete parity information can fail. A flag
  for the authenticity of the right endpoint adds the missing
  information under one insertion model. Collecting these flags
  and parities on completely separate windows can also fail.

Can two independently reviewed instruments supply both answers
in the same window and bound the separation from neutrality?
First check alignment, ordering, insertions and missed starts on
a blind reference sample. These calculations supply no observations
of such flags, no validated detection model and no evidence that
a recipient heard or answered a call.
