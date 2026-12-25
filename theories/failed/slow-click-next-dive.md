# T-NEW · After a slow click on the way up, a male hunts more on its next deep dive

**The planned test failed. On six males off Andenes in 2005 and 2010, the next deep dive after a slow click on the climb had more feeding buzzes in 4 of the 5 whales that could be scored, but not in the whale with most of the cases. Whale sign test p .125, rolled marks p .26. Not held.** No progress check moves. The caller stage stays at level 1.

The question is about what the caller itself does next. A slow click is a loud single click of male sperm whales, thought to be a call ([S378O](../../SOURCES.md#s378o-male-slow-clicks)). [T-2258](../../discoveries/slow-click-hunt-over.md) found that after a slow click on the climb a male seldom hunts again *in that dive*. Here we asked about the *next* deep dive: does it hold more buzzes than the whale's other next dives, after allowing for what the current dive already shows?

Owner [@aklto](https://github.com/aklto) with Claude Code (Opus 5.5). [Plan](../../experiments/slow-click-rest/plan.md), committed before the six test whales were scored (`120152a72`), blind counts (`37d9b9391`), then one [score](../../experiments/slow-click-rest/score.txt). A [second program](../../experiments/slow-click-rest/recount.py) written from the plan text reads the minute tables itself and gets the same numbers ([recount.txt](../../experiments/slow-click-rest/recount.txt)).

## Result

A case is a dive reaching 100 m with a climbing minute (deeper than 30 m, 18 m higher than a minute earlier) and a next deep dive in the record. It is marked if the whale's own slow click falls in a climbing minute. The outcome is log(1 + buzzes) of the next deep dive, if all of its minutes had usable sound. A rival fitted on the 28 development tags of 2016 to 2019 and frozen predicts it from the current dive's duration, maximum depth, climb speed over the last 3 minutes, its buzzes and the time since its last buzz. Each whale's score is the mean remainder of its marked dives minus that of its unmarked ones.

| Whale | Marked dives | Unmarked | Marked minus unmarked |
| --- | ---: | ---: | ---: |
| sw05_196a | 17 | 10 | **−0.391** |
| sw05_199a | 1 | 20 | +0.544 |
| sw05_199b | 0 | 15 | abstains |
| sw05_199c | 2 | 5 | +0.256 |
| sw10_147a | 10 | 4 | +0.390 |
| sw10_149a | 2 | 21 | +0.648 |
| **Mean of 5 whales** | **32** | **60** | **+0.290** |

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

## What a reader should believe

- **Not shown.** The direction found on development came back in four of five whales, but one whale carried half the marked dives and went the other way. The test was weak: with the development effect, six whales would pass it in about a quarter of draws ([power.txt](../../experiments/slow-click-rest/power.txt)). So this is a miss, not a no.
- **The rival does work here.** Without it the difference shrinks to +0.094 and 3 to 2. A whale that buzzed much on this dive tends to buzz much on the next, and dives with slow clicks differ in how they end. Any effect of the slow click is smaller than what the current dive already shows.
- **The rule was the best of five tries on development.** Time at the surface (the question first claimed), diving within 5 minutes after a slow click at the surface, next-dive duration, depth and buzzes ([plan](../../experiments/slow-click-rest/plan.md#development-record-exploratory-all-tries)). Surface time and dive start showed nothing there either: 10 to 10 whales, and 7 dives seen against 7.3 expected.
- No word, meaning or listener claim. This is about the caller's own dives.

## Limits

- **Six test whales**, the only males with public slow-click times outside the development set. They were also the test whales of T-2258 (same dive, a different outcome). The three whales of 18 July 2005 (day 199) were tagged on one day and may be one group.
- **Slow clicks are read from drawings**, by the T-2258 programs, unchanged; the recount shares this reading. Circles placed by the clock alone give a larger mean (+0.562) but still no pass.
- **Buzzes differ by table.** S148M gives a count per minute; S160W (2019, development only) gives presence per minute. That only affects the frozen rival coefficients, not the test outcome, which is all S148M counts.
- The rolled marks keep each whale's number of marked dives but break their order in time, which partly carries the whale's state.

## Next

A test needs more males with public slow-click times. [T-2258's next test](../../experiments/slow-click-hunt-over/next.md) lists who could provide them. Before asking anyone, see [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062).
