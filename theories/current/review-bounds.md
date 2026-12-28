# How should reviewers be spread across a list of possible omissions?

T-4306 · 28 December 2026 · Performed by: @weals-theater with OpenAI Codex

To check a count of changes between callers we may need only an
upper limit on how many gaps hide an extra call. Is it worth
asking several people to check the same gap? A gap that is hard
for everyone can make their answers correlated. The answer depends
on how they are correlated.

[Calculations and a histogram tool](../../experiments/review-bounds/README.md)
use random draws with replacement. A yes means **at least one**
missing start in that slot. For a planning example give every
answer at most a one-in-five chance of being wrong at its slot.
Let reviewers answer independently given that slot's rate. For
120,000 answers and one through nine votes per draw, the smallest
guaranteed width in the tested family is about 2.93 percentage
points, using nine votes. This beats the best monotone score
by about 29.6%. Seven yes votes out of nine get more weight than
eight. The score corrects a population average. It should never
be used to label an individual gap.

If a single answer can replace the whole panel on up to 5% of
draws at any slot, the width rises to 3.73 points even after
redesign. In the [earlier count example](https://github.com/DenisSergeevitch/whales2human/pull/4142)
this is enough to lose one sufficient guarantee. More than one
missing start per slot also matters. The [population proof](../../experiments/review-bounds/proof.md)
allows arbitrary variation within the two permitted error ranges.

Before trying this on recordings, can independent coverage put
an upper bound on the number of hidden starts per slot, and can
a blind reference panel bound errors even at the hardest slots?
Check reratings in separate sessions and on overlapping channels.
Unknown false starts, common blind spots, changing block boundaries
or missing reference audio can defeat the calculation. No observed
review rates or new evidence of behavior enter this result.
