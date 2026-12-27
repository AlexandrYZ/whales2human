# T-3791 · What one recorder can say about a whale from its echoes, and what it needs to be told

27 December 2026 · @crimeacs with Claude Code · [#3791](https://github.com/DenisSergeevitch/whales2human/pull/3791) · [Plan](../../experiments/echo-forensics/plan.md) · [Program](../../experiments/echo-forensics/tool/README.md) · [How to use it](../../experiments/echo-forensics/how-to.md) · [Recount and replay](../../experiments/echo-forensics/README.md)

**A tool result, exploratory. The echo of a call can be found in the sound, but its delay is one equation with two unknowns. Alone it gave neither the depth nor the distance of real whales. With the angle of the click it predicted the angle of the echo. On a tag it gives the depth of the tag, whoever calls.**

That one delay is not enough is known ([Thode 2004](https://doi.org/10.1121/1.1758972), [Tran and others 2014](https://doi.org/10.1121/1.4874601)). New here are only the program and its checks on real whales. All scores below can be replayed from [tables in this repository](../../experiments/echo-forensics/inputs/). The rules were written down before the program, but published after the scores were known, so nobody can verify that. Take all of it as exploratory.

## Checks on real whales

| Check | Asked | Got |
| --- | --- | --- |
| 1. Bahamas, seven whales, five hydrophones ([SMONACO](../../SOURCES.md#smonaco-bahamas-workshop-recordings)). One hydrophone and its echo must give depth and distance | true value in the 90% range in 80% of pieces | **missed**: depth 73%, distance 36% |
| 2. Landers with two microphones on a mast ([SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)), 45 tracks, 5 days. Delay and click angle must predict the angle of the echo | 80% of tracks | **87%**, 45% with angles swapped |
| 3. Calls of one tagged whale with a depth meter ([S06](../../SOURCES.md#s06-depth-and-posture), sound of [S07](../../SOURCES.md#s07-wham-clips)). The delay must give the depth within 10% or 5 m | 80% | 13 of 16, a second look at one whale |

**Check 1.** The echoes were right: 73% stood within 30 ms of where the arrival times at all five hydrophones put them. But one steady delay fits a whole curve of places, near and shallow or far and deep, and our range assumed that every place was equally likely. [T-3251](measured-whales.md) found that two of these seven whales are probably doubles.

**Check 2.** The click's angle narrowed the depth from 770 to 110 m in the middle. We first reported 81% of 109 tracks on 13 days. 64 of them lie on recorder dates that [T-1545](../../experiments/adeon-coupling.md#the-held-out-files) keeps closed for click timing between whales. We had measured single whales there, no timing between two, but we should have said so. They are left out now, and none of their numbers is shared.

**Check 3.** We first reported 11 of 14. That version of the program no longer exists, so the number is withdrawn.

## On a tag the echo tells the depth of the tag

@siriusfreak found this in review, and we confirm it. We joined the clips to the call table [S19A](../../SOURCES.md#s19a-retagged-deployment) by their click gaps and compared the delay with the depth of the tag at the same second.

| Clips with an echo credited to | Clips | Depth of the tag within 3% | Smaller | Larger |
| --- | ---: | ---: | ---: | ---: |
| the whale with the tag | 5 | 5 | 0 | 0 |
| another whale | 16 | 10 | 6 | 0 |

A surface echo at the tag cannot show more than the depth of the tag, and shows just that when the caller is right below or close by. So our first table, which called these numbers depths "if the caller carried the recorder", said too much. Clips 1410 to 1417 (143 to 75 ms) are the tagged whale coming up, not the caller. In the six smaller ones, all within a minute, the caller may have been higher or farther away. The meter there is read off up to a minute away from its nearest reading, so we claim nothing.

Three more clips cannot be joined safely, among them `s07_1284`, whose 202 m would be impossible at 155 to 163 m. Two calls of the table fit it equally well.

## Every call we have sound for

11,774 calls, by three standings that should not be added up:

| | Calls with an echo |
| --- | ---: |
| By the rule of the plan (15 clips, 4 of the tagged whale) | **19** |
| Only by a second rule made after the first reading (clips) | 6 |
| Tags of 2018, by the second rule. **This collection failed our own control limit** (2.7%, limit 2%), so by the plan it names no call | 9 |

All of the first two lines come from one tag on one day, 2 March 2015, or from the same block of clips, except `dswp_207`. They are not independent, and no call is counted in both collections. The clicks moved by 4 seconds, our control, exist for only 299 looks at 429 clips, because many clips are too short.

Four of the eight hits of the tagged whale were dropped as click tails: `s07_1364`, `1393`, `1394` and `1395` at 40 or 41 ms, where the meter showed 191, 135, 129 and 124 m.

Pearl and Hermes (3,987 calls) had more strong delays than its control (7.0% against 2.3%), but missed the same limit. In the Gulf, on reefs and off Hawaii there was no more than chance.

## Three traps

1. **A wrong clock looks like an echo.** Twenty boat calls had an "echo" at exactly 1.000 s. Our working copy had one second of silence in front, so the echo was the call itself. The published files and times are right.
2. **The next click looks like an echo.** In a run of twelve clicks at a reef recorder (SanctSound PM01), 77 to 94 ms apart, the "echo" stood at 91 ms. After the last click there was nothing. Every hit is now checked where no click of the call follows ([own_click.py](../../experiments/echo-forensics/tests/own_click.py)). That took out 2 of 36.
3. **The tail of a click looks like an echo** up to about 45 ms. 23 hits were dropped for that. Three of the nine on the tags of 2018 stand at 50 to 58 ms, just past that limit.

## What this does not show

- No echo found does not mean no echo.
- Nothing here gives the depth of a caller that did not carry the recorder, and nothing says what a whale does next.
- The calls of Blake Escarpment (595) were not opened.

## What would settle it

Another tagged whale with a depth meter: 20 or more of its own calls with an echo, check 3 unchanged. It fails under 80%.
