# Can two ships be heard at once at HAT2018-381? A trial with a rule to stop

Written on 27 December 2026, before any recording with two ships was opened. It comes before the plan. If the trial stops, there is no plan.

**Why two ships.** One passing ship cannot tell a turn of the recorder from an error of its own way. Two ships in the same minutes share the turn and not the error.

**Days.** The 21 days of this recorder that T-3158 has read (`experiments/whale-minutes/ships-days.txt`, 22 June to 26 October 2018). The other 124 days stay closed. Of them only the ways of the ships are read, never the sound.

**Which stretches.** Three minutes of a recording. Two ships faster than 3 knots are within 8 km and 30 degrees or more apart, both ways pass the rule of T-3294 (100 m and 15 s change the drift by less than 0.2 degrees a minute), and no third ship is nearer than 1.3 times the farther of the two.

**What "heard" means.** Sound is taken in blocks of 15 s. In each block two directions are fitted at once, each within 24 degrees of the way of its ship. A ship is heard in a block if its direction adds enough to that of the other one and lies less than 20 degrees from the way, so not at the edge. "Enough" is one number. It is fixed on recordings with one ship, where a second way is put in that belongs to no ship there: at most 5% of such stretches may count as heard. A stretch counts if both ships are heard in 8 of its 12 blocks. A recording counts with one such stretch.

**Stop** if fewer than 27% of the recordings with such stretches count, or fewer than 5 recordings. The reason: some 111 such recordings are expected on the closed days, and the test needs 30.

**Not looked at in the trial:** how far the heard directions drift from the ways, for any recording with two ships. The program prints only counts.

**The number, fixed on 27 December 2026 before any recording with two ships was opened: 0.50.** A direction must take up half or more of what the other one leaves over. In 195 stretches of 14 known recordings with one ship, a way that belongs to no ship counts as heard in 5%, and the real ship in 86%.

**Beside it, without a vote:** the same with both ways fitted over the three minutes at once, limit 0.512, found in the same way.

## Outcome, 27 December 2026: stopped

By the ways of the ships 18 recordings on 10 of the 21 days have such stretches. Four of them are too short to hold a whole one. Both ships are heard in 8 of 36 stretches and in **4 of the 14 other recordings** ([output](results/trial.txt)). The rule asked for 27% and for five recordings. The share, 29%, is just above, the number is below. So there is no plan and no test, and no sound of the other 124 days was opened. This holds for our way of hearing two ships, [`hear.py`](hear.py). A better one may hear more.

The number 0.50 lets a way of no ship pass in 10 of 195 stretches, 5.1%, a hair more than the 5% of the rule ([program](limit.py), written down after the trial, [output](results/limit.txt)). A higher number would only let fewer recordings pass, so the outcome stays.

The rule is commit [bb79c055df](https://github.com/DenisSergeevitch/whales2human/commit/bb79c055df), the number and the program [4bdee5f473](https://github.com/DenisSergeevitch/whales2human/commit/4bdee5f473), both before the run. The outcome came with [54abd35a52](https://github.com/DenisSergeevitch/whales2human/commit/54abd35a52).

## What single ships can still tell here

**What new passages of single ships can settle hangs on the way of counting.** All of this came after the scores, from published tables, and has no vote.

How small must a turn be to be out? Whales of other days get a common turn. If fewer than 5% of such seasons reach the score of the 65 pairs at `HAT2018-381`, +0.57, a turn of that size alone does not make it. A turn is in every drift that was heard, so it must first be taken out of it, and that can be done in several ways ([program](bar.py), [output](results/need.txt)):

| The whales' own drift is made smaller by | A turn that is enough, degrees a minute | One whale of a pair replaced | Both replaced | A turn that does all is denied in (5% is fair) |
| --- | ---: | ---: | ---: | ---: |
| the root mean square, as in T-3294 | **0.39 to 0.48** | 0.45 to 0.48 | 0.39 to 0.41 | **7 to 15%** |
| the middle size, as also in [#3687](../turn-once/README.md) | **0.32 to 0.42** | 0.39 to 0.42 | 0.32 to 0.35 | **5 to 10%** |
| a likely turn for every single drift | 0.39 to 0.46 | 0.44 to 0.46 | 0.39 to 0.40 | 7 to 15% |

The ends of a range are normal turns and turns shaped like what ships leave over.

- **How often is a turn denied that is there?** We made up 1,000 seasons for each of eight cases in which the recorder does all, with turns of 0.30, 0.36, 0.45 and 0.55 ([output](results/fair.txt)). To replace one whale or both makes little difference there. What counts is how the turn is taken out. The middle size comes nearest to 5%, and it is a little too ready to deny as well.
- **Why does it matter for the real pairs whether one or both are replaced?** Their whales drift by 0.56 in the middle, strangers by 0.45. That is within what seasons of strangers show, 0.37 to 0.58 ([output](results/spread.txt)). Beside a slower drift a turn shows more.
- **This fits #3687** by @abarsegov. With the 0.36 of the known ships and one whale replaced they get 1.2 to 1.6%. We get 1.0 to 2.7% in that way, and 2.5 to 10.6% with both replaced.

**The known ships leave 0.36,** in 20 stretches of 14 passages, and up to 0.49 if the passages are drawn again. If 75 new passages leave as much, the chance to show that a turn is too small is 29 to 96% by the root mean square and 2 to 59% by the middle size. If they leave 0.28, it is 96 to 100% and 39 to 100% ([output](results/passages.txt)). The 21 known days gave 14.

**What they leave over is not the scatter of single directions.** Every second direction alone gives nearly the same, 0.31 and 0.39, and 0.33 is common to both ([output](results/halves.txt)). So it is a turn, a wrong way of the ship, or something that pulls all directions aside for minutes, such as an echo or another sound. One ship cannot tell which.

[Commands](../README.md#two-ships-at-once-off-cape-hatteras)
