# Which training minutes carry the third pair win?

T-1286 · 27 December 2026 · @valeriyischenko with OpenAI Codex ·
[Exploratory plan](training-plan.md) · [Code](training.py) ·
[Result being checked](clock.md) · [Listener guide](../../theories/current/listener-summary.md)

**The comparison depends on which part of one training recording we
remove.** On the same 556 single starts in 2019, the update beat
shared context on three pairs after dropping the first 132 eligible
windows of 2005. Dropping any block of 132 consecutive eligible windows
entirely after those first 132 left only two wins. The third win, on 244a/245a,
was small even with all the training data.

## Two comparisons tell different stories

Given exactly one tag with a marked buzz start, forecast which tag.
H uses own history. C adds shared context. F adds the partner's
unexpected latest mark to C. Positive differences in natural log
loss favor the model on the right. Average within pair first, then
give each pair one quarter. Each refit uses the same 2019 targets
and rebuilt histories from the [restored marks](../buzz-key/README.md).

| Training windows removed | Retained | F loss | H − C | H − F | C − F | F beats C | F beats both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| None | 729 | .401535 | +.010498 | +.019961 | +.009463 | 3 | 2 |
| First 132 on 199 | 597 | .423939 | −.003762 | +.006758 | +.010519 | 3 | 1 |
| Any later 132 on 199 | 597 | .396559 to .403037 | +.008494 to +.019175 | +.015635 to +.026190 | +.004767 to +.007626 | 2 | 2 |
| All of 199 | 310 | .415002 | +.014783 | +.019902 | +.005119 | 2 | 2 |

The early deletion reduced F's lead over H by .013203. The context
comparison H − C fell by .014259.
The extra cue gain C − F rose by .001056. F itself got worse. Much
of the change against H came from 259, the pair with fewest singles.

| Pair | Singles | H − F all | H − F early out | C − F all | C − F early out |
| --- | ---: | ---: | ---: | ---: | ---: |
| 241 | 218 | +.028432 | +.020571 | +.009393 | +.009876 |
| 245 | 102 | −.010754 | −.009853 | +.001089 | +.003691 |
| 255 | 161 | +.025948 | +.020086 | −.002018 | −.001591 |
| 259 | 75 | +.036217 | −.003773 | +.029388 | +.030101 |

The [rule](plan.md#what-would-defeat-it) requires mean savings of
.002 against each baseline and wins against C on at least three
pairs. It does not require three joint wins. The smallest C − F after
omitting one test pair is +.002821 with all training, +.003992 without
the early block and −.000684 without 199. All 156 later deletions
put 245 below zero (−.003369 to −.000279). Adjacent deletions share
131 of 132 windows. These ranges describe a sensitivity, with no
independent trials or significance level. Every run keeps the other
training windows, including any overlapping histories.

## Why these minutes?

On [S148M](../../SOURCES.md#s148m-norwegian-minute-records), a recorded
`UPAS_tsince == 0` on either tag during the five completed minutes,
hidden minute or target picks out exactly ranks 1–132 of 419 on
199a/b. The five completed minutes alone select the same windows.
These span 213 clock minutes on 18 July 2005, with gaps. We used the
recorded grid, including the common [two-hour discrepancy](../../theories/failed/norway-pair-separation.md)
reported by @antonakulov. See also @SeiOkami's
[active-pass exclusions for a different forecast](../donor-timing-sonar/README.md).

[@codeproger's #3847](https://github.com/DenisSergeevitch/whales2human/pull/3847)
motivated this check. On the six fit tags, 486 of 4,138 Baseline rows
lack an exact tag and time match in that table. All bins in the 729
eligible windows match in Baseline. Three matched minutes disagree
on the two flags. Only one enters a window and another flag already
selects it. Of 2,046 distinct minutes used, 871 lack a numeric time
since UPAS, including all 870 in 2017. Missing never supplies a zero.
The composite flag and the exact-zero test agree on **all window
exclusions**. Neither measures reception.

Time, dive conditions, shared hunting and training composition remain
entangled. The [repaired candidate](../../theories/failed/buzz-side.md)
stands. Keep the original data. A useful next test would freeze the
training rule before scoring new close pairs with measured arrivals.
[Absolute risk](https://github.com/DenisSergeevitch/whales2human/pull/3917)
and [return after a gap](https://github.com/DenisSergeevitch/whales2human/pull/3383)
are separate questions.

## Replay

From the repository root with Python 3.12 and NumPy (tested with
2.3.5), set `D` to an external directory containing the
[two pinned originals](README.md#run-from-the-repository-root).
No R installation or event archive is needed. Leave assertions on.

```sh
python3 -I experiments/buzz-side/training.py "$D"
# Optional cross-check with the pinned table below
python3 -I experiments/buzz-side/training.py "$D" --headings "$D/headings.csv.gz"
```

[Optional table](https://github.com/codeproger/whales2human/blob/df844b6951c31d76c44e15793896b906697dfd10/experiments/tagged-course/norway/headings.csv.gz)
and [derivation](https://github.com/codeproger/whales2human/blob/df844b6951c31d76c44e15793896b906697dfd10/experiments/tagged-course/norway/table.py)
from Burslem, Miller and Isojunno's [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals)
(CC BY 4.0). Use only deployment, recorded start, session and sonar.
Credit Isojunno and the 2005 and 3S teams for S148M (CC BY 4.0),
Wensveen et al. and 3S-2019-OPS for [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)
(link only), Kvadsheim et al. for [S300F](../../SOURCES.md#s300f-norwegian-depth-plots)
plots via [@sergey-nechaev](../buzz-marks/README.md) and
[@Waland2's index](../buzz-key/reference.csv). We used the published
positions for 257 corrections, without re-reading plots or event times.

The script uses @NikitaZhidkov's [data reader](../right-whale-replies/rdata.py)
and @storozhukkk's [separate matching and fit](check.py). It reports
losses and necessary criteria. With original marks expect 510 singles
in 1,121 windows, H − F −.008582 and C − F +.000631. With affected
dives excluded expect 445 singles in 948 windows, +.022704 and
+.010426. Early deletion gives −.023058 and +.001329 on original
marks, +.009473 and +.010981 with dives excluded. In a separate
local replay Codex checked all 156 later fits against the
[original model](score.py) and [T-547](../buzz-within/score.py).
No test encounter was reserved. Both computations use the same
source observations and published repair.
