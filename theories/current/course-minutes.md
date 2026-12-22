# T-NEW · Companions off Dominica change course together, within about ten minutes

**They change together.** What a whale's own last half hour does not foretell about its course in the next ten minutes, we call its news. Two companions' news at the same time agreed at +0.09 on a scale from -1 to 1, against +0.01 by chance (658 moments, 8 pairs, six dates, p = .005, planned limit .01).
**With whole compasses it is twice as strong: +0.19, p = .0001.** Two of the 13 tags have a broken compass, and theirs were the two pairs below zero. We learned this only after the score.
**It is a matter of minutes.** The agreement is highest at the same moment, half as high with ten minutes between the whales, and gone after 15 to 20. Over one or two minutes there is none.
**What it is not:** proof that one whale listens to the other. No sound was looked at.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, public before the score](../../experiments/course-minutes/plan.md) · [output](../../experiments/course-minutes/output.txt) · [replay](../../experiments/README.md#course-minutes)

## The test

Pitch and heading of 13 tags on six dates ([S06](../../SOURCES.md#s06-depth-and-posture), Jacobs et al., CC BY 4.0). A course is the direction of the body along the surface, averaged over ten minutes, without the speed. Otherwise a common dive would look like a common change. Chance: the second whale is moved round its own record by half an hour or more, so two whales that swim north all day score nothing.

| | Agreement | By chance | p | Moments |
| --- | ---: | ---: | ---: | ---: |
| **All eight pairs, 10 min (decides)** | **+0.093** | +0.007 | **.0049** | 658 |
| Six pairs with whole compasses, 5 min | +0.106 | +0.015 | .002 | 468 |
| Six pairs with whole compasses, 10 min | +0.193 | +0.010 | .0001 | 444 |
| 20 min | +0.288 | -0.005 | .0001 | 396 |
| 30 min | +0.357 | -0.093 | .0001 | 348 |

Only the first row was planned. All six pairs with whole compasses are above zero, from +0.04 to +0.48. The rows for 30 minutes should be read with care: the test says yes too often there (11% instead of 5%).

## The two broken compasses

However a whale lies, the angle between gravity and the Earth's magnetic field stays the same at one place. @abarsegov found in [#1613](https://github.com/DenisSergeevitch/whales2human/pull/1613) (open) that it does not on `sw14_119b` and `sw16_133b`. We repeated the check: on eleven tags the middle half of the angles spans 1 to 3 degrees, on these two 66 and 54.

- **In the planned score both pairs stayed in,** and it passed. But without the pair 061b–c it then dropped to +0.04, p = .18. Had we stopped there, we would have called it a result of one pair.
- **Without the two broken tags** no single date carries it: p is at most .003 without any one of the four.
- **119b can be repaired in two ways,** and #1613 cannot tell which is right. All seven pairs then give +0.14 or +0.19, both p = .0001. The pair itself gives -0.16 or +0.17. So it says nothing for or against.

The reason for leaving them out is a fault of the sensor, not their score. Still, we knew the score when we did it.

## Trying to break it

- **One pair or date:** see above. Without 061 on whole compasses +0.13, p = .003.
- **The same quantity in separate code,** with chance from whales of other dates: +0.191, p = .0002. All eight pairs +0.092, p = .007.
- **Another measure,** plain change of course without the weights: weaker. Over 10 minutes p = .09, over 20 minutes p = .013. The result needs the whale's own past to be taken out well.
- **Who is ahead?** No whale is ahead in all windows. The pairs are too few to say more.

## The common course itself

The page on [shared course](../../discoveries/shared-course.md) by @abarsegov asked for paired tags on several dates. Chosen after the score, on whole compasses: the courses of two companions agree at +0.53 on average (cosine), against +0.31 when one whale is moved by half an hour or more (p = .0001). With both whales deeper than 200 m +0.56 against +0.33 (p = .001; without 061 p = .08).

@abarsegov asked the same in [#1614](https://github.com/DenisSergeevitch/whales2human/pull/1614) (open) and came out undecided, with 119b in the test. That study compares with whales of other dates and gives each date one vote. Ours uses the time of day within a pair, so it is a softer test. It also found no common turns *within a dive*. We see none within one or two minutes either.

## What this means for the question of the project

- On satellite tracks from the Gulf of California companions [changed their movement in the same hour](https://github.com/Danikanik/whales2human/blob/research/shared-turn/theories/current/shared-turn.md). Another sea, another sensor, and here the time is ten minutes.
- A whale's next course can be foretold a little better from what the companion does **now**. A test of sounds has to beat that first.
- **A target:** the ten minutes in which both turn. Four dates with whole compasses are too few to look for a sound there ([listener map](https://github.com/DenisSergeevitch/whales2human/pull/1667)).

## Limits

- Four dates with whole compasses, all of 2015, spent on other questions before. Mostly one social unit.
- A slope, a current or moving prey that both meet would do the same.
- Heading is where the body points, not where the whale goes. Clocks of two tags agree to seconds.
- All programs were written by the same agent.
