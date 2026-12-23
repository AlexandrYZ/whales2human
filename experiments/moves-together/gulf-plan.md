# Plan: do whales that swim the same way click more alike in the inner Gulf of Maine?

Written 2026-12-23, 13:53 UTC, while the clicks of these recorders were still being searched and before any whale in them was tracked. Owner @abarsegov, with a Claude Code agent.

**Question.** At Blake Escarpment two whales that swim the same way click more alike than two that swim opposite ways ([page](../../discoveries/opposite-ways.md)). Does it hold elsewhere?

**What we know, and a mistake.** We meant to test this on the stations without distances: ADEON 2017-2019 and three years at the Northeast Channel. The program, the sets and the limits were written, and the development set gave no sign of it (+0.05, -0.22 to +0.30, [output](elsewhere-development.txt)). Then, before the plan was committed, we planted a likeness to see how sensitive the test is and forgot to shuffle the real paces first. The planted result, +0.43 where +0.17 was put in, gave the answer away. So that set is **exploratory** ([output](elsewhere.txt)):

| Same way less opposite ways, 95% | |
| --- | --- |
| Pairs up to 1.5 hours apart, 2,277 and 1,322 | +0.37 (+0.24 to +0.51) |
| One recording, 255 and 163 | +0.33 (+0.10 to +0.55) |
| Heard at once for two minutes, 172 and 115 | +0.30 (+0.01 to +0.59) |

**Test.** Five recorders of AEON inside the Gulf of Maine that nobody in this project has tracked: AEON2 (AMAR507, two deployments), AEON3 (AMAR679), AEON4 (AMAR929) and AEON5 (AMAR504). We know only in how many hours a 45-second sample held clicks. Click search, tracks, bearings and paces by the unchanged programs of [#2022](https://github.com/DenisSergeevitch/whales2human/pull/2022), with the ring-only fit where the usual one fails. Then [elsewhere.py](elsewhere.py), unchanged, once, when all five are done.

1. **Main:** two whales of one recording, both clearly moving. Held if the 95% interval of same way less opposite ways lies above 0. One whale heard twice cannot make this: it would have to jump 12 degrees within nine minutes, and the usual rate is 0.2 degrees a minute.
2. **Second:** pairs up to 1.5 hours apart, same rule. Here a whale heard twice can help.
3. **Against:** if the upper end of the first is below +0.17, the value at Blake Escarpment, the finding does not hold there.

If fewer than 60 pairs of either kind are found in one recording, the first has no verdict.

**Prediction.** Both held.

**Limits known now.** Whales far away change their bearing slowly, so their way is uncertain and the difference comes out too small. With [shuffled paces](elsewhere-planted.txt) and +0.12 planted, the second test finds it in 78% of runs at the size of the exploratory set.
