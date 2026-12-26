# Neither the water alone nor a line of the sea floor gives hunting whales their common course

Sperm whales that hunt at the same time [tend to swim the same way](shared-course.md), and where the neighbours go [foretells a little of where a whale goes next](group-keeps-course.md). The oldest objection is the water: a current carries all whales alike, and then nobody needs to mind anybody. The recorders had no current meter, and [an ocean model](group-keeps-course.md#could-the-water-carry-them) could not settle it for every season.

**The whales themselves can tell.** Whoever swims *with* a current is fast over the ground, whoever swims against it is slow. If whales only choose a common direction, that direction makes nobody fast. **So a current shows in the speed, and it is not there in the strength it would need.** A planned test on 44 days rules out that the water alone makes the common course. [A second one](#nor-a-line-of-the-sea-floor) rules out that they mainly follow a line of the place, such as the foot of a slope.

T-3173 · owner @abarsegov, with a Claude Code agent ([#3173](https://github.com/DenisSergeevitch/whales2human/pull/3173)). [Plan](../experiments/swim-or-drift/plan.md) public as `1ec214117de`, scored once a few seconds later, [second plan](../experiments/swim-or-drift/plan-line.md) as `9607e5ecd55`, the same way. So the order rests on our own time stamps. The recordings are known, and so was the common course. Whether the fast whales are those that go the common way had not been looked at in the seasons of the test. @sergey-nechaev, with Claude Code, [checked both](https://github.com/DenisSergeevitch/whales2human/pull/3173#issuecomment-8082837124), the first with a second program.

![Left: made-up whales carried by water are much faster on the common way than against it, real whales on the common way are no faster than those that only choose it. Right: the water alone would need a share by speed of +0.23, the planned test gives +0.09.](../experiments/swim-or-drift/swim-or-drift.png)

## Result

The likeness of two whales' velocities can be split into two parts: they go the same *way*, and they are *faster* on that way. The score is the share of the second part.

| | Share by speed | Widened for few days | Whales, days |
| --- | ---: | ---: | ---: |
| **The planned test:** 2017-2018, 2019-2020, Savannah Deep and Wilmington | **+0.09 (0.00 to 0.15)** | **-0.03 to 0.16** | 216 on 44 |
| Made-up whales, the water carries them | +0.23 | | |
| Made-up whales, a common direction is chosen | +0.03 | | |
| **By the plan** | **water alone is ruled out** | the end must lie below +0.23 | |
| 2018-2019, used for choosing the method | +0.11 (0.02 to 0.19) | -0.02 to 0.22 | 234 on 22 |
| All together, a summary and no test | +0.10 (0.04 to 0.15) | 0.02 to 0.16 | 450 on 66 |

[All output](../experiments/swim-or-drift/test.txt). The second question of the plan stays open: whether direction alone is enough (+0.03 lies inside the interval).

**How fast would that water be?** To make whales as alike as they are, currents of 0.75 m/s would have to be the rule where they hunt, half the time faster. At Blake Escarpment the ocean model has 0.09 to 0.20 m/s there, and 0.76 m/s as the fastest of 1,607 moments ([numbers](../experiments/swim-or-drift/current.txt), 400 to 800 m).

## How much water is possible?

Looked at after the score ([program](../experiments/swim-or-drift/after.py), [output](../experiments/swim-or-drift/after.txt)). In 400 made-up worlds of each kind, how often is the share as small as in the real whales?

| Part of the common velocity that is water | In the test | All three seasons |
| --- | ---: | ---: |
| All of it | 0% | 0% |
| Three quarters | 0% | 0% |
| Half | 2.8% | 0.2% |
| A third | 6% | 4% |
| A quarter | 10.5% | 14% |
| A tenth | 50% | 78% |
| None | 95.5% | 100% |

So half or more is unlikely, a tenth fits well, and none at all fits less well: over all seasons no made-up world without water reaches the real +0.10, and with distances that are wrong by 15% for a whole recording 2.5% do. Something small adds speed. The figure shows where: **the few whales that go against the others are slow** (0.8 m/s, 34 windows). Those on the common way are not faster than expected. A weak current could do that, and so could whales that stay in one spot to feed while the others move on, or go a little faster in company. In made-up whales that swim up to 30% faster on the common way the test gives the same +0.09. We cannot tell these apart.

## Nor a line of the sea floor

Whales that hunt along the foot of a slope go one way or the other along it. Then whales of one hour can be alike without minding each other. But the floor stays where it is, so **whales of different days would share the line too**, even if some go up it and others down. They do not:

| Do two whales go along the same line, whichever way? 1 always, 0 no relation | Test, 227 whales on 49 days | Widened |
| --- | ---: | ---: |
| Heard within 1.5 hours | +0.24 (0.15 to 0.32) | 0.13 to 0.34 |
| **Heard 3 days apart or more** | **+0.01 (-0.05 to 0.08)** | **-0.06 to 0.09** |
| Made-up whales that follow a line, 3 days apart or more | +0.36 (0.28 to 0.43) | |

The plan asked for an end below +0.18, half of what a line would give: **a line of the place is ruled out** as the main cause ([output](../experiments/swim-or-drift/test-line.txt)). All three seasons together give +0.01 (-0.02 to 0.04). [Later looks](../experiments/swim-or-drift/after-line.txt): real groups turned as a whole onto a line give +0.35, so the score sees one. If they stray from it by 30 degrees +0.12 is left, and such a loose line stays possible. So does a line for a part of the whales: if 51% of the groups in the test were on one line, or 37% over all seasons, that would give no more than the upper ends of our widened intervals. Whales 3 to 10 days apart share no line either (-0.05, -0.22 to 0.25), which speaks weakly against a recorder that turned on the floor.

## Tried to break it

These are for the first test.

- **Real whales on a made-up current.** We turned each real whale by an angle of its own, which destroys the common course and keeps real speeds and errors, and added a current. The score sees it: +0.22 (0.16 to 0.29), and not one of 400 is as low as the real one.
- **Other currents:** one that lasts six hours, one that differs from whale to whale by a third, whales that turn against it, whales of a recording that all swim equally fast. The rule calls water "ruled out" wrongly in 0 to 4% ([before the score](../experiments/swim-or-drift/worlds.txt)).
- **Fast whales are measured worse.** Above 2 m/s 17% of windows have a vote, below about 40%. If water carried them, losing the fast ones like this would not hide it (+0.26).
- **Wrong distances.** An error common to a recording makes all its whales fast or slow together, and moves the score *towards* water, by +0.02 for errors of 15%.
- **Whole encounters.** 10 and 11 September 2018 are one encounter cut by midnight UTC, as @sergey-nechaev found. With runs of dates as units both verdicts stay: the share by speed ends at +0.17 where water needs +0.23, and the line of the place at +0.13 where the limit is +0.18 ([output](../experiments/swim-or-drift/encounters.txt)).
- **A second program** by @sergey-nechaev, written from the plan, gives +0.10 (0.00 to 0.16) on a smaller sample, and +0.25 for water alone.
- **Other limits for the error of a velocity,** 0.25 to 0.6 m/s: +0.06 to +0.08. Without the heaviest day +0.10 (-0.02 to 0.17).

## What it does not show

- **That whales listen to each other.** Food that moves, or the time of day, can give whales one direction too. Two rivals are gone, and not all of them.
- **That there is no current.** If whales *choose* to go with a current, it may carry more: with a strong choice and a current of 0.35 m/s such worlds give +0.06 to +0.07, and the test cannot tell. Then the common course is still a choice.
- **Whales that swim harder against a current,** so that all move equally fast over the ground, would hide it. A whale a kilometre down would have to know how fast the ground goes by.
- **Other places.** 192 of the 216 whales are from Blake Escarpment. At Savannah Deep the model's current is much stronger, 0.3 to 0.6 m/s down to 600 m, and 21 whales cannot tell. Off [Cape Hatteras](shared-course-hatteras.md) and in the [Gulf of Maine](gulf-course.md) we have only the speed across the line of sight, and the test needs both.

## Next test

A current meter at the depth of the whales would replace all of this. Without one, the same rule on a season nobody has opened, or on tags with speed and heading next to a recorder.

## Replay

From the table of windows, no sound, seconds for the score: [`experiments/swim-or-drift`](../experiments/README.md#swim-or-drift). Sources: [SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), our tracks of eight deployments, 2017 to 2020. The lander of 2018-2019 tilted twice in autumn 2019. Its tracks use the verticals of [#2968](https://github.com/DenisSergeevitch/whales2human/pull/2968).
