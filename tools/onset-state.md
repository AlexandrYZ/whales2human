# T-4582 · Do the onset comparisons of hunting records hold when the caller shares a state with the listeners and nobody responds?

**The tables show no such state in the minute before a beginning, and cannot rule one out that would matter. Of the four expectations of the plan three did not come out, and the fourth missed one clause in one cell of 24.** Before the first slow click the listeners were as busy as at any second of their recording: −0.09 points (−0.94 to +0.82) on 2022 and 2024, +0.42 (−0.68 to +1.50) on 2023. With a state of that size no comparison changes. With a state at either end of the range, and no click changed, after minus before read against zero is found in 14 and 25% of studies, where it gives 8.6% with the beginnings placed evenly. Random moments and moved bouts do no better: 17 and 17%, 20 and 18%. The comparisons that kept their rate read the listener's own change a minute earlier (E), or a gate on the steps just before (D).

This is a check of methods. No published result was rescored and no finding changes. A comparison that a shared state can fool does not make a finding wrong.

@lari4 · [#4582](https://github.com/DenisSergeevitch/whales2human/pull/4582) · by Claude Code (Fable 5.2) · [plan](../experiments/onset-shared-state/plan.md), public in `149f433331` before any run, with twelve notes in `8226a93e1f` before the first run · exploratory: every recording was used before · follows [T-4217](onset-bench.md), whose first limit it takes up · [replay](../experiments/README.md#onset-bench-with-a-shared-state)

An *onset test* asks whether a hunting whale's clicks change after another whale begins to make slow clicks. T-4217 measured how often six such comparisons say "found" when the bouts of slow clicks are moved to other recordings. Moved bouts share nothing with the listeners. A real beginning shares the hour, the noise and the company, and perhaps what the whales were doing just before. Here the bouts are still moved, so that no listener heard them begin, and then made to share something.

## What the tables show of a state

On the tables as they are, each bout in its own recording. Only steps before the onset are read, where no response to it can be. The *excess* is the share of active 5-s steps of the listeners before a beginning, minus the same share at every second of the same recording.

| | 2022 and 2024, 1,047 cases in 54 weeks | 2023, 559 cases in 25 weeks |
| --- | ---: | ---: |
| Excess of the minute before | −0.09 points (−0.94 to +0.82) | +0.42 (−0.68 to +1.50) |
| Excess of the 15 s before | +0.17 (−1.53 to +1.68) | −0.06 (−1.85 to +1.08) |

Ranges from 1,000 draws of whole weeks. All four hold zero. The twelve single steps before the onset lie between −1.6 and +2.1 points ([output](../experiments/onset-shared-state/output.txt)). The second count gave each a range: one of the 24 leaves out zero, the third step before the onset on 2022 and 2024, +2.1 points (+0.1 to +4.1).

So a slow clicker does not begin after a stretch in which the hunting whales around were busier or quieter than usual, as far as a range of ±1 point can tell. What follows asks what a state inside that range, or beyond it, would do.

## A state of the minute

A bout is moved to another recording as in T-4217, and each of its beginnings then gets a new time there. The chance of a second is exp(β × *z*), where *z* is the share of active steps of the listeners in a window at that second. No click is changed. With β above zero the onset prefers a busy stretch, below zero a quiet one. Three windows:

- **`minute`**: the 12 steps before the onset step. What the listeners do from the onset on is what they would have done anyway.
- **`quarter`**: the 3 steps before. The same holds.
- **`around`**: the 12 steps before and the 12 from the onset on. The onset falls inside a stretch that is busy or quiet on both sides. In these tables that cannot be told from listeners that go on because of the onset, so this window is no world where nothing is there. It shows what a state that outlasts the onset does.

For each window the strength was fitted so that it gives the measured excess of the minute before, and the two ends of its range ([the plan](../experiments/onset-shared-state/plan.md#how-much-of-such-a-state-the-tables-show) has every rule).

### The window `minute`, 2022 and 2024

Per cent of 2,000 studies with p ≤ .05, weeks redrawn. Bold: more than three standard errors from the first column, the rule of the plan for "moved by the state".

| | Comparison | Placed evenly | As measured, β = −0.05 | Low end, β = −0.60 | High end, β = +0.51 | β = −1 | β = +1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| | *Excess of the minute before that the world has, points* | *+0.02* | *−0.07* | *−0.93* | *+0.85* | *−1.54* | *+1.66* |
| A | After minus before, range of weeks against zero | 8.6 | 8.0 | **14.1** | **24.8** | **32.3** | **57.0** |
| B | The same score, band of random moments | 5.2 | 5.6 | **17.4** | **16.6** | **39.0** | **45.9** |
| | *"A reaction" of T-2038: A and B* | 4.5 | 4.5 | **12.6** | **16.4** | **30.1** | **46.9** |
| C | Clicks after over before, against other start times | 6.8 | 6.2 | **10.4** | **10.3** | **17.9** | **19.9** |
| | *"A drop is seen" of T-3274, 2.5% meant* | 3.0 | 2.4 | **0.8** | **8.8** | **0.2** | **17.5** |
| D | Gate on the steps just before, band of random moments | 4.8 | 4.7 | 4.8 | 5.1 | 5.5 | 5.2 |
| E | Change against the same listener a minute earlier, against zero | 6.2 | 5.7 | 5.5 | 6.4 | 6.3 | 5.5 |
| E2 | The same for listeners with 30 clicks before the onset | 41.3 | 41.4 | 44.2 | 37.3 | **46.6** | **35.3** |
| F | Score of A, band of moved bouts | 6.7 | 6.5 | **19.9** | **17.9** | **41.5** | **48.4** |
| F | Score of E, band of moved bouts | 4.7 | 4.5 | 4.5 | 5.5 | 4.4 | 5.0 |
| F | Score of E2, band of moved bouts | 4.2 | 4.2 | 4.0 | 5.0 | 4.7 | 6.2 |
| G | Score of A, band of equally busy moments (new, see below) | 5.0 | 5.0 | 6.1 | 5.3 | 5.8 | 4.8 |

On 2023 the same pattern: at the measured excess (β = +0.31) nothing is moved, at the ends of its range (β = −0.51 and +1.08) A gives 12.1 and 29.2% where it gives 8.3% placed evenly, B 8.9 and 22.9%, F for the score of A 10.6 and 24.1%. D, E and F for the score of E stay between 4.2 and 9.4% at every strength, which is where they are without a state.

The mean score of A at the two ends is +0.6 and −1.0 points with nobody responding. T-2038 measured −1.0 points and asked for 4.

### The other two windows

- **`quarter`.** Fitted to the excess of the minute before, as the plan said, its ends (β = −0.68 and +0.56) give 25.6 and 22.1% for C, which reads the 20 s before, and 9.8 and 18.3% for A. That fit makes a state of the last 15 s stronger than the tables allow: the second count pointed this out. Fitted to the excess of the 15 s before, after the first run ([`extra.py quarter`](../experiments/onset-shared-state/extra.py)), the ends are β = −0.40 and +0.41, and C gives 13.1 and 15.2% where it gives 6.8% placed evenly. "A drop is seen" of T-3274 is then called in 0.4 and 13.7% of studies where it gives 3.0%, and the mean score of C at the high end is −4.4% with nobody responding. T-3274 measured −10.3%. D and E are not moved at these ends.
- **`around`.** A, B, C, F for the score of A and both rules of pages are not moved at any strength, up to β = ±2. The minute after is as busy as the minute before, so a difference stays where it was. G is found in 17% of studies at β = ±1 and in 53% at ±2.

## What it shows

1. **The tables show no state of the minute before the onset, to within about a point.** That is new and can be said without any world: it is a count of the minutes before the 449 and 210 beginnings that have a listener.
2. **A state of that size would not show in any comparison. A state at the edge of what the tables allow would.** A difference of after and before reads the ordinary course of a listener after a busy or a quiet minute as a change. A busy minute is followed by a less busy one with no bout at all, as [T-3946](../theories/current/quiet-baseline.md) measured.
3. **Neither random moments nor moved bouts protect a difference.** B and F for the score of A rise as A does. Both compare with moments that were not chosen by what the listeners had been doing. Against moved bouts, which T-4217 found fair and no less able to see a silence, the score of A is found in 18 to 20% at the ends of the range.
4. **The comparisons that held take the listener's own earlier change or state into the score.** E is not moved in `minute` and `quarter` at any strength, and in `around` only at β = −2 (8.8%). F for the score of E is moved once, in `around` at β = +2 (8.1%). D is moved only by a quiet state and only when it is strong: 7.5% in `minute` at β = −2, 7.0 and 14.1% in `quarter` at −1 and −2, 8.7% in `around` at −2. These are also the comparisons that T-4217 found least able to see a silence of one listener in ten (E 6.8% at a true 5%) or, for D, the one that saw both responses.
5. **Matching moments on the minute before (G) is a cure only for the state it is matched to.** In `minute` the placed second depends on the listeners through the very sum that G matches, so G is fair there by construction and its rate tests the program, not G. In `quarter`, a state that also reads only steps before the onset, G gives 7.2 and 7.8% at β = −1 and +1, and 14.6 and 17.2% at −2 and +2. In `around` 17 and 53%.
6. **With the beginnings placed evenly and no state at all, A gives 8.6% and F for the score of A 6.7%,** where the reference of T-4217 gives 7.0 and 5.0%. The differences are 1.8 and 2.4 standard errors, under the rule of three. Placing evenly also drops the bouts that are no beginnings and merges beginnings within 90 s, so this column is the reference of the grid and not a second measure of T-4217.

## A state of the whole recording

Here the bouts keep their times and come from a recording that shares something with the new one: its third by noise, its number of listeners, its quarter of the day, or its day.

| | Moved by the rule of the plan, of 12 comparisons |
| --- | --- |
| `noise` | None, on either set |
| `company` | None, on either set |
| `hour` | E2 on 2022 and 2024: 49.0% where the reference gives 43.9%. None on 2023 |
| `day` | Seven on 2022 and 2024, four on 2023, and not the same ones |

**`day` is not a world of 2,000 studies, and its rates are not rates of a comparison.** This was found by the second count and counted again here ([`extra.py day`](../experiments/onset-shared-state/extra.py)). The 615 recordings with a bout of 2022 and 2024 lie on 288 days. 135 are alone on their day and lose their bouts, and 142 are in a pair, which has one arrangement. So every study sees nearly the same pairing, and a range of weeks is drawn around one arrangement. On 2022 and 2024 that arrangement gives the score of E −0.018 on average, where bouts from the whole season give −0.001. Of 2,000 dealings of the same recordings into parts of the same sizes, 18 are as low. On 2023 the pairing by day gives −0.001 and 1,079 of 2,000 dealings are as low. The plan expected no comparison to be moved in part 1 and by its rule that failed. Whether bouts of the same day find listeners that change less, as one set says and the other does not, is a question about whales that these two sets cannot settle.

## What the plan expected

| | Expected | Came out? |
| --- | --- | --- |
| 1 | No comparison moved by a state of the whole recording | **No.** E2 in `hour` on one set, and `day` as above |
| 2 | `minute` at β = ±1: A, B, C and F for A moved with more found, E and G not moved, D moved less than A, G not too generous at any strength | All but the last. D rises by 9 and 14 studies of 2,000, A by 968 and 475. **G is too generous by the rule in one of 24 cells** (6.1%, lower limit 5.1%), where it is fair by construction |
| 3 | `around` at ±1: A, B, C and F for A not moved, D, E and G moved | **No.** D and E are not moved |
| 4 | `quarter` at ±1: D moved | **No.** At −1 only |
| 5 | At the fitted strength: no expectation | Nothing moved, in any window |

The reason given for 3 was wrong for E: its two windows both lie inside `around`, so it does not hold the minute before fixed. The second count named this before the two outputs were compared.

Both checks that stop the program came out: the counts of the pages on the tables as they are, and in the reference world the studies at p ≤ .05 that T-4217's output has, number for number.

## The second count

A second agent, Claude Code with the same model, got the two plans, the tables and the second program of T-4217, and not the program of this page or any output. It wrote [`recount.py`](../experiments/onset-shared-state/recount.py) with seeds of its own. [Its output](../experiments/onset-shared-state/recount.txt). No person recounted, so this is a second count and not an independent one. Its files are as it left them.

- **What the tables show:** the same to every digit printed. Both excesses with their ranges on both sets, the twelve single steps, and the eighteen fitted strengths.
- **The cells,** 12 on 2022 and 2024 and 8 on 2023, 2,000 studies each. In `minute` at β = +1: A 57.5% (57.0% here), B 45.8% (45.9%), C 19.4% (19.9%), F for A 47.7% (48.4%), D 4.9% (5.2%), E 7.1% (5.5%, 2.1 standard errors apart), G 4.4% (4.8%). In `quarter` at +1: C 49.2% (51.6%), G 7.0% (7.8%). In `around` at +1: G 16.5% (17.5%). In `day`: E 39.5% (40.0%). In `hour`: E2 48.2% (49.0%), moved there too.
- **All 240 pairs of shares** ([`extra.py agree`](../experiments/onset-shared-state/extra.py)): 15 lie more than two standard errors apart where about 11 are expected, and 2 more than three, both in `day` on 2023 (A 6.7% here and 9.6% there). The cells of one program share their seeds, so the pairs are not 240 separate draws.
- **With the seeds of the second program this one gives its counts, number for number,** in the three cells tried: the reference, the beginnings placed evenly and `minute` at β = +1 (`extra.py seeds`). Every comparison but G, whose sets the two programs draw in different ways: 97, 96 and 93 studies here, 92, 91 and 88 there. So what lies between the two outputs is seeds, and two sets of 2,000 seeds can differ by more than their binomial error says: E2 with the beginnings placed evenly is 41.3% with one set and 37.7% with the other. The second program took the same random calls in the same order without being told to, so the two are one count of the rules by two texts, and not two draws.
- **It read the expectations as this page does:** 1 fails, 2 comes out for A, B, C, F for A, D, E and G, 3 fails for D and E, 4 holds at −1 only.
- **Thirteen places where the plan was silent or unclear,** each with the reading it chose. One can change counts: "the number of listeners of the recording" could be the `whales` column, which differs from the rows of listeners in 267 of the 615 recordings of 2022 and 2024. Both programs took the rows. The others: which of two bouts placed on the same second comes first, whether E reads every placed bout as "another bout" (it does here), and the order of the weeks in the range of the measured excess (by their number).
- **What it found wrong in the design** is taken up above: G fair by construction in `minute`, `around` no world where nothing is there, `day` one pairing, `quarter` fitted to the wrong excess, and the fitted cells before the grid.

## Limits

- **A state that begins with the onset and shows in the listeners only afterwards** looks like a response in these tables. No comparison here tells the two apart, and no world here has it.
- **The state of part 2 is read from the listeners' own clicks,** summed over the listeners of a recording. A state that their clicks do not show is not there. With one listener the state moves in steps of a twelfth, with five in far smaller ones, so the same β leans hardest on recordings with one listener.
- **Three windows and one curve.** A real state can have another shape, and the two cures that held here were not tried against others.
- **The fitted strengths come from the same tables,** one number for each set. The ends of a range are not what the tables show. They are what the tables do not exclude.
- **"Moved" compares two cells as if they were apart.** Both use the same seeds, the same shuffles and weeks, so three standard errors is stricter than it says, by an amount not measured.
- **One place and one kind of record.** Northeast Channel, one detector, 5-s steps, recordings of 5 and 9 minutes.
- **Weeks redrawn come from the weeks we have,** 59 and 26. Fixed records were not run.
- **No response was put in.** What each comparison finds of a planted response is in T-4217, for moved bouts only. G has no such number.
- **Exploratory.** I had every output of T-4217 and T-2748 before the plan.

## Test your own comparison

```python
import sys; sys.path.insert(0, "tools")
from onset_bench import false_alarm

print(false_alarm(my_test, state=("minute", 0.5), studies=200))     # also "quarter", "around"
print(false_alarm(my_test, state="noise", studies=200))             # also "company", "hour", "day"
```

`my_test(study, rng)` is as in [T-4217](onset-bench.md#test-your-own-comparison). For 2022 and 2024, β = −0.60 and +0.51 are the ends of what the tables allow for `minute`, −0.40 and +0.41 for `quarter`.

## Repeat it

```sh
python3 -I experiments/onset-shared-state/state.py | diff experiments/onset-shared-state/output.txt -     # 18 minutes on twelve cores
python3 -I experiments/onset-shared-state/state.py --measure                                              # what the tables show, seconds
python3 -I tools/test_onset_bench.py                                                                      # 34 tests
python3 -I experiments/onset-shared-state/extra.py | diff experiments/onset-shared-state/extra.txt -      # the four runs after the first, 3 minutes on twelve cores
python3 -I experiments/onset-shared-state/recount.py measure                                              # the second program
python3 -I tools/onset_bench.py | diff experiments/onset-bench/output.txt -                               # the table of T-4217, unchanged
```

Standard library only, tested with Python 3.13. Seeds are fixed, and the output does not depend on the number of processes. The tables are checked by SHA-256 before anything runs.

Sound: University of New Hampshire and JASCO Applied Sciences, [AEON](https://doi.org/10.25921/3xxc-dy12), [S-AEONL](../SOURCES.md#s-aeonl-aeon-slow-clicks). Tables: @abarsegov, T-2038. The rules of the comparisons belong to their pages.
