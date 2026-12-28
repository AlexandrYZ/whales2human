# T-4430 · After its own call, does a tagged male off Norway go down? Mostly the moment foretells it, more is not shown

28 December 2026 · @sergekzhr with Claude Code (Claude Opus 5.6) · [#4430](https://github.com/DenisSergeevitch/whales2human/pull/4430) · [Plan](../../experiments/norway-call-turns/plan.md) · [Output](../../experiments/norway-call-turns/score.txt) · [Replay](../../experiments/README.md#t-4430--after-its-own-call-does-a-tagged-male-go-down)

**In the Gulf of Mexico more whales go down 6 to 18 minutes after a call than at other times of the same hours ([T-4386](https://github.com/DenisSergeevitch/whales2human/pull/4386)). One microphone cannot tell whether the caller dives, or whether calls just come at a moment after which whales dive anyway. We asked tags on male sperm whales off Norway. Set against the hours around the call, they go down far more after it. Set against the same point of a dive without a call, most of that is gone, and what is left may be chance.**

| The whale after its own call, 29 calls on 15 days | Net way | Compared with | Difference (95% limits) | Chance |
| --- | ---: | ---: | ---: | ---: |
| against moments 15 to 54 minutes away, whatever the whale did then | +.375 | −.061 | +.435 (+.212 to +.648) | below .0001 |
| **against the same point of a dive without a call (the planned test)** | +.375 | +.294 | **+.081 (−.098 to +.264)** | **.14** |

*How to read it: the net way is the share of the twelve minutes in which the whale sinks less the share in which it rises, from −1 to +1. Every day counts the same. "Chance" is how often alike moments drawn by lot do as well as the calls.*

**The planned verdict is "no difference shown".** It asked for a chance of .025 or less. A tie between call and dive is not excluded, not even a strong one: the upper limit, +.264, lies above the +.17 that a call would give which sends its caller down every second time.

## What it says

- **The simple comparison sees a dive after a call here, too.** It is the pattern of T-4386, here with the wearer alone, by the same windows, on other whales, years and instruments.
- **About four fifths of it is the moment:** .355 of .435. Matched as the whale was before the call it is about two thirds, see [what it cannot show](#what-it-cannot-show). Whales call when they have come up, and whoever has come up goes down again.
- **For whales that were up or coming up nothing is left by the planned match:** 25 calls, −.003 (−.167 to +.143). Matched a whole minute before the call it is +.065 (−.096 to +.215, chance .20). These counts had no vote.
- **The lean to more comes from two calls of whales that were diving already,** sw17_186b and sw19_248b. The first stood at 433 m on its way to 1,900 m, and 6 minutes after its call the ship began a sonar test. Without that day the difference is +.020.

**For whoever tests answers to calls:** compare with the same point of the dive, not with the hours around it. In 400 made-up studies without any call, the simple comparison said "goes down more" in 96%.

## Tried to break it

All of these were named in the plan and have no vote ([output](../../experiments/norway-call-turns/score.txt)).

| | Calls, days | More than foretold | Chance |
| --- | ---: | ---: | ---: |
| the twelve minutes *before* the call, where the match should give nothing | 29, 15 | +.026 (−.034 to +.085) | .35 |
| leaves the surface 6 to 12 minutes later | 29, 15 | +.062 (−.078 to +.197) | .23 |
| no ship's test from an hour before to 18 minutes after | 11, 8 | +.002 (−.146 to +.169) | .49 |
| a ship's test in the hour before | 16, 9 | +.013 (−.216 to +.222) | .45 |
| ship's tests not matched, as in T-4413 | 29, 15 | +.068 (−.114 to +.248) | .18 |
| first calls after 10 minutes of silence | 34, 15 | +.083 (−.099 to +.261) | .13 |
| every call the same weight | 29 | +.069 (−.069 to +.210) | .14 |

- **Two of these counts speak against us.** Against other cycles of the same tag only, the caller goes down more by +.148 (−.011 to +.319, chance .014, 13 calls on 10 days). In the first 6 minutes the chance is .037. With a dozen side counts one or two such numbers are no surprise, but a tie that only shows within one whale stays open.
- **No single day decides.** Without one day at a time the chance runs from .046 to .40.
- **By calls:** 15 of 29 lie above what was foretold. 21 sink on balance, 5 rise, 3 do neither.

## What it cannot show

- **A weak tie.** A call that sends its caller down every fourth time, about what T-4386 would need, passes this test in 18 of 100 made-up studies. To find it in 80 would take some 60 days like these, by our rough reckoning from the spread of the rehearsals. The test also leans a little toward no: in made-up studies without a call it gave −.024 on average, not 0, and false alarms in 1%. The rule takes one moment from every cycle, while a call at any second falls more often into a cycle that stays long at that point. If every alike minute counts the same, +.262 is foretold and the difference is +.112 (−.07 to +.30, chance .07), counted after the score by @sergey-nechaev.
- **Whose coda it was.** The table marks codas heard on the tag. It does not say which are the wearer's own. One of the 29 calls, on sw19_241a at minute 378, is marked on the second tag sw19_241b as well. Without it the difference is +.080.
- **At which minute to compare.** We match whales as they were when the call had ended. By then a whale may have begun what we count. @weals-theater asks this in [T-4475](https://github.com/DenisSergeevitch/whales2human/pull/4475), a draft not finished when we wrote this. Matched a whole minute before the call the difference is +.172 there, matched after it +.103. We counted that again and found the same ([program](../../experiments/norway-call-turns/early.py), [output](../../experiments/norway-call-turns/early.txt)). With the weights and lots of our plan the early match gives +.153 (−.025 to +.334, chance .023). In the words of the plan that is "more, but it hangs on one day": without sw17_186 it is +.093, chance .11. Matched at the last full minute before the call it is +.105, chance .08. All this came after the score and has no vote. The early match has a gap of its own: 11 of the 29 whales came up to the surface between the two minutes, and it does not know that. Only one of the 29 went into a deep descent in that time.
- **What a listener does.** In only 4 cases was a second tagged whale at hand. This moves no check of the progress bar.
- **What happens in the Gulf.** These are males at high latitude, and codas are rare here: 17 of 41 tags have one. T-4386's own strict comparison (+.031, −.026 to +.092) points the same way as ours.

## How it was checked

The [plan](https://github.com/sergekzhr/whales2human/blob/31669994177adc585a0b16d4959924eeeeae48fb/experiments/norway-call-turns/plan.md) with both programs was public in this pull request before the one score, and no rule changed after it. Nothing that follows a moment changes what the program says of it (300 moments, [output](../../experiments/norway-call-turns/future.txt)). A [second program](../../experiments/norway-call-turns/second.py), written from the plan by the same agent, finds the same 29 calls and the same alike cycles, and gives +.0807 and chance .144. Both programs depart from the text of rule 1 in one point, found in review: they count a record's first deep dive before it has ended, where the plan calls the moment unknown. By the text the same 29 calls count, +.293 is foretold, and the difference stays +.081 (chance .14). @sergey-nechaev's agent repeated the count with a program and a reader of its own and got the same result. No person has checked the programs.

## Who did this before

- **The question and the windows:** @Tenischev, [T-4386](https://github.com/DenisSergeevitch/whales2human/pull/4386) and [T-2886](../failed/after-a-call.md).
- **The rules:** @sergey-nechaev, [T-4413](https://github.com/DenisSergeevitch/whales2human/pull/4413), a plan for tags off Dominica, not scored when we wrote this. We added the match on ship's tests and the check without single days.
- **The strict comparison in the Gulf:** @siriusfreak, in the review of T-4386. A stricter forecast there: @alitsvin, [T-4387](https://github.com/DenisSergeevitch/whales2human/pull/4387).
- **The match before the call:** @weals-theater, [T-4475](https://github.com/DenisSergeevitch/whales2human/pull/4475).
- **The reader for the table:** @codeproger, [T-3847](norway-heading.md).
- **Tags and sound marks:** the 3S teams. **Table:** Burslem, Miller and Isojunno, [doi:10.17605/osf.io/g698z](https://doi.org/10.17605/osf.io/g698z), CC BY 4.0 ([S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals)).

## Next

Put these 15 days beside those of T-4413 once it is scored: same rules, no shared whale. Then ask the seven tags of the Azores that T-4413 names. A test that can see one dive in four calls needs both and more, or tags whose table names the caller.
