# Plan: the depth forecast of T-2097 with whales that are surely two, judged by the ends of their tracks

Written 27 December 2026, 08:05 UTC, before any depth was compared under the new rule. Owner @abarsegov, with a Claude Code agent.

## Why

[The depth forecast by a stricter rule](../../discoveries/shared-hour.md#the-depth-forecast-again-by-a-stricter-rule) is ours. It says that the depth of a hunting whale foretells how deep a *different* whale hunts up to 45 minutes later. Different meant: more than 2.5 m/s times the silence between the two tracks and 300 m apart. **@weals-theater showed in [#3784](https://github.com/DenisSergeevitch/whales2human/pull/3784) that this rule is wrong.** The silence runs from the last click of one track to the first of the other, but the places are middles of whole tracks. A whale has time to swim while it clicks. Without the places at the ends they could only ask for a bound that is safe for any path. It keeps 1,206 of 3,081 pairs, and the forecast falls from 12.4% to 1.7% (-7.6 to 18.8). They name what is missing: the places at both ends. We have the tracks.

## What was seen before

All of it is a second look at spent recordings, so **exploratory at best and no new evidence of independence**. Known: the first score (+0.29, forecast 12%), every number of #3784, and now the [counts](count.txt) under the new rule. Not known: any depth compared under it.

## Rule for two whales

- Place at an end: median of the clicks with an echo in the first (last) 40 s in which such clicks came, at least five ([`ends.py`](ends.py)). The seven published columns come out the same for all 4,399 whales.
- **Different:** the end of the earlier track and the start of the later one are farther apart than 2.504 m/s times the time from the first click used at the one to the last click used at the other, one second added, and 300 m. Silence 60 s to 45 minutes, as before.
- Test seasons: 2,717 pairs, 582 later whales on 46 days. Of the 3,081 published pairs 2,563 pass and **518 could have been one whale**.

## Score, once

As first planned in [`ahead.py`](../depth-ahead/ahead.py), depths freed of distance and bearing recorder by recorder (as in [own-recorder](../own-recorder/README.md)), 4,000 draws of days:

1. likeness of the earlier and the later depth
2. the same without 10 and 11 September 2018
3. the same less the usual course of the day and strangers at the spot
4. squared error saved on the later whales by one multiple of the mean of the earlier ones, learned on the two development seasons under the same rule

**Stands:** the lower end of all four is above 0. **Not shown for surely different whales:** any of them is not. Then the page on main says so at its first mention of the forecast, whatever the other three are.

Without a vote: the published rule, the 518 pairs within reach, the simple bound of #3784, each also on the same later whales. Spare way of 0, 150, 600 and 1,000 m. Three spans of waiting.

## What it can and cannot tell

- [Drawn anew](power.txt) with a likeness as strong as first found (0.62 side by side, fading) all four hold in 68%, with 0.35 in 18%, with none in 0 of 200. So "not shown" would not mean "absent".
- 46 days are worth 3.9 equal ones, because two days in September 2018 hold most of the whales. Intervals from so few are too narrow. They are given as in the first plan and not better.
- A track that jumps from one whale to another, or a place more than 300 m wrong, can still pass.
- Likeness of depth is a shared situation. Nothing here shows that a whale listens.
