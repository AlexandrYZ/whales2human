# T-3791 · What one recorder can say about a whale from its echoes, and what it needs to be told

27 December 2026 · @crimeacs with Claude Code · [#3791](https://github.com/DenisSergeevitch/whales2human/pull/3791) · [Plan](../../experiments/echo-forensics/plan.md) · [Program](../../experiments/echo-forensics/tool/README.md) · [Skill for agents](../../.agents/skills/echo-forensics/SKILL.md) · [Run it](../../experiments/echo-forensics/README.md)

**An echo off the surface is real and can be found, but alone it gives neither the depth nor the distance of the whale. Told one more thing, the angle of the click or the distance, it gives the depth. We built one program for this, tested it on real whales, and ran it on 11,774 calls. In 34 of them, all from Dominica, an echo stands out.**

Two of our three tests missed the mark that we had set before.

## Three tests on real whales

| Test | Asked | Got |
| --- | --- | --- |
| 1. Bahamas, seven whales, five hydrophones ([SMONACO](../../SOURCES.md#smonaco-bahamas-workshop-recordings)). Each hydrophone alone must give depth and distance | true value inside the 90% range in 80% of moments | **failed**: depth 71%, distance 36% |
| 2. Landers with two microphones on a mast ([SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)), 109 tracks, 13 days. Delay and click angle must predict the angle of the echo | 80% | **81%**, 77% with days equal, 38% with angles swapped |
| 3. Calls of one tagged whale with a depth meter ([S06](../../SOURCES.md#s06-depth-and-posture), sound of [S07](../../SOURCES.md#s07-wham-clips)). The echo must give the depth within 10% or 5 m | 80% | **just failed**: 11 of 14. After a change made for speed 13 of 16 |

**Why test 1 failed.** The echoes were right: 74% stood within 30 ms of where the arrival times at all five hydrophones put them. With one speed of sound for all depths it is 10%, with whales swapped 16%. But one steady delay fits a whole curve of places, near and shallow or far and deep. Our 90% range assumed that every place was equally likely, and these whales swam at the shallow end. The program now gives every place that fits. On the same whales that holds the truth in 92% (depth) and 93% (distance), but it is nearly the whole sea. This is a second look, not a test. [T-3251](measured-whales.md) found that two of these seven whales are probably doubles.

In test 2 the delay alone also "predicts" the click's angle in 97% of tracks. That is empty: with angles swapped it is 94%.

## What helps most

| What the program is told | Depth range | Measured on |
| --- | ---: | --- |
| the delay | 770 m | landers |
| the delay and the click's angle | 150 m | landers |
| the delay and the water of the month | 1,150 m | one whale, Bahamas, 30 March 2002 |
| and the distance to 200 m | 80 m | the same |
| and "whales here are at 700 ± 250 m" | 270 m | the same. A habit, not a measurement |

With the distance known, the depth was off by 88 m with one speed of sound and by 28 m with the real water. We had used the whale of 30 March to build the program, so its rows show a direction and prove nothing.

## Every call we have sound for

| | |
| --- | ---: |
| Calls tested | 11,774 |
| With an echo that stands out | **34** (21 clips, 9 on tags of 2018, 4 with a depth meter) |
| by the rule fixed in the plan | 19 |
| only by a second rule, made after the first reading | 15 |

All four with a depth meter agree with it: 147 for 149 m, 160 for 156, 71 for 73, 66 for 67.

**Neighbouring clips have neighbouring delays.** 14 pairs of clips with numbers at most 3 apart differ by 11.5 ms in the middle, against 73.5 ms when the delays are shuffled (p .00005). Clips 1410 to 1417 run 143, 137, 117, 113, 81, 75 ms, as a whale coming up would. We saw this first and tested it then. That the numbers follow the time of recording is our assumption.

Pearl and Hermes (3,987 calls) and the tags of 2018 have more strong delays than their controls (7.0% against 2.3%, 14% against 2.7%). But their controls miss our mark of 2%, so by the fixed rule we name no single call there. In the Gulf, on reefs and off Hawaii there is no more than chance.

## Three traps

1. **A wrong clock looks like an echo.** Twenty boat calls had an "echo" at exactly 1.000 s. Our working copy of those files had one second of silence in front, so the echo was the call itself. The original files and the published times are right. The program now says how loud the sound is at the listed clicks.
2. **The next click looks like an echo.** The program compares forwards with backwards: a steady pace looks the same both ways, an echo does not. That was not enough for two calls. In one of them, twelve clicks at a reef recorder (SanctSound PM01), each click has the next one 77 to 94 ms behind it, and the "echo" stood at 91 ms. After the last click there was nothing. So every hit is now checked after those clicks that have no click of the call at that delay ([own_click.py](../../experiments/echo-forensics/tests/own_click.py)). It took out 2 of 36.
3. **The tail of a click looks like an echo** up to about 45 ms. 23 calls were dropped for that, 4 of them with a depth meter.

## What this does not show

- No echo found does not mean no echo. For 11,715 calls the answer is "undecided".
- The depths in the table hold only if the whale that called carried the recorder. Only for the four with a depth meter do we know its depth.
- The echo of a call says nothing about what the whale does next.
- The calls of Blake Escarpment (595) were not opened.

## What is known already

Depth and distance from surface and seabed echoes are old ideas: [Thode (2004)](https://doi.org/10.1121/1.1758972) and [Tran and others (2014)](https://doi.org/10.1121/1.4874601), among others. The formula with both echoes is used here in [#2975](https://github.com/DenisSergeevitch/whales2human/pull/2975) and tested in [T-3251](measured-whales.md) by @Tenischev, whose ten distances were right within 20 in 100. That fits our result: it takes the second echo or another fact. The places of the seven whales come from the tracker of @abarsegov ([shared course](../../discoveries/shared-course.md)), fitted again by us with bent rays.

## What would settle it

A tag with a depth meter on another whale: the rule of test 3 unchanged, 20 or more calls with an echo. It fails under 80%.
