# Plan: ships that no test has used. Can a turning recorder make new whales in the Gulf of Maine move the way of the others?

Written 27 December 2026, before any drift of these ships was scored. Owner @codeproger, with Claude Code (Opus 5.6). Parent: [T-3175](../../discoveries/newcomer-course.md) by @abarsegov.

**Why.** In the Gulf of Maine a whale that is newly heard moves the way of those heard before it, +0.41 for 83 whales. Those recorders give bearings only, so one that turns would do the same. Passing ships were to rule this out and [did not](../newcomer-course/plan-ships-gulf.md#outcome): two stretches of one passage, 360 s apart, were alike by +0.70, and with such turns strangers reach the whales in 8.2% of tries. The limit was 5%. **That verdict hangs on 20 pairs**, and one passage takes it to 5.2%. The page asks for "more ships than there are".

**They are in the repository already.** @lemonleks heard ships on other days at six recorders of the same network, to find north ([`gulf/ours`](../whale-minutes/gulf.py), [#3158](https://github.com/DenisSergeevitch/whales2human/pull/3158)). Nobody has asked them how a turn lasts.

| New ships, [counted](count.txt) without a look at a rate | Stretches in passages | Pairs 180 s apart | 360 s apart |
| --- | ---: | ---: | ---: |
| Jordan and Wilkinson Basin, 85 km inside | 93 in 53 | 39 in 25 | 15 in 15 |
| Northeast Channel, three years | 83 in 43 | 40 in 22 | 18 in 18 |
| **All six** | **176 in 96** | **79 in 47** | **33 in 33** |
| Scored before, for comparison | 118 in 69 | 47 in 29 | 20 in 20 |
| The rule needs | 30 in 15 | 30 in 15 | 15 in 8 |

One recording is in both sets. It is left out here.

**Closest results.** The failed reading named above, whose rule and program we take over, and [T-3294](../../theories/failed/recorder-turns.md) by @sergey-nechaev for Hatteras and Virginia Canyons. **Shared encounters:** the 83 new whales are those of T-3175, so this can remove or keep a rival and cannot confirm the whales again. The ships are new to the question. Two of the six recorders, AMAR929 and AMAR696, gave ships to the first test too, on other days.

**What tells the two explanations apart.** If recorders turn for minutes on end, the leftover drift of a new ship goes on in the same sense 360 s later, by about +0.5 or more. If the first 20 pairs were chance and wrong sounds, it is near the +0.15 and +0.26 of ships further south.

**Seen before this plan:** all that is published on the first test, the root mean square of the old ships (0.69 degrees a minute), the numbers in the table above, and north and its error for each recorder, which the parent page gives. **Not seen:** any drift of the new ships or how alike they are.

## The test

1. [`new_ships.py`](new_ships.py) makes the stretches with [`ship_drift.py`](../newcomer-course/ship_drift.py), unchanged.
2. [`ships_gulf.py score`](../newcomer-course/ships_gulf.py), unchanged, gives reading 1 once for the new ships alone and once for new and old together.
3. Its rule: at 180 and at 360 s strangers reach the whales in less than 5% of tries, and in less than 10% in 95% of 200 draws of the passages.

| New ships alone | New and old together | We say |
| --- | --- | --- |
| Rule holds | Rule holds | **A turn alone does not make it.** The earlier failure came from few ships |
| Rule holds | Rule fails | **The failure does not come back, and all ships together leave it open** |
| 5% or more at 180 or at 360 s | | **A turn stays possible, for the second time** |
| Below 5% at both, but 10% or more in the draws | | **Undecided** |

A failed first test followed by a second one makes a lucky "yes" easier. That is why new ships alone are not enough for the first line.

**We expect** the rule to hold for the new ships. For all together we do not know.

## What could this study detect?

Made-up ships, as many as the new ones, with the rates of the old ones and a given likeness from one stretch to the next, 200 sets each ([output](power.txt), seeds 0 to 199). The full rule for the new ships alone holds in

| Likeness | 0 | 0.15 | 0.26 | 0.5 | 0.7 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rule holds | 100% | 94% | 84% | 22% | 0% |

So a turn that lasts as the first 20 pairs show it would not slip through, and ships like those further south pass in most sets. In between, around 0.5, the test can go either way. Passages of one day are counted as independent there. The 33 lie on 28 days.

**Would the ships show a turn?** North, place and clock are fitted to the same ships and could hide one. We put a steady turn into each passage: 0.94 of 0.5 degrees a minute comes back, and 0.98 of 1.0 and 1.5 ([output](planted.txt)).

## Tries to break it, fixed now, no vote

- [`recount.py`](recount.py), a second program for the same question. On the old ships it gives 0.5% and 7.9% where the first gave 0.2% and 8.2%. With 15,000 tries the first gives 0.5% as well.
- Without each recorder in turn, and every passage counted alike. The program prints both.
- Only the three recorders inside the Gulf, where the whales are.
- One passage a ship and day.
- Jumps of 2 and of 5 degrees in half a minute as the limit, in place of 3.
- Stretches that begin at every half minute, for how likeness goes with the time between them.

## What it cannot show

- That recorders stand still. Ships give an upper limit, errors of place and hearing included.
- A recorder that turns only in a strong current, while no ship is loud enough.
- Two whales heard at the same time ([T-2233](../../discoveries/gulf-course.md#could-the-recorders-turn)). They need no lasting turn. The program prints that reading too, and we expect it to stay open.
- That whales listen to each other. A shared course needs no listening, and no check of the progress bar can pass here. This audit settles how safe one row of the README is.
