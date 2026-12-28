# Plan: how much of it would pointing alone make?

*Written on 28 December 2026, after the [count](plan.md) and before this one, by an agent (Claude Code).*

**The question.** At the recorders a whale is 1.5 dB softer for half the time between its clicks. A whale that always clicks alike, but points elsewhere when it is fast, would be heard softer too. How much would that make, with the way in which real whales point?

**The data.** 23 tags off Dominica have both the time of every click ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Tiago A. Marques and the tag teams) and ten times a second where the whale points ([S06](../../SOURCES.md#s06-depth-and-posture), Jacobs and others 2024, read with [tools/s06.py](../../tools/s06.md) and its repair of the posture). The clocks of the two agree within a second, by the depths in both. Left out: `sw16_115b` (posture wrong), `sw16_134a` (depths do not agree), `sw16_115a` and `sw16_133b` (no clicks). Beside it seven males off Norway with a heading of their own ([S299R](../../SOURCES.md#s299r-regular-search-trains), Isojunno and others 2021), where one row is a whole train of clicks.

**The count.** Every click is as loud as every other one. Its level toward a far recorder at the horizon comes from the angle between that side and the axis of the body, with the beam of a round piston 0.77 m wide between 2 and 7.6 kHz. That width gives the directivity of 26.7 dB at 13 kHz that [Zimmer and others 2005](https://doi.org/10.1121/1.1828501) report. To all sides 24 dB less goes out. Recorders stand on 36 sides, each 20 times at 1 to 10 km drawn by area. The tracks are pieces of seven minutes, one after the other. They are cut into half minutes, chosen and counted by the rules of [plan.md](plan.md#after-the-count) (five steady intervals, 50 to 110% of the clicks, five half minutes or more, a straight line in time taken off both). Of all tracks and recorders the loudest 28% count, because that is the share that reaches 20 dB at the 18 recorders. The number is dB for twice the time between clicks, all together. Its 95% range comes from drawing tags anew.

| Answer | If |
| --- | --- |
| Pointing alone makes less than half of our 1.54 dB | the whole range is under 0.77 dB |
| Pointing alone can make half of it or more | the whole range is over 0.77 dB |
| Cannot tell | anything else |

**Beside it:** sources 0.6 and 1.0 m wide, 15 and 30 dB less to all sides, a beam 10 degrees above and below the axis of the body, and the males off Norway.

**What was seen before:** the number of tracks (804 and 507), and made-up whales ([pointing.py](pointing.py) `made`). That pitch hardly goes with pace off Norway is known ([T-2979](../../theories/failed/s299r-rc-pitch-vs-click-pace.md)). With pace and pointing of these tags together we have looked at nothing.

**What it cannot tell.** These are females and young off Dominica and a few males off Norway, not the whales at our recorders. The beam itself may change its shape. And where the tag says that the body points, the beam need not go.

## After the count

*Counted once, on 28 December 2026 at 04:45:37 UTC, from commit `ba6fbba2da` ([output](pointing.txt)). The text above is as it was then.*

**Cannot tell: +0.3 dB (-0.3 to +0.9),** 804 tracks of 23 tags. The other widths and floors of the beam give 0.2 to 0.4. It hangs on where the beam goes: 10 degrees above the axis of the body it is +1.2 (0.6 to 1.7), 10 degrees below -0.8 (-1.4 to -0.2). The males off Norway: +1.0 (-0.1 to +2.6).

**The width in this plan was our own reckoning, not theirs.** We could open only the summary of [Zimmer and others 2005](https://www.marinebioacoustics.com/files/2005/Zimmer_et_al_2005c.pdf#page=9) then. In the paper the piston has a radius of 0.55 m, so it is 1.1 m wide, at 13 kHz. And the main axis is "aligned forward near an azimuth of 0° and an elevation of 0° with respect to the whale's body". With that width and no tilt, counted after we had seen the answer: **+0.35 dB (0.0 to 0.7) off Dominica,** which would be "less than half", and +0.5 (-0.2 to +1.5) for the males off Norway.
