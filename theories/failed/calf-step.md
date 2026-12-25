# T-2791 · A humpback mother and her calf, reported to feed in step, do not match single mouthfuls as some minke whales do

**No, by the rule we fixed before the score.** In twelve dives that they made together, 11.5% of their mouthfuls fell within 2 s of one of the other whale. Chance gives 9 to 10%. The share matched beyond chance is 1 to 3%, at most 15%. In the two groups of minke whales that showed a match it was 41% and 81%.

**The published sign of their step says little about single mouthfuls.** In 2012, 84% of the calf's mouthfuls were reported within 20 s of one of its mother's. She takes one about every 46 s, so while she feeds nearly every moment is that close. In the marks we used it is 78%, and 76% if the calf only starts its dives when it did and then feeds at its own pace.

**They do dive together, and a loose tie stays open.** After the score we saw that the calf tends to take its mouthful after hers and seldom just before. That needs another pair. This is one pair on one evening. No sound is involved, and nothing here is about sperm whales.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2791](https://github.com/DenisSergeevitch/whales2human/pull/2791) · 25 December 2026 · [plan, public before the score](../../experiments/calf-step/plan.md) in `81833a20d` · [output](../../experiments/calf-step/output.txt) · [second count](../../experiments/calf-step/check.txt) · [after the score](../../experiments/calf-step/after.txt)

## Why we asked

A lunge is one mouthful: the whale speeds up, opens its mouth and brakes. [T-2749](https://github.com/DenisSergeevitch/whales2human/pull/2749) asked whether Antarctic minke whales in company match single lunges beyond diving together. Two of four groups did, clearly, at a steady distance in time. Its rule needed three groups, and the clocks of its tags may differ by seconds.

[Tyson and colleagues (2012)](https://doi.org/10.3354/meps09708) put tags on a humpback mother and her calf off Antarctica, with both clocks set to GPS time first. They describe the calf as feeding in step with her. They gave no chance level. So the pair is a good test: another species, known company, known clocks.

## Result

Only the inner lunges of a common dive count, not its first and last. Both chance worlds keep the first lunge, the last one and their number for each whale and dive. "Order" shuffles the whale's own pauses. "Shape" takes the pattern of another of its dives. One steady shift between the whales of up to 30 s is learned on every second dive and used on the others.

| 12 common dives, 87 inner lunges | Hits | Chance: order, shape | Matched beyond chance (95% limits) | p | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| **The vote:** shift learned on other dives | 11.5% | 10.3%, 8.7% | **1.3%** (−8 to 13), **3.1%** (−6 to 15) | .39, .26 | **No** |
| Second reading, no vote: best shift up to 5 s, as in T-2749 | 23% | 13.7%, 15.2% | 10.7% (−1 to 27), 9.2% (−3 to 26) | .014, .031 | No |

- **"No" was defined as** an upper limit below 41%, the share of the weaker matching group of minke whales.
- **The second reading hints at a small match** near equal clocks (shift 1 s). It fails T-2749's own rule (p ≤ .01 and 10%), and one long pause shared by both can make as much.
- The two halves of the dives chose different shifts, 13 s and half a second. A steady tie would give the same one.
- A second program, written from the plan without code of the first, finds the same 12 dives, 87 lunges and hits.

### The published figures beside chance

| Calf's lunges (102 in 32 dives) with one of the mother's | Real | Calf's record moved by 3 to 30 minutes | Only the start of each of its dives kept | p against the last |
| --- | ---: | ---: | ---: | ---: |
| within 20 s | 78% | 61% (50 to 72) | 76% (68 to 83) | .24 |
| within 5 s | 29% | 16% (9 to 23) | 20% (13 to 28) | .012 |

- We used lunges marked again in 2020 by someone else (102 of the calf). The paper has 118 and gives 84% and 35%. We do not have those marks, so the chance level for exactly 84% is not known.
- **Diving and feeding at the same time is real.** The 20 s figure is well above a calf moved by minutes. It does not show more than that.
- The 5 s figure is somewhat above chance, like the second reading above.

## How sure is the "no"?

200 made-up pairs a row, built in the real dives with patterns of humpbacks tagged on other days.

| Made-up pair | The vote says yes | As little match as the real pair |
| --- | ---: | ---: |
| No link (planned) | 0.5% | |
| One long pause shared in each long dive (planned) | 7.5% | |
| 20% of the calf's inner lunges within about 1 s of a fixed delay after hers | | 25% |
| 30% | 64% | 7.5% |
| 40% | | 3.5% |
| 50% | 97.5% | 1.5% |
| 50%, but within about 3 s (after the score) | 39% | |
| All, but within about 5 s (after the score) | 46.5% | |

So a tight tie of four in ten of the calf's lunges or more is unlikely. **A small tie, or a loose one that wavers by several seconds, would often be missed.** If all of the calf's lunges followed hers that loosely, hits counted within 10 s would show it in 98.5% of made-up pairs. In the real pair they do not (p .38 and .17, next table). A loose tie of half of them would show in 38% only.

## Trying to break it

*Chosen after the score.*

| Check | Outcome |
| --- | --- |
| Surface at 1 or 3 m, dives begun within 10 or 60 s, two lunges enough | The vote stays "no" in all five, 3% or less by the smaller world |
| The same for the best shift up to 5 s | 9 to 11%. It turns to "yes" once, at 60 s, with 10.6% |
| Any one dive left out | −6 to 4% by the vote |
| Clocks taken as they are, hits within 2 s | 11% and 12%, p .014 and .013 |
| The calf 4.5 s behind, the delay the paper found for depth, hits within 2 s | 4% and 1.5%, p .22 and .39 |
| The same, hits within 10 s | **35% and 33%, p .004 and .007.** One of six such looks |
| Hits within 10 s with a learned shift | 9% and 17%, p .38 and .17 |
| The calf's inner lunges in the 20 s after one of hers | 24 of 38, chance 18 to 19, p .06 and .015 |
| The same in the 20 s before one of hers | **6 of 38, chance 13 to 15, p .003 and .001** |

The last four rows point to a calf that lunges loosely behind its mother. We found this by looking, in the same 38 lunges, and count it as an idea. The paper too has the mother first, in 60%.

## What it means

- **For T-2749:** close company, common dives and known clocks do not by themselves bring matched lunges. So the strong match in two minke groups is not something the method finds in every pair that dives together. It is no proof that those whales heed each other. They may have met the same krill.
- **For whales in company as a yardstick** ([T-2750](https://github.com/DenisSergeevitch/whales2human/pull/2750)): shared dives do not promise shared single moves.
- **For anyone who reports "within so many seconds":** give the share that two whales feeding at the same time would reach. For an animal that acts every 46 s, a window of 20 s to each side covers 87% of the time.

## Limits

- One mother and one calf, one evening of two and a half hours, 12 dives. The 87 lunges are 9% of the 924 made while both had tags. Whether grown humpbacks in company match is not answered.
- A calf is learning to feed and may be a poor partner for this test.
- One person marked the lunges of both whales. Looking at one while marking the other would make a match, not hide one.
- The shift was allowed up to 30 s where T-2749 first allowed 5 s. We changed this before the score, because made-up calves that follow by 10 s were always called "no" the old way. Both readings are given.
- The limits redraw twelve dives. That is few, and the true limits may be wider.
- One agent did the study and both programs. No person and no second agent has checked it yet.

## Other sets we looked at, blind to any match

| Set | Pairs with time in common | What is missing |
| --- | --- | --- |
| Humpbacks of Monterey Bay, 2014 to 2023 ([Cade 2026](https://doi.org/10.25740/cj696yz9785)) | 35 | Mostly one or two lunges in a dive. We read depth for the two dates with the most lunges: one common dive with three lunges of both, 2 inner lunges |
| Blue whales off California, 2010 and 2011 ([Sweeney and colleagues 2019](https://doi.org/10.5281/zenodo.4947777)) | 9 | One pair dived together. Five usable dives, 23 inner lunges |
| Two more humpbacks of this archive, 4 June 2010 | 1 | No dive in which both lunged |

In Monterey Bay some pairs did keep company: on 25 September 2023 two humpbacks began 25 of 30 dives together, 6 by chance. For them a test with one lunge a dive would have to be made.

## What would settle it

Two grown humpbacks in company that feed on krill, both tagged, with 30 common dives or more. Fixed beforehand: the follower's lunge falls in the 20 s after the other's more often than in the 20 s before, against shuffled pauses.

## Credit

Tags on the whales: **Ari Friedlaender, Reny Tyson, Alison Stimpert, Andrew Read and Douglas Nowacek**, published by **Benjamin Hoffman, Maddie Cusimano and colleagues** (2023), [Bio-logger Ethogram Benchmark](https://doi.org/10.5281/zenodo.7947104), CC BY 4.0, [S2474H](../../SOURCES.md#s2474h-humpback-tags-of-the-antarctic-peninsula). The first study of this pair: **Reny Tyson, Ari Friedlaender, Colin Ware, Alison Stimpert and Douglas Nowacek** (2012).
