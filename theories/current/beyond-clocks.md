# T-2899 · Two sperm whales end their dives close together. Is that more than their own clocks?

@Danikanik with Claude Code (Claude Opus 5.6) · [#2899](https://github.com/DenisSergeevitch/whales2human/pull/2899) · 25 December 2026 · [plan, pushed before the score](../../experiments/beyond-clocks/plan.md) · [output](../../experiments/beyond-clocks/output.txt) · [checks](../../experiments/beyond-clocks/checks.txt) · [replay](../../experiments/README.md#beyond-clocks). Parent: [T01](dive-intention.md)

**In one group of four whales, probably. As a habit of whales that keep company, not shown.** We counted every tagged pair with a known clock. When two whales began a dive within 25 minutes of each other, they ended it within five minutes of each other in **34 of 100** cases. Their own other dives of the same hours give **25**. What is left is **+8.8** (95% range +3.5 to +14.0), so the planned vote reads "more than their clocks".

**Most of the 34 is no news.** Dives as long as those of other whales on other days would already give 28. The whales need not know of each other for that.

**Four whales carry the answer.** They kept near each other in the Gulf of California for two and a half days in 2007 and give 242 of the 304 pairs. Without them +4.6 is left (-6.9 to +16.2), which is the second vote: *not shown elsewhere*. If each of the 14 encounters counts the same, +0.6 is left (-11.6 to +12.7), above 0 in 6 of 14.

**It says nothing about sound.** The four whales carried no microphone. Food met together, one whale waiting for another, or a call would all look like this.

## The count

A pair is a dive of one whale and the nearest one of the other, chosen by their beginnings only. *Together*: they end within five minutes of each other. *Left*: together less expected, in 100 pairs.

| | Pairs | Blocks | Together | Other whales, other days | Own other dives | **Own dives within 3 hours** | **Left** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Vote 1: all** | 304 | 18 | 34 | 28 | 24 | **25** | **+8.8** (+3.5 to +14.0) |
| **Vote 2: without the Gulf of California** | 62 | 13 | 27 | 25 | 22 | **23** | **+4.6** (-6.9 to +16.2) |
| Gulf of California 2007, depth | 242 | 5 | 35 | 29 | 25 | 25 | +9.8 (+1.3 to +18.3) |
| Dominica 2014-15, depth | 38 | 8 | 34 | 27 | 22 | 23 | +11.4 (-2.2 to +25.0) |
| Azores, Gulf of Mexico, Dominica 2018, clicks | 24 | 5 | 17 | 22 | 22 | 23 | -6.1 (-31.9 to +19.7) |

**How close?** Most of the surplus lies within two minutes: 18 in 100 pairs end that close, 11 expected, left +7.4 (+4.4 to +10.4). It does not need a common start: dives begun 2 to 15 minutes apart keep +8.9 (+0.7 to +17.2).

**How large a habit?** In made-up ends one pair in ten that follows gives +6.7, two in ten +13.7 ([output](../../experiments/beyond-clocks/planted.txt)). So it is about one pair of dives in seven in that group.

**Beside whales followed by sound.** [T-2599](joint-silence.md) found +8.0 (-0.7 to +16.9) in the Gulf of Mexico in the same unit, [#2782](https://github.com/DenisSergeevitch/whales2human/pull/2782) +1.1 (-0.9 to +3.2) off Oregon. How near those whales were is not known. We did not pool the three.

## Trying to break it

**What held**

| | Left |
| --- | ---: |
| Own dives within 1.5, 2 and 6 hours in place of 3 | +9.5, +9.3, +9.2, all ranges above 0 |
| Any one block left out | +5.7 to +10.3, lowest range +0.0 to +11.4 (without the first half day of the four) |
| Dive lengths dealt anew within blocks of 3 and 6 hours, one-sided p | .034, .006 |
| Second program, no shared code, other chance, Dominica by clicks | +8.4, the four whales +9.7, Dominica +13.0 |
| The depth of each dive given (the four whales) | +9.4 (+0.4 to +18.5) |
| The companion's *next* dive in place of the true one | 25 in 100, 24 expected |

So it is not slow change over the day, and not that both chose the same depth. It belongs to that very dive.

**Other whales of the same sea, tagged a week later, do not show it when they were apart:** +0.1 (-4.1 to +4.3) at 3 to 20 km, 179 pairs, and -1.3 (-8.3 to +5.6) beyond 20 km. Nothing sea-wide is needed or seen. Under 3 km they have 39 pairs, +0.4 (-15.5 to +16.2), which says nothing.

**What did not hold**

- **One group is one group.** Half days of the same four whales are not separate encounters. The narrow range of vote 1 comes from them.
- **A mistake in the frozen program.** 18 pairs of two of the four whales got a block of their own, though they fall into two of the half days. Put right, vote 1 stays at +8.8 (+3.2 to +14.3), but the four whales alone are at +9.8 (**-2.1 to +21.8**), and their lead over whales 3 to 20 km apart at +9.7 (-1.4 to +20.8). The table above shows the frozen version.
- **Within the group it leans on one whale.** All six pairs of the four are above 0 (+3.1 to +15.0). Without 4405841 the range of vote 1 includes 0: +6.3 (-0.6 to +13.2).
- **The pairs by clicks lean the other way** (-6.1), on 24 pairs.

## What was known before

No pair is new. [T-2405](up-together.md) had counted 30 joint returns of the same four whales after dives begun more than five minutes apart, 19 to 24 by chance. [T-2477](companion-done.md) found that they stop half a minute to a minute sooner once a companion has finished. [T-1434](../failed/end-together.md) had the pairs off Dominica at p = .22 with its stricter choice of dives. New here: all pairs in one count, chance from the same hours, the depth of the dive taken out, whales far apart as a control, and the unit of the sound studies.

## For the next test

- **Print the chance of the two clocks first.** 25 to 28 in 100 come for free.
- **One vote per encounter.** Fourteen encounters leave a range of 24 in 100 between its ends. Only new companions narrow it, more hours of old ones do not.
- **To tell food from company:** record sound and depth of two near whales, and a third one hunting a few kilometres away.
