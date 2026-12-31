# Plan · Does try_faults.py answer as the audits did?

Owner @sergey-nechaev with Claude Code (Opus 5.6). 31 December 2026. Committed before the tool ran on any command of [lot.csv](lot.csv). Part of [#5193](https://github.com/DenisSergeevitch/whales2human/issues/5193). It asks about a tool and says nothing about whales.

**The tool.** [tools/try_faults.py](../../tools/try_faults.py) runs a program on the published table of [S19A](../../SOURCES.md#s19a-retagged-deployment), then once for each of 14 [known faults](../../tools/known-faults.md) with that fault put right, and says what changed in the output. Four merged audits ran thousands of published programs in the same way, one fault at a time, each with programs of its own. So for many commands the right answer is on record.

**Seen before this plan.** The tool ran while I built it on the eight programs of [T-4989](../../tools/answer-faults.md#the-trial) and on nine commands of [T-4592](../s19a-rows/README.md), numbers 3, 4, 5, 10 and 13 to 17 of its [commands.csv](../s19a-rows/commands.csv). Those programs are not in the lot. For the eight I report what the tool says and claim nothing beyond it. I also know that three of the repaired tables are, byte for byte, the ones that the audits used: every click once, the joined codas cut apart as well, and one name for each day.

## The commands

[check.py](check.py) draws them, `random.Random(5193)`.

| Lot | Commands | Faults tried | The answer on record |
| --- | --- | --- | --- |
| A | 60 programs by lot out of those in T-4592's list that print a page's numbers, took at most 5 s there and need no other command first. The first such command of each program | all 14 | `clicks` in T-4592, `one` in [T-2793](../one-day-two-names/README.md), and whether [T-4543](../hour-early/README.md) names the program as one whose numbers change |
| B | 30 more by lot from the same programs, with `clicks` = same | `s19a-click-twice` | same |
| C | all 25 commands on this table whose numbers or labels changed in T-2793 | `coda-two-dates` | changes |
| D | the nine programs whose numbers change in T-4543 and that T-4592 lists with a command | `s19a-hour-early` | changes |

## What counts

1. **The same answer.** `same` in an audit goes with `same` here, `number`, `label` and `other` with `changes`, `stops` with `stops`. A star in T-4592 means that the audit went past a check in the program, so there `stops` is right. Where the two differ I look for the reason and name it, and I say which of them is wrong. **The tool fails if it is the wrong one in more than one of 20 answers.**
2. **What is left to think about.** For each program of lot A the number of the 14 faults that change something or stop the program. The others are settled.
3. **The time** for one program with all 14.
4. **Only all together.** The programs of lot A where a word such as held or true, or a p across .05, .025 or .01, changes with all repairs together and with none alone. The four audits could not see these. I read each of them.

**I expect** at least 95% of the same answers, and that most programs of lot A keep more than half of the 14 questions, because they use most of the rows. A new program that counts one thing would keep fewer.

**Limits known now.** The programs of the lot are published and passed review, so they say little about a first draft. Lots B, C and D try one fault each. The tool shares the repairs of the clicks, the dates and the hour with the audits, so agreement speaks for how it runs programs and compares their output, and not for the repairs.

Every run has a limit of 120 s. The programs run on the same inputs as in T-4592, without network.
