# At Blake Escarpment the common way of hunting whales is not mainly a habit of the place, the hour or the tide

Sperm whales that hunt at one time at Blake Escarpment [tend to swim the same way](shared-course.md). The plainest rival was a habit: perhaps whales there always go that way at that hour, because of the light, a tide or the lie of the ground. Then no whale would have to mind another. [An earlier check](accepted-again.md#is-it-only-the-hour) by @solucas1 could not rule it out, and neither could [ours elsewhere](../experiments/place-hour/README.md).

**It is ruled out there as the main cause.** Whales of *other years* at the same hour of the day do not go the way of these whales: **0.00 (−0.03 to 0.04) m²/s², where two whales of one recording give +0.23.** The same holds at the same phase of the tides. The common way lasts for some hours, and then the whales have another one.

What made this possible is north. The recorders have no compass, so whales could only be compared within one deployment. @lemonleks found north for them [from passing ships](https://github.com/DenisSergeevitch/whales2human/pull/3158). So three years can be laid on one compass.

T-3007 · owner @abarsegov, with a Claude Code agent ([#3007](https://github.com/DenisSergeevitch/whales2human/pull/3007)). [Plan](../experiments/place-hour/plan-years.md) public as `393687f95e0`, scored once within a minute, so the order rests on our own time stamps. The recordings are known. Whales of different years had not been compared.

![Velocity in common: +0.23 for two whales of one recording, +0.21 up to half an hour apart, +0.15 at 0.5 to 1.5 hours, +0.05 at 1.5 to 4 hours, -0.03 at 4 to 12 hours. Whales of another year at the same hour, the same half-day tide or the same daily tide: 0.00 each.](../experiments/place-hour/way-of-the-place.png)

## Result

1,876 whales in 821 recordings, 77 encounters, November 2017 to 2020. The number is the mean product of two velocities, per axis. 0 is no relation. Whole encounters are drawn, and intervals are widened for few and unequal ones ([rule of #2716](https://github.com/DenisSergeevitch/whales2human/pull/2716)).

| Planned | Value | Widened 95% |
| --- | ---: | ---: |
| Two whales of one recording | +0.232 | 0.144 to 0.316 |
| **Whales of another year, within an hour of the same time of day** | **+0.004** | **−0.026 to 0.037** |
| Difference | +0.228 | 0.141 to 0.312 |
| By the rule of the plan | **not the main cause** | |

So a habit could make at most 16% of the common velocity. Because this is a square, that is up to 40% of the common speed. In [made-up whales](../experiments/place-hour/worlds-years.txt) a habit that makes half of the common way is found in 98% of 200 worlds, one that makes a quarter in 60%.

| Beside it, without a vote ([planned looks](../experiments/place-hour/score-years.txt), [looks after the score](../experiments/place-hour/after-years.txt)) | Value | Widened 95% |
| --- | ---: | ---: |
| Same hour, same year, 3 to 30 days away | −0.030 | −0.121 to 0.079 |
| Any hour, another year | +0.001 | −0.007 to 0.012 |
| Same phase of the main tide (12.42 h), another year | −0.003 | −0.024 to 0.018 |
| **Same phase of the daily tide (23.93 h), another year** | −0.001 | −0.038 to 0.032 |
| Same phase of the other daily tide (25.82 h), another year | +0.010 | −0.034 to 0.049 |
| Same days of spring and neap tide, another year | +0.007 | −0.021 to 0.040 |

The daily tides were [left open](../theories/failed/tide-carries-whales.md) by our earlier test. Now they can make at most about a fifth.

## How we tried to break it

- **Would the measure see a common way?** Yes. Recordings of one stay, up to half an hour apart, give +0.21 (0.15 to 0.29) by the same program. At 0.5 to 1.5 hours it is +0.15 (0.10 to 0.21), at 1.5 to 4 hours +0.05 (0.00 to 0.10), later nothing. These can be the same whales heard again.
- **Is north wrong?** We turned each recorder by itself until the years agreed best, also with the arrays taken as mirror images. Even then whales of other years give only +0.02.
- **Other tracks.** From the [tables of #2986](../tools/whale-minutes.md), made by another author with another program, and with a simpler rule: +0.19 (0.12 to 0.23) in one recording, +0.006 (−0.012 to 0.030) at the same hour of another year, 0.00 for both tides ([output](../experiments/place-hour/recount-years.txt)).
- **Other choices:** half an hour, two or three hours around the time of day, only recordings with two whales or more, direction without speed, dates within 45 days round the year, without the heaviest encounter, two years at a time. All between −0.003 and +0.018, and all intervals include 0.
- **A usual way of a year** is not seen either. The mean velocity of each year is within 0.1 m/s of nothing, with intervals of about 0.2 to 0.3 m/s to each side.

## What is left

Something that changes within hours and is common to whales kilometres apart: food that moves, a way agreed on before the dive, or whales that mind each other. [Water alone and a fixed line of the sea floor](https://github.com/DenisSergeevitch/whales2human/pull/3173) and [a recorder that turns](https://github.com/DenisSergeevitch/whales2human/pull/3166) were looked at too and do not make it.

## What it does not show

- **That whales listen to each other.** One rival is gone, others stay.
- **Another place.** At [24 recorders elsewhere](../experiments/place-hour/README.md) the question stays undecided, and inside the Gulf of Maine one side result speaks for a habit.
- **A habit that lasts for a few days.** One of some weeks would show in the row "same year, 3 to 30 days", but that row allows up to a third.
- Tides inside the ocean that lose their phase within days would escape as well.

## Next test

The same comparison at Cape Hatteras, where four deployments have a north, once there are enough encounters with two whales. And a partner that changes its way while the other is at the surface: that would part an old agreement from listening.

## Replay

From tables, no sound, five minutes: [commands](../experiments/README.md#whales-of-other-years-at-the-same-hour). Sources: [SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), our tracks of four deployments. North from [#3158](https://github.com/DenisSergeevitch/whales2human/pull/3158), ship positions from Marine Cadastre (NOAA, BOEM). The lander of 2018-2019 fell over on 3 October 2019. Later recordings are left out.
