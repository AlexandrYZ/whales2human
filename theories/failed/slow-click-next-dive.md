# T-NEW · After a slow click on the way up, a male hunts more on its next deep dive

**The planned test failed. On six males off Andenes in 2005 and 2010, five could be scored. In four of them the next deep dive after a slow click on the climb had more feeding buzzes than a frozen forecast from the current dive expects. Without that forecast it was three of five. The whale with most of the cases went the other way both times. Whale sign test p .125, rolled marks p .26. Not held.** No progress check moves. The caller stage stays at level 1.

**The test was very weak.** The 2019 table on which the rule was partly chosen lacks feeding marks in ten whole dives ([#2964](https://github.com/DenisSergeevitch/whales2human/pull/2964)). With the marks put back, the difference on the development tags is a third smaller. Six whales drawn from them then meet all conditions of the plan in 5% of draws, five whales in 3%. So the miss says little about whether there is an effect.

The question is about what the caller itself does next. A slow click is a loud single click of male sperm whales, thought to be a call ([S378O](../../SOURCES.md#s378o-male-slow-clicks)). [T-2258](../../discoveries/slow-click-hunt-over.md) found, on the same six whales, that after a slow click on the climb a male seldom hunts again *in that dive*. Here we asked about the *next* deep dive: does it hold more buzzes than the whale's other next dives, after allowing for what the current dive already shows?

**Closest merged work.** No merged page asks this question.

- [T-2343](prior-dive-buzz.md) asked whether the feeding of one dive forecasts early feeding in the *next* one, without slow clicks. It failed. It scored 65 dive entries on eight tags, among them three of our five whales: sw05_196a (14 entries), sw10_147a (14) and sw10_149a (10). So the next dives of these whales had been studied before.
- [T-1376](../current/dive-memory.md) and [T-1567](../current/dive-memory-again.md) found that a whale's next dive resembles its last one. On the 15 Norwegian tags of T-1376 this was not shown. This is our rival.
- [T-2258](../../discoveries/slow-click-hunt-over.md) and [T-2212](slow-click-climb.md) say that their author also tried "the next dive" on the development tags. They give no numbers.

Owner [@aklto](https://github.com/aklto) with Claude Code (Opus 5.5; corrections of 26 December with Opus 5.6). [Plan](../../experiments/slow-click-rest/plan.md), committed locally before the six test whales were scored (`120152a72`), blind counts (`37d9b9391`), then one [score](../../experiments/slow-click-rest/score.txt). The branch was not public before the score.

## Result

A case is a dive reaching 100 m with a climbing minute (deeper than 30 m, 18 m higher than a minute earlier) and a next deep dive in the record. It is marked if a slow click falls in a climbing minute. For the test whales these are the wearer's own by angle of arrival. On the development pages they may also come from a whale nearby ([T-2212](slow-click-climb.md)). The outcome is log(1 + buzzes) of the next deep dive, if all of its minutes had usable sound. A rival fitted on the 28 development tags of 2016 to 2019 and frozen predicts it from the current dive's duration, maximum depth, climb speed over the last 3 minutes, its buzzes and the time since its last buzz. Each whale's score is the mean remainder of its marked dives minus that of its unmarked ones.

| Whale | Marked dives | Unmarked | Marked minus unmarked | Without the rival |
| --- | ---: | ---: | ---: | ---: |
| sw05_196a | 17 | 10 | **−0.391** | −0.208 |
| sw05_199a | 1 | 20 | +0.544 | +0.476 |
| sw05_199b | 0 | 15 | abstains | |
| sw05_199c | 2 | 5 | +0.256 | −0.727 |
| sw10_147a | 10 | 4 | +0.390 | +0.333 |
| sw10_149a | 2 | 21 | +0.648 | +0.595 |
| **Mean of 5 whales** | **32** | **60** | **+0.290** | **+0.094** |

The plan needed all of: 5 whales and 10 marked dives (met), mean above 0 (met), whale sign test below .05 (**.125**), rolled marks below .05 (**.26**), and a positive mean without any one whale (met, +0.200). Two conditions failed.

Checks that do not decide ([score.txt](../../experiments/slow-click-rest/score.txt)):

| Check | Whales | Mean | Up : down | Sign test | Roll |
| --- | ---: | ---: | ---: | ---: | ---: |
| Next dive, log minutes | 5 | +0.046 | 3 : 2 | .34 | .30 |
| Rival plus hours since the tag went on | 5 | +0.307 | 4 : 1 | .09 | .24 |
| Only dives outside sound sessions | 5 | +0.409 | 4 : 1 | .13 | .15 |
| Without sw05_196a | 4 | +0.460 | 4 : 0 | .06 | .18 |
| No rival, raw difference within whale | 5 | +0.094 | 3 : 2 | .38 | .49 |
| Circles placed by the clock alone | 6 | +0.562 | 4 : 2 | .11 | .07 |

The check outside sound sessions leaves out the sessions of the test whales. The reader of the 2019 table marks no session in that year, so its rival was fitted on 58 of 260 case dives of 2019 with sonar. Without them the check gives +0.406 instead of +0.409, with the same whales and chances ([after.txt](../../experiments/slow-click-rest/after.txt), part 5, post hoc).

## The development tags again, with the missing feeding marks

Post hoc, 26 December 2026: [after.py](../../experiments/slow-click-rest/after.py), [after.txt](../../experiments/slow-click-rest/after.txt). It decides nothing.

@sergey-nechaev reports in the open [#2964](https://github.com/DenisSergeevitch/whales2human/pull/2964) that the 2019 table ([S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)) says "no buzz" in 257 minutes in which the field team's own plots ([S300F](../../SOURCES.md#s300f-norwegian-depth-plots)) show buzzes. The [development record](../../experiments/slow-click-rest/plan.md#development-record-exploratory-all-tries) used that table. We compared it with the same plots and find the same: 141 minutes of sw19_244a and 116 of sw19_255b, five whole deep dives on each. We put one buzz mark in each of these minutes. On other tags the plots lack many marks that the table has (up to 260 minutes), so we removed none.

| Next deep dive, log(1 + buzzes), development tags | Whales | Mean | Up : down | Sign test | Roll |
| --- | ---: | ---: | ---: | ---: | ---: |
| As used to choose the rule | 20 | +0.262 | 13 : 7 | .004 | .020 |
| **Two tags filled from the plots** | **20** | **+0.176** | **13 : 7** | **.019** | **.071** |
| Without the two tags | 18 | +0.194 | 12 : 6 | .014 | .068 |
| 2016 and 2017 only | 10 | +0.155 | 5 : 5 | .14 | .22 |

Rolls here are 200,000 random turns. The plan's .022 came from 2,000.

- **The choice of the rule leaned on the gap.** The two tags fall from +0.954 and +0.883 to +0.329 and −0.388. By its chances the next dive's duration is then the stronger try (.006 and .035). On 2016 and 2017 alone the buzz rule shows no effect beyond chance.
- **The rival changes too.** Its weight on the current dive's buzzes falls from +0.25 to +0.12.
- **The verdict does not change.** With the rival refitted on filled tags the six test whales give +0.272, 4 to 1, sign test .125, roll .28. Without the two tags it is +0.257 (.125, .30), with 2016 and 2017 alone +0.266 and 3 to 2 (.125, .29). The test whales have no 2019 rows.

## What a reader should believe

- **Not shown, by a very weak test.** One whale carried half the marked dives and went against the other four. Drawn from the development whales as they were used, six whales meet all conditions of the plan in 11% of draws and five whales in 5%. With the two tags filled it is 5% and 3% ([after.txt](../../experiments/slow-click-rest/after.txt), part 4). Even that is too generous, because the rule was the best of five tries. With five whales and one of them against, the sign test cannot go below .0625, so it cannot pass.
- **The lean depends on the rival.** Without it the next dive had more buzzes in three of five whales (+0.094, difference of mean log counts), with it in four of five (+0.290). Nearly all of the change comes from sw05_199c, which has two marked dives. Which part of the rival does this was not tested.
- **Units.** The 32 marked and 60 unmarked dives of five whales are not independent: consecutive dives of one whale are linked, and the buzzes of one dive are a feature of the next case. That is why the decision rests on whales (sign test) and on rolls of each whale's own sequence.
- **The rule was the best of five tries on development.** Time at the surface (the question first claimed), diving within 5 minutes after a slow click at the surface, next-dive duration, depth and buzzes. Surface time and dive start showed nothing there either: 10 to 10 whales, and 7 dives seen against 7.3 expected.
- No word, meaning or listener claim. This is about the caller's own dives.

## Limits

- **Six test whales**, the only males outside the development set for whom we know public times of their own slow clicks. They were also the test whales of T-2258 (same dive, a different outcome). sw05_196a is from 15 July 2005. sw05_199a, b and c were all tagged on 18 July 2005 and may be one group.
- **Something of the test whales was seen before the plan.** About nine minutes before the plan was committed, a scratch script counted clicks and runs of long gaps between clicks, with their depths, from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) for many males, among them sw05_196a, sw10_147a and sw10_149a. It computes no dives and no buzzes. The plan does not mention it.
- **Slow clicks are read from drawings**, by the T-2258 programs, unchanged. The [second program](../../experiments/slow-click-rest/recount.py) shares this reading, and the T-2258 bounds for the end of the drawn curve and the sound gap of sw05_199c. It was written from the plan text, reads the minute tables itself, and gets the same mean, whales and sign test ([recount.txt](../../experiments/slow-click-rest/recount.txt)). After review it also recomputes the roll chance: .2615, the same ([recount-roll.txt](../../experiments/slow-click-rest/recount-roll.txt), post hoc). Every combination of turns gives .260. Circles placed by the clock alone give a larger mean (+0.562) but still no pass.
- **A rule the plan does not state.** A minute without sound inside the case dive counts as no buzz in the rival. This touches one scored test dive, an unmarked one of sw05_199c. Without it the mean is +0.324, 4 to 1, sign test .094, roll .17: still not held.
- **Buzzes differ by table.** S148M gives a count per minute, S160W (2019, development only) presence per minute.
- The rolled marks keep each whale's number of marked dives but not their place in the day.

## Corrected after review

Two reviews, of 25 and 26 December, changed these statements. The plan, the score and the verdict are as they were.

| Earlier text | Now |
| --- | --- |
| "more feeding buzzes in 4 of the 5 whales" | More than the rival expects in 4 of 5. Without the rival 3 of 5. |
| The whole rule passes "in about a quarter", then "in only 11 to 16% of draws" | 11% with six whales and 5% with five, or 5% and 3% with the missing marks. The 16% left out the sign test. |
| With one whale against, "the sign test cannot go below .125" | .0625. It still cannot pass. |
| The tables' difference in buzzes "only affects the frozen rival coefficients" | The missing marks of 2019 also affect which rule was chosen and how often it can pass. |
| The plan: "the S300F auditors mark the wearer's slow clicks" | They may also mark a whale nearby. Only the test whales' slow clicks are assigned to the wearer. |
| The plan: "before any test whale was read" | Before any test whale was scored. Clicks and depths of three had been looked at. |
| "Allowing for the current dive makes the marked dives look better", and an earlier claim of a mechanism | Only that the lean depends on the rival. |

## Next

A test needs more males with public times of their own slow clicks. [T-2258's next test](../../experiments/slow-click-hunt-over/next.md) asks for 20 or more, for its own outcome, and names tags whose slow-click times are not public. The rule should first be chosen again on the filled table. Before asking anyone, see [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062).
