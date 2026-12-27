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

By the ways of the ships 18 recordings on 10 of the 21 days have such stretches. Four of them are too short to hold a whole one. Both ships are heard in 8 of 36 stretches and in **4 of the 14 other recordings** ([output](results/trial.txt)). The rule asked for 27% and for five recordings. The share, 29%, is just above, the number is below. So there is no plan and no test, and no sound of the other 124 days was opened.

Two things stay, both from tables that are already published:

- **How small must a turn be to be out at this recorder?** 0.30 to 0.40 degrees a minute. In made-up seasons whales share nothing but a turn. With turns of that size they reach the score of the 65 pairs of `HAT2018-381`, +0.57, in 5% ([output](results/need.txt)). It hangs on how the whales' own drift is taken, so it is a range. In these seasons both whales of a pair are strangers. With one real whale kept in each pair, as T-3294 does, 5% come at about 0.45.
- **What the known ships leave over there, 0.36, is not an error of hearing.** Every second direction alone gives nearly the same, 0.31 and 0.39 ([output](results/halves.txt)). So it is a wrong way of the ship or a turn, and one ship cannot tell which.

```sh
python3 experiments/hatteras-ships/bar.py need 20000
python3 experiments/hatteras-ships/bar.py halves
```
