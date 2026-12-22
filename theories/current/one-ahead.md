# T-NEW · In one pair of companions, what one whale had just done foretold a little of the other's next hour

**It helps, by very little.** A forecast that knew a whale's own last twelve hours got better when it was also told what the companion had done in the last hour. The error fell by **0.8%** (945 forecasts, p = .002). The companion's news counts with a weight of 0.19.
**It is one pair in one sea.** In the Gulf of California the same idea [did not help](https://github.com/Danikanik/whales2human/blob/research/companion-course/theories/failed/companion-course.md) (-1.1%, p = .90, 22 whales).
**It does not show that one whale answers the other.** Two whales on a common course are two measurements of that course. The second one helps even if neither attends to the other.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, public before the score](../../experiments/one-ahead/plan.md) · [output](../../experiments/one-ahead/output.txt) · [replay](../../experiments/README.md#one-ahead)

## Why this pair

Two whales of the Gulf of Mexico stayed within 5 km of each other for weeks and [changed course in the same hour](https://github.com/Danikanik/whales2human/blob/research/shared-turn-again/theories/current/shared-turn-again.md) (+0.71). One hour apart they still agreed at +0.36. But those positions lay on straight lines between fixes, and such a line is drawn with a fix from the future. Here every number in the forecast comes from a fix that already existed.

## The test

[S-GOM](../../SOURCES.md#s-gom-gulf-of-mexico-gps-tracks), Irvine et al. 2020, CC0. Known at each fix: the whale's own movement over the last 1, 3, 6 and 12 hours. Added: the part of the companion's last hour that the own past does not hold. Five stretches of time, each forecast with weights from the other four. Chance: the companion's news turned by a random angle for each six hours.

| Forecast | Error removed | By chance, 95% up to | p | Forecasts |
| --- | ---: | ---: | ---: | ---: |
| **Both whales, next hour (decides)** | **+0.8%** | +0.3% | **.002** | 945 |
| 00843 from 00840 | -0.2% | +0.5% | .35 | 470 |
| 00840 from 00843 | +1.1% | +0.5% | .009 | 475 |
| Half an hour ahead | +1.5% | +0.9% | .011 | 338 |
| 3 hours ahead | +0.8% | +0.3% | .003 | 984 |
| Companion's fix at most 15 minutes old | +1.4% | +0.5% | .005 | 514 |
| At least 4 satellites | +1.3% | +0.2% | .001 | 1,219 |
| At least 6 satellites | -0.3% | +0.5% | .62 | 471 |

The test finds a weight of 0.2 in 93% of made-up seas. With six satellites half of the forecasts are gone, so that row says little.

## Is one of them ahead?

**We cannot tell.** The planned program gains for 00840 only. A second program, with other days held out and the companion moved in time as chance, confirms the gain for both together (+0.7%, p = .013). But for the single whales it points the other way: 00843 +0.7% (p = .011), 00840 -1.9%. The weights are alike in both directions and both programs, +0.13 to +0.19. That is what a common course gives, not a leader.

## What this means for the question of the project

- It is a yes of the size of one percent. Nearly all of what companions share happens within the hour, not after it.
- **Any test of a sound in movement has to know the companion's movement too.** A coda that comes while the companion turns would otherwise earn this gain.

## Limits

- One pair, July and August 2013. No other pair of this archive was near for long, and the other sea says no.
- We chose the question after seeing the agreement one hour apart on the same tracks. The plan says so.
- No sound and no depth.
- Both programs were written by the same agent.
