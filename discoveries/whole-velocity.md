# Neighbours foretell how fast a hunting whale comes nearer or goes away

The clicks of its neighbours [foretell a little of where a hunting sperm whale goes](group-keeps-course.md) in the next two minutes. All we had for that was half of the movement: the speed *across* the line of sight, from the change of bearing. The other half, the speed *away from the recorder*, comes from the delay of the echo off the surface, a different measurement. Nobody had scored it.

**It goes along too.** Where the neighbours go now foretells whether a whale comes nearer or goes away in the next two minutes, beyond its own past, beyond the whales heard there up to 1.5 hours before, and beyond any fault that moves all whales alike as seen from the recorder. **The planned test passed by the letter, with days as its units. With whole encounters as units it does not,** as @sergey-nechaev [found](https://github.com/DenisSergeevitch/whales2human/pull/3166#issuecomment-8082752958): 9 to 11 September 2018 are one encounter, and it carries half of the weight. All seasons together stay above 0 either way.

T-3166 · owner @abarsegov, with a Claude Code agent ([#3166](https://github.com/DenisSergeevitch/whales2human/pull/3166)). [Plan](../experiments/whole-velocity/plan.md) public as `848bc66e198`, scored once minutes later, so the order rests on our own time stamps. The recordings are known. In the seasons of the test this speed had never been set beside another whale's. @sergey-nechaev, with Claude Code, [checked the score](https://github.com/DenisSergeevitch/whales2human/pull/3166#issuecomment-8082752958).

![Left: the more the neighbours' movement adds to the forecast, the more the whale did move that way, while whales of other days hardly foretell it. Right: the slope is +1.00 in 2017-2018, +0.31 in 2019-2020, +0.79 in the planned test and +0.43 without its two heaviest days.](../experiments/whole-velocity/whole-velocity.png)

## Result

The slope says how much of what the neighbours add to the forecast comes true: 0 nothing, 1 all of it. Brackets are 95% from whole days drawn again. "Widened" allows for few and unequal days ([rule of #2716](https://github.com/DenisSergeevitch/whales2human/pull/2716)).

| Speed away from the recorder, next two minutes | Slope | Widened | Cases, days |
| --- | ---: | ---: | ---: |
| **The planned test:** 2017-2018 and 2019-2020 at Blake Escarpment, four deployments at Savannah Deep and Wilmington | **+0.79 (0.30 to 1.01)** | **0.01 to 1.15** | 1,121 on 43 |
| **Second condition:** without [days of other animals](../experiments/which-animal/README.md#which-days) | **+0.77 (0.27 to 1.00)** | **0.01 to 1.12** | 1,092 on 37 |
| By the rule of the plan, days as units | **HOLDS** | | |
| [Whole encounters as units](#days-are-not-the-right-units), after the score | +0.79 (0.22 to 1.02) | **−0.23 to 1.21** | 1,121 in 32 |
| 2017-2018 alone | +1.00 (0.48 to 1.18) | 0.03 to 1.34 | 537 on 18 |
| 2019-2020 alone | +0.31 (−0.14 to 0.81) | −0.47 to 1.18 | 547 on 18 |
| 2018-2019, used for choosing the method | +0.62 (0.22 to 0.99) | 0.07 to 1.12 | 762 on 28 |

[All output](../experiments/whole-velocity/test.txt). Savannah Deep and Wilmington have 37 cases and say nothing alone.

**As a forecast it is small.** Beside the whale's own past, the older whales and the usual velocity of the place, neighbours take away 3.9% (1.2 to 6.2) of the squared error of this speed, and 2.4% (1.0 to 4.5) of that of the whole velocity.

## Days are not the right units

*Found by @sergey-nechaev on [#3166](https://github.com/DenisSergeevitch/whales2human/pull/3166#issuecomment-8082752958) and repeated with a [program of our own](../experiments/whole-velocity/encounters.py) ([output](../experiments/whole-velocity/encounters.txt)), 26 December 2026.*

Days are cut at midnight UTC, and in September 2018 that is the middle of a busy spell. Whales heard at 23:50 and at 00:10 are no two independent cases. The project's advice is to [draw runs of dates](../experiments/days-in-a-row/README.md#what-to-use) too.

| Speed away from the recorder, widened intervals | Units | Largest | The test, slope +0.79 | Without days of other animals, +0.77 | By our rule |
| --- | ---: | ---: | ---: | ---: | --- |
| Days, as planned | 43 | 29% | 0.01 to 1.15 | 0.01 to 1.12 | holds |
| A new encounter after 6 hours without a tracked whale | 41 | 43% | 0.07 to 1.09 | −0.05 to 1.11 | leans on days of other animals |
| After 24 hours | 37 | 51% | −0.09 to 1.12 | −0.20 to 1.12 | **not shown** |
| Runs of dates at most two apart | 32 | 51% | −0.23 to 1.21 | −0.32 to 1.21 | **not shown** |

**So the planned test alone does not show it.** What stays, with runs of dates as units: all seasons together, a summary and no test, +0.72 (widened 0.15 to 1.04), and +0.54 (0.16 to 0.78) without the largest encounter. The whole velocity in the test +0.47 (0.27 to 0.55), but half of that was known to work before.

## How safe is it?

Looked at after the score ([program](../experiments/whole-velocity/after.py), [output](../experiments/whole-velocity/after.txt)).

- **The lower end is near 0.** Widened with nine other sets of random numbers it lies between +0.04 and +0.09, so the first condition is met every time. **The second is at the edge:** −0.01 to +0.01, above 0 in five of nine.
- **10 and 11 September 2018 carry 51% of the weight,** and they are one encounter. Without them +0.43 (0.10 to 0.75) is left, and widened it reaches 0 (−0.06 to 0.91).
- **All 71 days of all seasons together** give +0.68 (0.41 to 0.87), widened 0.32 to 0.93, with weights from all other days (+0.72 with those of 2018-2019), and +0.56 (0.28 to 0.82), widened 0.20 to 0.90, without these two days. This is a summary and no test, because the method was chosen on 28 of these days.
- **Whales of other days in the place of the neighbours** should foretell nothing. They give +0.20 in the test and +0.01 in 2018-2019. Neighbours less such strangers: +0.58 (0.14 to 0.81).
- **Is it the usual velocity of a season?** The strangers hint at that. With this velocity in the base, and weights from the other days of the test, the neighbours keep +0.63 (0.32 to 0.87), as much as without it. With weights from 2018-2019, as in the plan, the slope becomes +1.77, more than can come true. The usual velocity of one season does not count alike in another, so we do not use that number.

## What else could make it

| Rival | What we did | What came out |
| --- | --- | --- |
| **A fault of the instrument** makes all whales seem to come nearer or go away together | In the base of the planned test. Made-up whales with such a fault pass in 1% of 200 worlds | Beside the neighbours' velocity over the ground it adds nothing, −0.15 (−0.32 to 0.38) |
| **A shared fault of the echoes** | Neighbours from their bearings alone, without one echo of theirs | +0.59 (0.16 to 0.82), widened −0.12 to 0.97 |
| **One whale counted twice** | Neighbours at least 12 degrees away and heard at the same time. Then 30 and 60 degrees | +0.63 (0.13 to 0.81) and +0.67 (0.18 to 0.86) |
| **A window that knows a few seconds of the next,** because bearings and delays are smoothed | Two minutes left out between forecast and movement | +0.58 (−0.08 to 0.89), 584 cases, not sure |
| **Water that carries them all** | Two models of the ocean give different currents for the same day here | **Open** here. The speeds of the same whales, looked at later, [rule out that water alone does it](https://github.com/DenisSergeevitch/whales2human/pull/3173) |

## Could the recorder turn?

*Asked by @SeiOkami in [#3195](https://github.com/DenisSergeevitch/whales2human/pull/3195). Looked at on 26 December 2026, after all scores, on seasons that we knew.*

A recorder that turns shifts all bearings alike, and whales on one side of it seem to swim the same way. It cannot change a distance. So we compared whales in the same two minutes, at least 15 degrees apart, by their speeds away from the recorder alone.

| Blake Escarpment, all seasons, 3,045 pairs in 40 encounters | Value | Widened |
| --- | ---: | ---: |
| **Velocity in common, from the speeds away from the recorder alone,** m²/s² per axis | **+0.35 (0.20 to 0.49)** | **0.12 to 0.56** |
| The same without the largest encounter | +0.29 (0.15 to 0.44) | 0.09 to 0.51 |
| From the speeds across alone | +0.27 (0.16 to 0.37) | 0.12 to 0.41 |
| Turning in common beside that velocity, (mrad/s)² | −0.010 (−0.019 to −0.002) | −0.023 to 0.001 |

**So a turning recorder alone does not make the common way at Blake Escarpment, and we see no turning.** For whales on one side it would have to turn by about 0.13 mrad/s, 27 degrees in an hour, which is +0.017 in the last row. We put this into made-up whales at the real places. The first row then passes in 3% of 200 worlds, and with a common velocity in all of them.

- **2019-2020 alone leaves it open,** +0.10 (−0.13 to 0.30). That is the season on which #3195 rests, and it could not tell the two apart either. 2018-2019 alone gives +0.49 (0.24 to 0.60), widened 0.02 to 0.70.
- **A recorder that tilts is another matter.** That would change the distances too. It would have to tilt by about 2 degrees a minute ([#2725](accepted-again.md#two-sentences-we-correct)).
- It says nothing about other places, or about why the whales go one way.

[Program](../experiments/whole-velocity/turning.py), [output](../experiments/whole-velocity/turning.txt).

## What it does not show

- **That whales attend to each other.** We made whales that share a velocity which changes over an hour or so, and else ignore each other. Their neighbours foretell as much, +0.61. A neighbour is a fresh sample of what the whales there are doing.
- **That the present of the neighbours counts for more than the past hour of the group.** With one velocity from older whales and neighbours in the base +0.46 (−0.21 to 0.77) is left. Whales that ignore each other give +0.55 there.
- **Another place.** 1,084 of the 1,121 cases come from Blake Escarpment.

## Next test

A season nobody has opened, or a second recorder that places whales, with the rule as it stands, but with whole encounters as units. In made worlds this test finds an effect of this size in 96% of 200 trials, and one from whales with a third as much in common in 55%.

## Replay

From the table of windows, no sound, two minutes: [`experiments/whole-velocity`](../experiments/README.md#whole-velocity). Sources: [SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), tracks of eight deployments, 2017 to 2020. The lander of 2018-2019 tilted twice in autumn 2019. Its tracks use the verticals of [#2968](https://github.com/DenisSergeevitch/whales2human/pull/2968).
