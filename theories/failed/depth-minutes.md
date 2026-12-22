# T-NEW · Two companions at depth did not climb and drop together, minute by minute, and neither went before the other

**Not together.** While two companions within 5 km hunted at the same time, their small changes of depth over two minutes did not agree (correlation -0.05, p = .87, 877 minutes of 103 meetings).
**Not one after the other.** What one did in two minutes did not come back in the other's next two (-0.02, p = .80, 1,737 minutes).
**A correlation of 0.1 would have been found in about nine of ten tries.** A second program with a looser chance saw a weak agreement at the same time (+0.09, p = .014). It does not hold under the planned chance (p = .17 to .26).

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, public before the score](../../experiments/depth-minutes/plan.md) · [output](../../experiments/depth-minutes/output.txt) · [replay](../../experiments/README.md#depth-minutes)

## Why this question

Close companions hunt at a little more alike depth in the same dive than in neighbouring dives ([T-1566](https://github.com/DenisSergeevitch/whales2human/pull/1566), open). If they adjusted to each other as they hunt, their climbs and drops would agree, or one would follow.

## The test

[S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags), Irvine et al. 2019, CC0: depth once a second. Once a minute at the bottom of a dive we take the change of depth over the next two minutes, less what the whale's own last minutes, its depth and the time in the dive foretell. This news is about 23 m. Chance: the companion's dive is exchanged for one of its neighbouring dives, laid at the same time since its start. So the common shape of dives that began together does not count.

| Whales apart | Same two minutes | p | One goes before | p |
| --- | ---: | ---: | ---: | ---: |
| **Within 5 km (decides, limit .025)** | **-0.046** | **.87** | **-0.016** | **.80** |
| 0 to 1 km | -0.114 | .96 | -0.025 | .73 |
| 1 to 5 km | +0.008 | .44 | -0.009 | .72 |
| 5 to 20 km | +0.033 | .26 | -0.053 | .93 |
| 20 to 300 km | -0.001 | .62 | +0.010 | .52 |

One whale 1, 3, 4 or 5 minutes before the other: p from .11 to .91. Without any one whale: p from .44 to .96. Changes over one and five minutes: p = .34 and .57. (The plan speaks of 139 meetings. In 103 of them there are enough neighbouring dives to compare with.)

## Where the two programs differ

The second program shares no code. It uses the bend of the depth curve in place of the forecast, whales at any distance, and moves one whale in time as chance.

| Bend of the depth curve | Agreement | p |
| --- | ---: | ---: |
| One whale moved in time | +0.092 | .014 |
| The same, the usual shape of its dives taken away | +0.082 | .037 |
| Neighbouring dives as chance, as planned, any distance | +0.033 | .17 |
| The same, within 5 km | +0.023 | .26 |

The more the common shape of dives is held fixed, the less is left. We take this as the likely reason, not as proven. For one whale before the other both programs say no (p = .11 to .15 in the second).

## What this means

- The likeness of depth within a dive is one of the **level**, not of the moves. The two seem to choose or find a depth and then climb and drop on their own.
- With [T-1667](https://github.com/DenisSergeevitch/whales2human/pull/1667), which looked for effects of sound on the next minute's depth, there is no sign of an answer in depth on this scale.
- What remains is how the level is set, in the descent.

## Limits

- One sea, two groups, 2007. Clocks of the tags cannot be checked ([T-1669](https://github.com/DenisSergeevitch/whales2human/pull/1669)). An error of a minute or two would hide an agreement at the same time, but then the rows of one before the other should show it.
- An agreement below 0.05 would mostly be missed.
- No sound.
- Both programs were written by the same agent.
