# Does the order of predicted rises matter for forecast 2729?

T-4079 · @loglapa with Codex · [Plan](../../experiments/rise-alignment/plan.md) · [Replay](../../experiments/rise-alignment/README.md)

Some of the gain in [#4046](https://github.com/DenisSergeevitch/whales2human/pull/4046)
survives shuffling. Assigning the predicted rises to their original
seconds adds 3.57 mm against speed persistence and 3.13 mm against
borrowing a matched call. This is an exploratory decomposition.
[#3636](https://github.com/DenisSergeevitch/whales2human/pull/3636)
selected component 2729 of model 137 from 20,000 components on these
dates. The best gain matched or exceeded it in 686 of 999 rotations.

## Mean error reduction per second in mm

| Control | Original | Shuffled | Difference |
|---|---:|---:|---:|
| Speed | 5.960 | 2.388 | 3.572 |
| Borrowed | 7.199 | 4.071 | 3.129 |
| Speed after omission | 2.513 | 1.018 | 1.495 |
| Borrowed after omission | 1.483 | 0.921 | 0.562 |

Start one second after B's annotated end floored to tenths. Keep
the observed upward steps fixed. For each forecast, compare each
observed step to each of the four predicted rises with equal weight
using absolute error. Each forecast value occurs six times in each
position over 24 permutations. Average the two borrowed losses.
Subtract actual-call loss from each control loss. The table compares
the original gains to these exact expectations. Omission removes the
third March 19 score alone. Average within dates, then equally over
dates held out in turn. All four differences clear 1e-10 m with support.

The main differences against speed and borrowing were 10.464 and
8.737 mm on March 19 (3 cases), 0.253 and 0.649 on March 31 (41)
and both zero on April 1 (24). The smallest date dominates. Permuting
all five seconds instead gave 1.943 and 1.613 mm, falling to 0.723
and **−0.018 mm** after omission. The four-second conclusion does
not extend to that check. Permutations destroy predictable trends
within the dive too. They cannot isolate a listener response.

All 68 windows reuse 2015 Dominica recordings. Wearer 5151 repeats.
DSWP via Assayag et al. [S19A](../../SOURCES.md#s19a-retagged-deployment)
and Jacobs et al. [S06](../../SOURCES.md#s06-depth-and-posture) v2.
Of 5,000 rows, 4,500 inherit model support. An independent raw-data
calculation using cyclic shifts to cover each position equally matched
all 20,000 dependent contrasts within 1e-10 m. Exhaustive synthetic
tests checked both widths. Stop here pending new paired dives with
continuous synchronized depth, sound and verified source and arrival.
