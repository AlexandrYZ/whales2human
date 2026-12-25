# T-2806 · We hid an answer, 2 to 4 seconds late, in about every tenth coda. None of 22 published tests noticed

**Hundreds of pages here ask if one sperm whale's call changes what another does next, and nobody has shown it. Are the whales silent, or are our tests deaf?** We hid one and the same answer in the main tables of codas (short click patterns that the whales make among themselves) and ran the published programs on them, unchanged.

- **With an extra answer to about one coda in ten, 0 of 22 tests said yes by their own rule** (95% range 0 to 15%). By our planned rule our tests are *mostly deaf* to this answer.
- **Even at the largest size, an answer to about one coda in two (in time) or one in five (in kind), only 2 of 21 did.** We had predicted more than half. That prediction failed.
- **It depends on the shape of the answer, but not much.** Two other shapes, tried after the score, were noticed by [one test each](#other-shapes-of-an-answer): an answer within 1.5 seconds by the page on [the pace of turns](../failed/turn-speed.md), once about one coda in six got one, and a copy made only after hearing the whole coda.
- **The answer was there to be found.** Two simple tests of ours, aimed at it, found it in 5 of 5 tables with one answer in ten, and in 0 of 5 where the same codas were moved at random. They miss one answer in thirty. But they knew where to look, see [the yardstick](#the-yardstick).

**One sentence to hold on to: "not shown" on these pages does not mean that whales seldom answer. An answer to one coda in ten would most likely have passed unnoticed.**

This is about our tests. It does not show that whales answer, and no verdict of a page changes.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2806](https://github.com/DenisSergeevitch/whales2human/pull/2806) · 25 December 2026 · [plan, public before the score](../../experiments/planted-answer/plan.md) (`1c272d980`, mended twice, last in `1b10b3015`, see [below](#what-went-wrong-on-the-way)) · [table of all pages](../../experiments/planted-answer/pages.csv) · [output](../../experiments/planted-answer/output.txt) · [later checks](../../experiments/planted-answer/after.txt)

## What was done

**The answer.** *In time:* after a coda that the other whales would have left without a call for 4 seconds, the next coda of another whale is moved to start 2 to 4 seconds after it. *In kind:* the next coda of another whale gets the rhythm of the one before it. Nothing is added or taken away.

**The sham.** As many codas are moved by as many seconds, or get the same rhythms, but at random moments. A test *sees* the answer if it says yes in at least 4 of 5 tables with the answer and in at most 1 of 5 with the sham.

**The pages.** 492 pages name a program with a published command on these tables. We shuffled them and took 63 in that order: every page about calls between whales among the first 130, then, up to place 250, only those that ask what we planted. No page was picked for its result.

| Of the 35 pages that ask if another whale's coda changes when, or like what, a whale calls next | |
| --- | ---: |
| Scored | **22** |
| Say yes already on the real tables, so a plant can tell nothing | 6 |
| Stop, because the program insists on the published counts | 2 |
| Not run: too slow, or data that we do not hold | 5 |

The six that say yes find that whales start codas together, that one seldom starts just after another, and one likeness of rhythm. Their pages explain why this is not yet an answer.

## Result

Tests that see the answer, by their own full rule:

| Kind of test | Tests | 1 in 10 | Largest size |
| --- | ---: | ---: | ---: |
| When does the other whale call? | 6 | 0 | 0 of 5 |
| Which type, how many clicks, how long, how regular? | 7 | 0 | **2** |
| The same tempo or the same gaps? | 9 | 0 | 0 |
| **All** | **22** | **0** | **2 of 21** |

| Planned prediction | |
| --- | --- |
| 1. At one in ten, mostly deaf | **Held.** 0 of 22 |
| 2. Also if only the main comparison of each page counts, without its extra guards | **Held.** 2 of 20 |
| 3. At the largest size more than half see it | **Failed.** 2 of 21 |
| 4. At most one page is fooled by the sham at one in ten | **Held.** One, [floor-holding](../failed/floor-holding.md) |
| 5. Of the pages with a narrower question, fewer than one in five see it | **Held.** 0 of 16 |

The page fooled by the sham asks if a whale that keeps calling silences others. On the real tables it stops just short of a yes, so any stir pushes it over.

**The most sensitive tests.** Yes answers of 5 tables with the answer / of 5 with the sham:

| Test | Full rule, 1 in 10 | Full rule, largest | Main comparison alone, 1 in 10 | Alone, largest |
| --- | ---: | ---: | ---: | ---: |
| [Is a regular coda answered with a regular one?](../failed/regularity-following.md) | 2 / 0 | **5 / 1** | **5 / 0** | 5 / 1 |
| [Does the type of a coda tell the type of the reply?](../failed/cross-transition.md) | 0 / 0 | **5 / 0** | 1 / 1 | 5 / 0 |
| [Do whales call faster in turn than alone?](../failed/turn-speed.md) | 0 / 0 | 0 / 0 | **4 / 1** | 1 / 0 |
| [When a whale lengthens its coda, does the reply lengthen?](../failed/change-following.md) | 0 / 0 | 0 / 0 | 0 / 0 | 5 / 0 |
| [Does the reply move towards the caller's number of clicks?](../failed/count-direction.md) | 0 / 0 | 0 / 0 | 1 / 0 | 5 / 0 |

## Why they miss it

- **Three could not have said yes, whatever the whales did.** [Quiet-recruit](quiet-recruit.md), [coda-1095](coda-1095.md) and [twin-start](twin-start.md) never reach the number of cases that their own plans ask for. They say so themselves.
- **Many look elsewhere, in my reading.** They ask if a *change* of tempo is followed, or if one sort of coda works better than another. A plain answer to any coda hardly moves such a score. That is no fault of the page. It means that "not shown" there says nothing about plain answers.
- **Some are stopped by a hard rule.** T-264 finds the answer at p = .001 to .042 in all five tables, but its series of 21 tests asks for .0024.
- **Some cannot tell the answer from the sham.** In [coda-context](../failed/coda-context.md) the main comparison says yes in 5 of 5 tables with the answer and in 5 of 5 without. Its guard, the caller's *later* coda, stops both.

## The yardstick

Our two tests ask only: does another whale start 2 to 4 seconds after a coda more often than when each whale's calls are turned round the recording? And does a whale take over the type that it has just heard more often than with time running backwards?

| Table | Time: yes in | Kind: yes in |
| --- | ---: | ---: |
| Real | no | no |
| Answer to about 1 in 30 | 0 of 5 | 0 of 5 |
| **About 1 in 10** | **5 of 5** | **5 of 5** |
| Sham of that size | 0 of 5 | 0 of 5 |
| Made-up worlds without a link | 6 of 200 | 0 of 200 |

**It is a generous yardstick,** built by those who hid the answer. [Checked after the score](../../experiments/planted-answer/window.txt): with a window of 1 to 3 seconds the time test misses all five, with 0 to 5 it finds three, and with 3 to 6 it says yes to everything, the real table and the sham included. Nobody knows beforehand when a whale would answer. At the largest size the time test is also fooled by 3 of 5 shams.

**It does not show that real whales lack such answers.** On the real tables other whales start *less* often after 2 to 4 seconds than chance (681 against 790). A real answer could hide in that gap.

## Other shapes of an answer

*Chosen after the score, only on the pages that ask for an answer. Shams were run only where the answer was found.* Both exist because the planned answer is open to attack: some pages look at the first second or two, and a whale cannot copy a coda that it has not heard to the end.

| Answer | About one coda in | Tests that see it, full rule | Which |
| --- | ---: | ---: | --- |
| 0.3 to 1.5 s after the start of a coda | 10 | 0 of 6 | turn-speed says yes in 2 of 5. By its main comparison alone in 5 of 5, sham 0 |
| | 6 | **1 of 6** | [turn-speed](../failed/turn-speed.md), 4 of 5, sham 0 of 5 |
| A copy only by a whale that starts after the coda has ended | 9 | **1 of 16** | [cross-transition](../failed/cross-transition.md), 4 of 5, sham 0 of 5 |
| | 6 | 1 of 16 | [regularity-following](../failed/regularity-following.md), 5 of 5, no sham run |

So the main result stands for these shapes too, with one exception each. The page on the pace of turns says itself that its ratio grows only when whales click almost together, and cannot show later replies. Both halves are true here: it finds the early answer and misses the later one.

**Use first on new data:** turn-speed for quick answers, cross-transition and regularity-following for likeness, and a plain count of starts after a coda with the window fixed before. Together they cover what each one misses.

## Beside other pages

| | Says | Together with this page |
| --- | --- | --- |
| [T-1467](fair-chance.md) | At most a third of 49 failed whale tests could have found an effect of plausible size | We ran the programs. For a plain answer to one coda in ten it is fewer still |
| [T-2103](reply-power.md) | 16 of 20 linked tests could find a link of the size .3, or rule it out | **No contradiction.** There each test got the link that *it* looks for. Here all got the same plain answer. T-264 is in both |
| [T-1278](../failed/listener-power.md) | Four tests of tempo see a planted pull of one half | The same difference |
| [T-2779](https://github.com/DenisSergeevitch/whales2human/pull/2779) | With their dates 9 of 44 tests could see a link half as strong as in geese | Worked out from printed counts, for each test's own question |
| [T-2642](https://github.com/DenisSergeevitch/whales2human/pull/2642), [T-2763](https://github.com/DenisSergeevitch/whales2human/pull/2763) | How large a hidden effect on the next *move* can be. How strong such links are in baboons | Here only answers in sound |

**New here:** one answer on one scale for many published programs, on the real whales with their runs and gaps, with a sham beside it. I found no such run in this project. A short search on the web found none for tests of animal calls either.

## Limits

- **22 tests on the same few whales and 14 days.** The range of 0 to 15% is for pages like these, not for all listener tests. Pages about movement were not touched.
- **The labels and rules were read by one agent.** Which page "asks this" and what its rule for a yes is, is my reading, public before the runs. On the real tables it gives the published verdict for each page scored here. For [fourth-cross](fourth-cross.md), which asks a narrower question, it says yes and the page says open, because I left out the 2018 recordings. A second reader is missing.
- **Three shapes of answer.** Real answers may be slower, come from some whales only, last longer than one coda, or sit in movement.
- **A copy could start too early.** In the planned plant "in kind" a whale could copy a coda that had not ended yet. The [other shapes](#other-shapes-of-an-answer) mend that.
- Two programs that stop on changed tables ([dominica-order-gap](../failed/dominica-order-gap.md), [onset-and-form](../failed/onset-and-form.md)) stay unknown.

## What went wrong on the way

The plan was public at `1c272d980`. The first runs then stopped with error messages that showed two faults in our plant: some codas were moved in one table and not in the other, and a few broken codas were copied. We mended both, said so in the plan (`1b10b3015`), and threw the affected runs away. No result had been read. The scored runs are those of the mended plant.

## What next

**A new listener test should first find a hidden plain answer in its own table, at a size that it states.** [plant.py](../../experiments/planted-answer/plant.py) writes such a table and its sham in a second. Which tests to start with stands [above](#other-shapes-of-an-answer).

## Replay

[Commands and versions](../../experiments/planted-answer/plan.md#replay). The runs took about four hours, one at a time. Data: [S01](../../SOURCES.md#s01-dominica-dialogues) and [S19A](../../SOURCES.md#s19a-retagged-deployment), collected by the Dominica Sperm Whale Project and Project CETI and retagged by Assayag and colleagues. Credit for each test belongs to the owner of its page. The [runner](../../tools/rerun.md) is T-2643.
