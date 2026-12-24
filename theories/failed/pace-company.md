# T-NNNN · Pacific calls that stand together are short and long versions of one rhythm, not calls of like pace

**The planned test passed, and we do not claim it.** Calls of like pace stand together in the Pacific too (link +.31, p .0003), even two clicks or more apart. We had expected that. But the link comes from pairs in which the short call looks like a piece of the long one. Without them it is +.05, p .34.

**This also weakens our own Caribbean result** in [#2733](https://github.com/DenisSergeevitch/whales2human/pull/2733), where the same check brings +.49 down to +.20, p .18. In both parts of the Mediterranean the link with pace stays (+.69 and +.69).

2026-12-25 · exploratory, on spent recordings · vote passed, claim withdrawn after checks · @makifag with Claude Opus 5.6 · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan before the score](../../experiments/pace-company/plan.md) · [Replay](../../experiments/README.md#pace-and-company) · [S02](../../SOURCES.md#s02-pacific-codas)

## Why

[#2733](https://github.com/DenisSergeevitch/whales2human/pull/2733), open, says that two kinds of call share a recording the less, the more they differ in pace. We wanted a third ocean. [T-1813](same-company.md) by @boris-timofeenko had found that near-equal calls stand side by side in the Pacific, and that a missed click can do this: it turns a six into a five among sixes. So we planned to use only pairs of types two clicks or more apart.

## The planned test

22,584 calls on 195 days, in the order of their numbers. The table has no recordings inside a day, so 20 numbers in a row stand for one. K is 0 if two types mix freely over the blocks of a day and 1 if they never share one. The link is the rank correlation of K with the difference in pace, over pairs of types.

| Pairs | Number | Link | p |
| --- | ---: | ---: | ---: |
| **Two clicks apart or more (planned)** | 170 | **+.31** | **.0003** |
| The same, difference in clicks held fixed (planned) | 170 | +.29 | .0006 |

**Holds by the rule,** and inside the range we had written down, +.10 to +.35. With blocks of 10 and 40 it is +.37 and +.23. With days drawn anew it is +.13 to +.38. Without any one clan it is +.17 (without REG, p .057) to +.47. Inside single clans it is clear in PO (+.68) and REG (+.34), and not in PALI (+.11), SH (+.10) and RI (−.10). FP and SI have too few pairs.

## Why we do not claim it

*Thought of after the score.* A call that loses clicks at its start or end keeps its pace. So does a call that simply ends earlier. We called two types *pieces* if every gap of the shorter fits a stretch of the longer within .25 in log, about a quarter.

| | Pairs | Link with pace | p |
| --- | ---: | ---: | ---: |
| All main pairs | 170 | +.31 | .0003 |
| **Without pieces** | 119 | **+.05** | **.34** |

- **It is not that the check is blind.** In made-up worlds where only pace matters and the link is as large as ours, the test without pieces still finds it in 96% of 50 worlds, with a middle of +.36.
- **At the same pace, only pieces stand together.** Among types less than 1.35 times apart in pace, pieces have a mean K of +.19 (45 pairs), others +.41 (24 pairs). The others keep apart as much as types of very different pace.
- With likeness of rhythm held fixed, pace has no link left (−.11). With pace held fixed, likeness keeps +.32.
- **What still speaks for pace:** among pairs of two uneven types the link is +.31 (68 pairs, p .016), and without pieces +.17 (56 pairs, p .17). That is too few pairs to say yes or no.
- The limit matters: at .15 the link without pieces is +.16, p .053, at .40 it is +.05.

## What it means

**A short call beside a long one of the same rhythm is one kind of call in two lengths, or one call cut short by whale or listener.** This table cannot tell these apart: it has no sound and no callers. Either way it is no sign of a shared pace. T-1813 warned of one missed click. The warning holds for two and more.

**A check to keep:** before saying that kinds of call go together by any property, leave out pairs in which the shorter is a piece of the longer.

## The same check in the other seas

| Sea | Pairs | Link | Without pieces |
| --- | ---: | ---: | ---: |
| Pacific | 170 | +.31, p .0003 | +.05, p .34 |
| Off Dominica | 31 | +.49, p .009 | +.20, p .18 |
| Eastern Mediterranean | 19 | +.77, p .002 | **+.69, p .015** |
| Western Mediterranean | 22 | +.75, p .002 | **+.69, p .008** |

The last three come from [the program added to #2733](https://github.com/DenisSergeevitch/whales2human/blob/d4a4018ad0/experiments/two-forms-apart/pieces.py), which also holds pairs less than two clicks apart. In the Mediterranean the link was itself first seen by looking around, on 19 and 22 pairs.

## Limits

- A block is 20 numbers and not a recording. It may hold several whales.
- Leaving pieces out was decided after the score. The made-up worlds were made after it too.
- A weak lean to pace would be missed: at half the strength the check finds it in 28% of 50 worlds.
- The same agent wrote [the second program](../../experiments/pace-company/results/check.txt). It shares no code and gives the same 170 pairs and +.306. It covers the planned score only.

**Next test.** Where sound and callers are known: does one whale give the short version beside the long one, with a clean end and no lost click? **Prediction:** at least half of such short calls end cleanly. It fails if most have a faint further click at the expected place.

## Credit

Calls, types and order: Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas). The idea of the trap: @boris-timofeenko in T-1813.
