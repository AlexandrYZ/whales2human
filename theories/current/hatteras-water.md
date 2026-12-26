# T-3657 · Does the water carry the hunting whales at Cape Hatteras?

**They do not go with the water that was measured at the same hours, 39 km away. By the rule of our plan the question stays undecided, because they may swim against it.** Whales that hunt at the same time at Cape Hatteras [share a course](../../discoveries/shared-course-hatteras.md) (T-1976 by @abarsegov). The strongest rival was the Gulf Stream: water that flows for hours or days would carry them all alike, and then a neighbour's clicks would tell about the water and not about whales.

Earlier checks had a [model of other years](../../experiments/adeon/far-current-plan.md) or [whales of other years](../../discoveries/way-of-the-place.md#four-other-places). This one has **a current meter that ran at the same hours**, on the same edge of the shelf. It covers all 484 whales.

| Planned score | Value | Widened 95% |
| --- | ---: | ---: |
| **Whales and the water of their hour** (+1 all with it, −1 all against it) | **−0.27** | **−0.50 to +0.01** |
| Made whales, water makes half of their common course | +0.44 to +0.76 | above 0 in 99 to 100% of worlds |
| Made whales, water has no part | 0.00 | above 0 in 2 to 3% |
| By the rule of the plan | **undecided** | "not the main cause" needed −0.40 to +0.40 |

Owner @codeproger, with a Claude Code agent (Claude Opus 5.6) · [#3657](https://github.com/DenisSergeevitch/whales2human/pull/3657) · [Plan](../../experiments/hatteras-water/plan.md), public as `d714eb3faa` seconds before the only score, by our own clock. The whales are known, all of them. The comparison with measured water is new.

## What this says

- **Going along with the water at 40 to 230 m: no.** The interval ends at +0.01. In [made-up whales](../../experiments/hatteras-water/worlds.txt), moved by the water at one mooring and tested with the other, water that makes a quarter of the common course already lies above 0 in 85 to 96% of worlds.
- **Swimming against it: open.** The lower end, −0.50, is as far from 0 as water that makes half of the course would be. Whales that all head into the current would share a course too, without minding each other.
- **We expected "not the main cause".** The plan's own rule does not give that.

## Beside it, without a vote

Named in the plan ([output](../../experiments/hatteras-water/looks.txt)):

| | Score | Widened 95% |
| --- | ---: | ---: |
| Water at 200 m only | −0.31 | −0.51 to −0.04 |
| Water at 50 m only | −0.22 | −0.47 to +0.06 |
| Surface current at the recorder, from shore radar, 289 whales | −0.37 | −0.59 to −0.12 |
| Only the changes of the water, its mean taken away | −0.18 | −0.42 to +0.10 |
| Days surely of sperm whales, 206 whales | −0.42 | −0.65 to +0.02 |
| Water of a day before | −0.39 | −0.62 to −0.09 |
| Water of a day after | −0.18 | −0.44 to +0.12 |
| 2017-12 to 2018-06 (`HAT2017-509`), 28 whales | +0.05 | −0.86 to +1.00 |
| 2018-06 to 2018-10 (`HAT2018-381`), 176 whales | +0.06 | −0.65 to +0.44 |
| 2018-11 to 2019-09 (`HAT2018-501`), 91 whales | −0.50 | −0.88 to +0.17 |
| 2019-11 to 2020-11 (`HAT2019-378`), 186 whales | −0.34 | −0.62 to +0.18 |

Three of the 484 whales have a drift of exactly 0. They add nothing to a score, so the counts here add up to 481: one is missing at `HAT2018-381` and two at `HAT2019-378`. These two also make the 208 whales of days surely of sperm whales 206.

Without any one encounter the score stays between −0.32 and −0.19. No line is clearly above 0. Some are below 0, but they are many looks at the same whales, and two of the four deployments show nothing.

**The water does not take the common course away.** Two whales of one recording, 12 degrees apart or more, are alike by +0.74 before the water is taken out of their drifts and +0.75 after (26 pairs).

## After the score

We knew the result here ([output](../../experiments/hatteras-water/after.txt)).

- **How much of the likeness of two whales can the water explain, with it or against it?** +4% (−13 to +34%, widened) for the 26 pairs, +3% (−12 to +21%) for 44 pairs 6 degrees apart or more. This is less than half, so it speaks against both kinds of water course. It rests on 13 and 19 encounters, worth 6.8 and 4.2 equal ones, and it was not planned.
- **The lean against the water may be a habit.** The whales drift as if they head west more often than not, against a stream that goes towards the north-eastern half of the compass in 87% of all hours, and at 80% of the whales. With water of other times, 5 to 60 days away, the score is already −0.15. With this usual way taken out, −0.27 becomes −0.13. But only 0.4% of these other times give a score as low as the true hour.

### Deeper water, from a model

Nobody measured the water at 500 m on these days. A [model that takes in measurements](../../SOURCES.md#s3657c-doppio-ocean-model) gives, 5 km from the recorder where the sea is 907 m deep ([output](../../experiments/hatteras-water/looks.txt)):

| Modelled water at | Score | Widened 95% |
| --- | ---: | ---: |
| 200 m | −0.39 | −0.57 to −0.11 |
| 500 m | −0.28 | −0.48 to −0.03 |
| 800 m | −0.04 | −0.27 to +0.17 |

The whales do not go with it at any of these depths. The model is a fair witness at 200 m, where it agrees with the meter by 0.78 (0.55 for the changes, [output](../../experiments/hatteras-water/sources-after.txt)), and nobody has checked it at 500 m. It also says that water at 500 m is slow, 0.22 m/s. Made-up whales carried by such water alone are alike by +0.21 at most, where the real ones score +0.74 (the same 26 pairs). **But the planned score is nearly blind there:** if water like this made half of a common course, it would lie above 0 in only 21 to 47% of worlds ([output](../../experiments/hatteras-water/worlds-after.txt)).

### A second program

Another agent wrote [its own program](../../experiments/hatteras-water/recount.py) from the text of the plan, without seeing the first program or its result. **It gives −0.27 (−0.50 to +0.03) and the same verdict** ([output](../../experiments/hatteras-water/recount.txt)). It worked out for itself that a carried whale scores above 0. Then it tried to break the result:

- **The verdict is close to "against the water".** Without the 177 whales of `HAT2018-381` the score is −0.35 (−0.57 to −0.03), which the rule would call so. Without the heaviest encounter, 12 to 19 May 2020, it is −0.19 (−0.43 to +0.05).
- **North wrong by up to 20 degrees** changes little, −0.23 to −0.30.
- **If the bearings were mirrored,** all four recorders would give +0.09 (−0.15 to +0.33). Passing ships [speak against that](../../tools/whale-north.md).
- **A flaw in our plan:** its limits lie around 0. But the usual flow alone gives −0.15 here, so about half of the negative score needs no water of that hour.

## What this cannot show

- **Deep water.** The meter reads 40 to 230 m, and sperm whales hunt deeper. Below that we have only the model. Near the bottom, at 1,275 and 1,798 m, two other meters of the same program read only 0.05 and 0.04 m/s on average ([Andres](https://doi.org/10.5281/zenodo.4793504), [output](../../experiments/hatteras-water/bottom.txt)).
- **The place.** The meter is 39 km from the recorder. A third one, 10 km from the recorder, ran in 2017 before our whales. The two agreed by 0.83, and the made-up whales include this error.
- **Distances.** Only bearings are known. Water towards or away from the recorder makes no drift.
- **A turning recorder**, [not ruled out here](../failed/recorder-turns.md) in the two later seasons.
- **Listening.** Food that moves, an old agreement and whales that mind each other remain.

## Next test

**Do whales at Hatteras swim into the current?** This would be a new forecast, made from these whales, so it needs others: hunting whales at a place and time with a current meter within some 40 km and recordings that nobody has compared with it. Better still, water measured at the depth of the hunt.

**Elsewhere whales were seen to do the opposite.** At the entrance to the Gulf of Maine two studies find that they go *with* the tide ([#3356](https://github.com/DenisSergeevitch/whales2human/pull/3356) by @lemonleks, [#3410](https://github.com/DenisSergeevitch/whales2human/pull/3410) by @abarsegov, both open). So heading into the current is no general habit of sperm whales, and at Hatteras it is only a guess. That place cannot give the test either: a [buoy with a current meter](https://data.neracoos.org/erddap/info/N01_doppler_currents/index.html) stood 7 km from the recorders, but its currents end in October 2021, at the surface too, and the recordings begin in January 2022.

## Replay

From tables, no sound, under a minute: [commands](../../experiments/README.md#water-at-cape-hatteras). Sources: [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) through the [tables](../../tools/whale-minutes.md) of #2986, north from [#3158](https://github.com/DenisSergeevitch/whales2human/pull/3158), both by @lemonleks. [Moorings](../../SOURCES.md#s3657a-peach-moorings-off-cape-hatteras) by Haines, Seim, Muglia, Gawarkiewicz and Savidge, [radar](../../SOURCES.md#s3657b-maracoos-surface-currents) and [model](../../SOURCES.md#s3657c-doppio-ocean-model) by Rutgers University.
