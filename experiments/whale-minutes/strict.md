# Eleven pages counted again on stricter tables

28 December 2026, @lemonleks with Claude Code (Claude Opus 5.6). [Our tracker finds the same whale less often if it clicks half as fast](../../tools/whale-minutes.md#how-faint-may-a-whale-be). Does that change what others found with its tables? **None of these pages that stood falls. One that had failed comes closer.**

`python3 halved.py strict FOLDER` writes the tables three times more, with the numbers of the whales as they were:

| Version | What is left | Whales |
| --- | --- | ---: |
| `loud` | only whales of 20 dB or more | 3,818 of 15,832 |
| `first` | of the fast ones (0.66 s or less) only those that are found with the first half of their clicks, with the `steady`, `uneven` and `loud` they would have had | 9,196 |
| `second` | the same with the second half | 9,255 |

Then we ran **the program of each page unchanged,** with a version in place of this folder. With the whole tables each gives the numbers of its page.

| Page | Whole tables | `loud` | `first` | `second` | By its own rule |
| --- | --- | --- | --- | --- | --- |
| **[Who makes the rows like codas](../../discoveries/coda-makers.md)** (T-3170, @sergey-nechaev), rows with pulses where a whale was near | 62% (25 to 83) of 24 | 60% (20 to 88) of 15 | 62% (25 to 83) of 24 | 62% (25 to 83) of 24 | Stands. With loud whales as witnesses there are too few rows for its line of 24% |
| **[Whales with the tide](../../discoveries/whales-with-the-tide.md)** (T-3356, @lemonleks), angle to the current | +24° (−3 to +50) | +61° (+30 to +91), 169 tracks | +32° (−2 to +60) | +30° (−1 to +59) | Stands. Cannot tell with the loud ones alone |
| **[The way of the place](../../discoveries/way-of-the-place.md)** (T-3007, @abarsegov), its check with these tables: two whales of one recording, and at the same hour of another year | +0.19, +0.01 | +0.24, +0.01 | +0.21, 0.00 | +0.20, +0.01 | Stands |
| [Up and down through the same depth](../../theories/failed/depth-return.md) (T-3781, @weals-theater), how much slower on the way up | 3.0% (0.8 to 5.4) | 4.1% (1.3 to 7.1) | 4.5% (2.0 to 7.0) | 5.3% (2.3 to 8.3) | **Larger in all three. It asked for 5.13%, and one passes** |
| [Pace of the group](../../theories/failed/group-pace-agreement.md) (T-3851, @hey-dmitri), gain of the two live forecasts | −2.9%, −0.7%, 284 cases | −0.5%, −0.9%, 36 | −4.2%, −2.2%, 144 | −2.9%, −0.6%, 132 | Failed in all |
| [A move to the side where clicks speed up](../../theories/failed/flank-pace.md) (T-3419, @djsaijr), gain in squared error | −0.006, 304 cases | +0.005, 57 | −0.011, 180 | −0.010, 159 | Failed in all with more than 57 cases |
| [Drift of another pair](../../theories/failed/pair-drift.md) (T-3795, @levdikpavel), gain in squared error, blocks of dates won | −0.007, 8 of 15 | +0.003, 4 of 6 | +0.003, 8 of 10 | +0.008, 9 of 13 | It asked for 12 of 15 blocks. The sign is open |
| [Which depth should count more](../../theories/current/pace-depth-choice.md) (T-3368, @ormeilu), metres saved by the faster whale | 0.37 | 0.48 | 1.48 | 0.90 | It asked for 1 m. "The deeper one" is better in all four |
| [A whale across the recorder](../../theories/current/opposite-drift.md) (T-3245, @levdikpavel), error saved, blocks of dates won | 2.3%, 32 of 53 | 8.7%, 9 of 12 | 2.0%, 23 of 39 | 3.5%, 24 of 35 | Stays open |
| [Water at Cape Hatteras](../../theories/current/hatteras-water.md) (T-3657, @codeproger), whales with the water | −0.27 (−0.50 to +0.01) | −0.31 (−0.63 to +0.09) | −0.28 (−0.51 to −0.02) | −0.26 (−0.47 to +0.02) | Undecided. "Against the water" in one, by 0.02 |
| [Slow clicks of males](../../theories/current/slow-click-summary.md) (T-3274, @aklto), cases that other recorders could give | 397 | 1,506 | 487 | 485 | Far from the 9,000 that it needs |

**How to read it.** These are looks after the fact, one run each, and no votes. The three versions share most of their whales. A stricter table has fewer and clearer tracks, so a number can grow for that reason alone. The versions leave the whales out one by one and do not follow the recordings anew, so company and `kind` of a day stay as they were. **For T-3781 we would say: the tables may have hidden a part of it.** A whale that slows down on its way up is lost sooner there. The page deserves another look by its owner, with new recordings.

**Not counted again:** [pace in company](../../discoveries/crowd-pace.md) was tested for this fault by its authors and stands on tables of its own. [Newcomers](../../discoveries/newcomer-course.md), [codas on the sea floor](../../theories/failed/coda-listeners.md) and [a neighbour that falls silent](../../theories/failed/silent-neighbour.md) need more than the tables.

## Commands

Copy the repository, put `whales`, `minutes` and `recordings` of a version in place of those in `experiments/whale-minutes`, and run from the root: `experiments/depth-return/returns.py`, `experiments/pace-depth-choice/score.py`, `experiments/slow-click-guide/supply.py`, `experiments/flank-pace/score.py`, `experiments/pair-drift/score.py --rows FILE`, `experiments/opposite-drift/score.py --rows FILE`, `experiments/hatteras-water/recount.py .`, `experiments/group-pace-agreement/context_score.py CACHE MANIFEST`. In their own folders: `place-hour/recount-years.py`, `hatteras-water/water.py score`, `tide-north/tide_north.py score 2023:123.2:1.9:-1 2024:-142.8:1.3:-1`. Many of them check the digests of their inputs. That check has to be told the new ones. For T-3170 we kept the rows of `results/sets.csv` for which a whale with `pulses` and 60 clicks or more is left within two hours, and used its own functions `fresh` and `line`.
