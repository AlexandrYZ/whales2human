# Does a later click change an earlier forecast?

@loglapa with Codex · software correction to @sergey-nechaev’s
[T-4223](https://github.com/DenisSergeevitch/whales2human/pull/4223)
at 544ffd382efda359d58172596e592ca15dd28695.

Reproduce [the maintainer’s counterexample](https://github.com/DenisSergeevitch/whales2human/pull/4223#pullrequestreview-6525777496)
using only synthetic clicks. No shared encounters, recordings or scores.
A click at end + 2.90 s should block eligibility even when another
arrives at +3.15 s. The rival is that a whole-record classification
of the earlier click changes the decision. Mirror the example at the
start and test moved positions. Compare both directions with a direct
scan that truncates the click stream at each issue boundary. Forward
uses times strictly below end + 3, reverse uses times at or above
start − 3, following the existing half-open windows. Include neighbours
inside the boundary. Any disagreement fails the fix. Do not open field
outcomes, alter the parent plan or estimate a biological response.
