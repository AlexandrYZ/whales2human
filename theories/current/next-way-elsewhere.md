# Do the whales around it foretell where a hunting whale goes next, away from Blake Escarpment? Still open

At Blake Escarpment [the way of its neighbours helps to foretell](../../discoveries/group-keeps-course.md) where a hunting whale goes in the next two minutes. Nearly all of that evidence comes from this one place. We asked the same at seven other places, with a program that knows only the clicks before each forecast.

**The planned test cannot tell.** The slope is **+0.23 (−0.00 to +0.46)**. That is: where the neighbours' way would carry a whale by one degree a minute, as seen from the recorder, the whale went 0.23 degrees a minute further than its own movement foretold. 0 would mean that the neighbours add nothing. At Blake Escarpment the same rule gives +0.38. Both 0 and +0.38 lie within the interval. **So the finding stays what it was: shown at one place.**

T-3642 · owner @codeproger, with Claude Code (Claude Opus 5.6) · [#3642](https://github.com/DenisSergeevitch/whales2human/pull/3642) · 26 December 2026.
[Plan](../../experiments/next-way-elsewhere/plan.md) public as [`d16001de3f`](https://github.com/codeproger/whales2human/commit/d16001de3f8942c4bff2d1d54fbd136312b6bcfc) before any forecast away from Blake was compared with what came after it, scored once. The recordings had been used before for other questions, so this is exploratory.

## Result

A recorder on the sea floor tells from which side a whale clicks, not how far away it is. Whales that swim one way drift the same way round on one side of the recorder and the opposite way round on the other. A recorder that turns makes all of them drift the same way round. The test has a term for each.

| Slope of the next two minutes on the neighbours' way, beside the whale's own movement and a turning recorder | Slope (95%) | By the plan | Forecasts |
| --- | ---: | --- | ---: |
| **Seven other places** | **+0.226 (−0.004 to +0.457)** | **too uncertain to tell** | 1,344 in 135 weeks |
| Northeast Channel, apart because of its tide | +0.089 (−0.133 to +0.311) | too uncertain to tell | 1,156 in 59 weeks |
| Blake Escarpment, where the rules were chosen, no test | +0.380 (+0.243 to +0.518) | | 4,032 in 61 weeks |

A few busy weeks carry most of the weight: the 135 weeks tell as much as 26 equal ones would, the 59 as 18, the 61 as 11.

**The rule asked for an interval all above 0. It misses this by 0.004, and a miss it is.** Leaving out one week makes it a "yes" in 13 of 135 cases and leaves it a "cannot tell" in the other 122. Two other usual intervals made of the same weeks would leave out 0 by a little (below). And the near miss rests on [38 odd forecasts](#38-forecasts-make-more-than-half-of-it).

A [second program](../../experiments/next-way-elsewhere/second.py), written by another agent from the text of the plan alone, gives the same numbers of forecasts, slopes and intervals, to 0.001 ([output](../../experiments/next-way-elsewhere/results/second-score.txt)).

## What it does and does not say

- **It is no evidence against the finding.** The plan said beforehand that a slope half as large as at Blake would be [missed in six of ten tries](../../experiments/next-way-elsewhere/plan.md#what-could-this-study-detect). One as large would be found in nine of ten.
- **As a forecast it is not useful there yet.** With the numbers fitted at Blake, neighbours save 0.2% of the squared error (−1.7 to +2.1).
- **Without the term for a turning recorder the slope is +0.26 (+0.09 to +0.44).** We do not count this as a success. In made-up recordings a recorder that turns by some 0.4 degrees a minute gives +0.27 all by itself. The term itself is +0.05 (−0.12 to +0.22) at the seven places: no sign of a turn, and none excluded.
  **At Northeast Channel it is +0.18 (+0.04 to +0.31).** There whales do tend to drift the same way round, by a turn, a jitter of the bearings or the tide. Ships heard by some of these recorders [leave room for a turn](../failed/recorder-turns.md) in some seasons and not in others, and it is the same open question as for the [newcomers](../../discoveries/newcomer-course.md#could-the-recorders-turn).
- **We cannot tell the neighbours of the moment from those of the day.** With neighbours taken from another recording of the same day the slope is still +0.14 (middle 95% of the draws −0.02 to +0.31). With those of other days it is −0.01, as it should be.
- **Nothing here is about listening.** The cue is where others click from. Whales that keep one way for hours, or water that carries them all, would give the same. What is known about listeners stands [here](listener-summary.md).

## 38 forecasts make more than half of it

Found after the score, by an agent that was asked to break the result. The whales in our forecasts click every 0.35 to 1.4 s. Then there is a gap, and a few trains tick every 1.5 to 2 s. In 38 of the 1,344 forecasts the whale or a neighbour is such a train ([list](../../experiments/next-way-elsewhere/odd-trains.csv)). Most are at Virginia Canyons, and their clicks are often almost equally loud. At Blake Escarpment there are hardly any. **We do not know what they are.** They may be sperm whales in another mood, or something else.

**Without them the slope is +0.10 (−0.08 to +0.27).** The reading stays "too uncertain", but the near miss is gone, and so is most of the +0.30 at Virginia Canyons. The single forecast that weighs most, on 26 May 2020, is of this kind.

## Looked at in other ways, no vote

Planned, seven other places and Northeast Channel ([output](../../experiments/next-way-elsewhere/results/score.txt)):

| | Seven other places | Northeast Channel |
| --- | ---: | ---: |
| Beside whales of earlier recordings too | +0.19 (−0.04 to +0.42) | +0.08 (−0.14 to +0.31) |
| Beside one common way of the neighbours and the whales of the last hour and a half | +0.02 (−0.22 to +0.27) | +0.01 (−0.27 to +0.28) |
| Only if all neighbours are on the other side of the recorder, without the turning term | +0.38 (−0.23 to +0.99), 210 forecasts | −0.19 (−0.55 to +0.17), 499 forecasts |
| Dates close together as one unit, instead of weeks | +0.23 (−0.02 to +0.47) | +0.09 (−0.28 to +0.45) |
| Without the week that weighs most | +0.21 (−0.04 to +0.46) | +0.11 (−0.15 to +0.36) |
| A busy week counts no more than a quiet one | +0.48 (−0.06 to +1.02) | +0.02 (−0.29 to +0.33) |
| Without Cape Hatteras, where the Gulf Stream runs | +0.21 (−0.04 to +0.46) | |
| Without two recorders at Hatteras, one that leans and one with swapped hydrophones | +0.21 (−0.04 to +0.46) | |
| Virginia Canyons alone, 748 forecasts | +0.30 (−0.05 to +0.65) | |
| All others without Virginia Canyons | +0.09 (−0.29 to +0.47) | |
| Wilmington alone, 124 forecasts | +0.32 (−0.17 to +0.80) | |

Savannah Deep, Hatteras, Jacksonville and the second site in the Gulf of Maine are too thin to say anything alone (slopes from −0.85 to +0.41, intervals wider than 4).

After the score, seven other places ([output](../../experiments/next-way-elsewhere/results/after.txt)). They push it both ways, so none of them may decide:

| | Slope |
| --- | ---: |
| No whale that clicks every 1.5 s or slower | +0.10 (−0.08 to +0.27) |
| The largest movements cut at 2 degrees a minute instead of 4 | +0.24 (+0.08 to +0.39) |
| Both | +0.16 (+0.04 to +0.29) |
| Without the one forecast that weighs most | +0.19 (−0.01 to +0.38) |
| Leaving out one week, lowest and highest | +0.16 and +0.26 |
| Weeks drawn again instead of left out | +0.23 (+0.02 to +0.46) |
| Signs of whole weeks drawn at random | p = .041, where the plan's interval gives p = .054 |

## Weak points

- **Few weeks carry the weight.** This is the main reason for "cannot tell".
- **Directions only.** Without distances, slow whales nearby look like fast whales far away, and a common current looks like a common way.
- **Known recordings.** Whales at these places had been compared before, by [T-1782](../failed/shared-course-elsewhere.md), [T-1976](../../discoveries/shared-course-hatteras.md), [T-3175](../../discoveries/newcomer-course.md), [T-3245](opposite-drift.md) and others. We cannot tell whales apart, so the same ones may be in several weeks.
- **An early version of the power check had left the true relation in its input.** We saw its output for all test places. It could hint at the size of the relation, not at its sign ([plan](../../experiments/next-way-elsewhere/plan.md#what-we-saw-before-writing-this)).
- **Only whales that are still followed two minutes later** count, 1,344 of 1,909 forecasts.
- **Recordings were chosen with hindsight:** by how well their clicks fit the array, and without days of other animals. We also left out files that others keep closed or had used for the finding itself ([all rules](../../experiments/next-way-elsewhere/plan.md#recordings)). The forecasts themselves know nothing of what comes later: 648 recordings cut off at the moment of a forecast gave the same 648 forecasts.
- **An echo can count as a neighbour's neighbour.** The rule against echoes compares each neighbour with the whale, not with the other neighbours. This touches five forecasts, and without them the slope is +0.23 (−0.02 to +0.48).

## What would settle it

**About twice as many weeks**, these and as many new ones together, would show a slope of +0.25 in 91% of tries and one of +0.19 in 69%. Three times as many would show +0.19 in 85% (worked out after the score). The rule stands. For new recorders the program needs their tables, checksums and places. The one recorder inside the Gulf of Maine that we have gave only 32 forecasts, so the others there would hardly be enough. Later seasons off Virginia would help most, and first somebody should find out what ticks every 1.5 to 2 s there. Better still is a recorder that also gives distances, for then a turn can be told from a way.

[Commands](../../experiments/README.md#t-3642-the-way-of-the-neighbours-at-other-places) · [Every forecast](../../experiments/next-way-elsewhere/forecasts) · Sources: click tables of [T-2986](../../tools/whale-minutes.md) by @lemonleks from the recordings of [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and [S-AEON](../../SOURCES.md#s-aeon-aeon-recordings), University of New Hampshire and JASCO, kept by NOAA
