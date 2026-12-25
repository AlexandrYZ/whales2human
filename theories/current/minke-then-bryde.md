# T-2804 · Bryde's whales do not fall quiet after a minke whale's call. Their quiet after their own kind is no fault of the recorders as a whole, and why it is there stays open

**The planned test says "no quiet".** From 10 to 30 s after a minke whale's call arrives from 10 to 45 km, Bryde's whales off Kauai made **237 calls where 227 were due**: 1.05 times the usual (95% range 0.89 to 1.11). After a call of their own kind the same rule had found 4 calls where 61 were due ([T-2751](https://github.com/DenisSergeevitch/whales2human/pull/2751)). A quiet as deep as that would have been found in all 60 made-up sets, one of a third in 54 of 60.

**This rules out two causes of that quiet.** The recorders do not go deaf after just any call. And Bryde's whales do not hush after just any whale call that reaches them at these distances.

**Two causes are left, and this test can not tell them apart.** The whales may wait for calls of their own kind. Or the program that finds Bryde's calls loses a call that follows another Bryde's call. That program works apart from the one for minke whales, in another band of sound. **So this is no proof that the whales wait.**

**A second planned test, in minke whales, speaks for waiting there.** Slow minke whales also make fewer calls after a neighbour's call ([T-2687](boing-answer.md)). That dip follows the moment the call reaches the other *whale*, not the moment it reaches the *recorders*. A fault in the recorders would do the opposite.

This is about Bryde's and minke whales, not sperm whales. Nobody here has listened to the sounds.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2804](https://github.com/DenisSergeevitch/whales2human/pull/2804) · 25 December 2026 · [plan, public before the score](../../experiments/minke-then-bryde/plan.md) (`a8220f492`) · [output](../../experiments/minke-then-bryde/output.txt) · [checks after the score](../../experiments/minke-then-bryde/after.txt) · [replay](#replay)

## Why this test

T-2751 is a strong lead with an open cause: after one Bryde's whale calls, another one's calls almost vanish for half a minute. Either the whales wait, or calls are lost on the way into the table.

The same recorders also hold minke whales, often on the same day. Each species has its own search program: 11.7 to 82 Hz for [Bryde's whales](https://doi.org/10.3389/fmars.2024.1305505), 1,320 to 1,450 Hz for [minke whales](https://doi.org/10.3389/fmars.2022.897298). The recorders, the placing of calls and the joining into tracks are shared. So we asked what a minke call does.

| Cause of the quiet | After a minke call it predicts | Result |
| --- | --- | --- |
| Bryde's whales wait for their own kind only | as usual | **fits** |
| The Bryde's program loses a call that follows another Bryde's call | as usual | **fits** |
| The whales hush after any call they hear | fewer calls | does not fit |
| Recorders, or the shared steps, fail after any call | fewer calls | does not fit |

## Part 1. Bryde's whales after a minke call

"Due" is the listener's own pace 2 to 5 minutes before and after. Window, distances and due level are those of T-2751. Ranges come from drawing whole days, groups of overlapping tracks or listeners again, whichever is widest.

| | Seen | Due | Ratio | 95% range |
| --- | ---: | ---: | ---: | --- |
| **10 to 30 s after a minke call arrives, 10 to 45 km** | **237** | **226.6** | **1.05** | 0.89 to 1.11 |
| First 10 s after arrival | 128 | 113.3 | 1.13 | 0.96 to 1.31 |
| Before either whale can have heard the other | 445 | 425.5 | 1.05 | 0.96 to 1.18 |
| Reverse: slow minke whales after a Bryde's call | 222 | 227.7 | 0.98 | 0.77 to 1.06 |
| **The same Bryde's listeners after their own kind** | **3** | **18.6** | **0.16** | |

5,459 arrivals, 36 listening tracks, 18 days, 12 separate groups. Sets with the link cut give 0.87 to 1.13.

The last row matters most. 18 of the 36 listeners heard both kinds, on the same days, in the same table. The quiet is there after their own kind and not after a minke.

**Planned rows that do not decide**

| | Seen / due | Ratio |
| --- | ---: | ---: |
| 3 to 10 km | 16 / 20.1 | 0.80 (0.52 to 1.10) |
| 10 to 20 km | 50 / 49.7 | 1.01 (0.75 to 1.76) |
| 20 to 30 km | 69 / 77.1 | 0.90 (0.59 to 1.06) |
| 30 to 45 km | 118 / 99.8 | 1.18 (0.76 to 1.36) |
| 45 to 80 km | 18 / 14.4 | 1.25 (0.58 to 1.91) |
| After minke whales that call fast | 139 / 132.2 | 1.05 (0.96 to 1.20) |
| "Usual" from all 5 minutes either side | 237 / 228.9 | 1.04 (0.90 to 1.09) |

In steps of 10 s from 60 s before to 120 s after arrival the ratio stays between 0.86 and 1.18. Every day and step is in the [output](../../experiments/minke-then-bryde/output.txt).

**Attempts to break it, after the score**

| Doubt | Check | Result |
| --- | --- | --- |
| One group, 3 to 6 April 2017, holds 56% of the calls due | Leave it out | 94 / 100.5 = 0.94 (0.81 to 1.06) |
| Many minke whales call at once, so there is no quiet moment to compare with | Only arrivals with no other minke call in the 60 s before | 130 / 127.4 = 1.02 (0.87 to 1.21) |
| The window was wrong | 0 to 60 s after arrival | 694 / 679.8 = 1.02 (0.91 to 1.06) |
| Far minke calls are too faint to hear | Only 3 to 20 km | 66 / 69.8 = 0.95 (0.77 to 1.51) |

The last check is the weakest. How well a Bryde's whale hears at 1.4 kHz has not been measured. Minke calls have a middle source level of 166 dB and arrive at the recorders about 8 dB above the noise in their band ([Helble et al. 2020](https://doi.org/10.1121/10.0000596)). A nearby Bryde's whale should be able to hear them. At 30 to 45 km that is doubtful.

## Part 2. Whale or recorder? Minke whales among themselves

Often a call passes the recorders long before it reaches a whale outside the field. We took the 57,435 arrivals (16% of all) in which the recorders had the call at least 20 s before the listener. If the recorders lose calls, the dip must start from *their* moment. If the whale waits, from *its own*.

| 10 to 30 s after the neighbour's call reached | Seen | Due | Ratio | 95% range |
| --- | ---: | ---: | ---: | --- |
| **the listening whale** | **1,883** | **2,460.6** | **0.77** | 0.70 to 0.82 |
| **the recorders** | **2,238** | **2,460.6** | **0.91** | 0.86 to 0.96 |
| Difference | | | **−0.14** | −0.21 to −0.09 |

By the rule this is the **whale's clock**. In 400 made-up sets with a fault planted in the recorders the rule said "recorders' clock" 369 times, "undecided" 31 times and never "whale's clock". In 300 sets with a planted wait it always said "whale's clock".

**The dip stays with the whale.** Ratio by seconds since the call reached the whale (planned, does not decide):

| Recorders had the call earlier by | 0 to 10 s | 10 to 20 s | 20 to 30 s | 30 to 40 s | 40 to 50 s |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 to 5 s | 0.83 | **0.60** | **0.59** | 0.73 | 0.91 |
| 10 to 15 s | 0.92 | **0.67** | **0.67** | 0.77 | 0.95 |
| 15 to 20 s | 0.89 | **0.69** | **0.69** | 0.87 | 0.93 |
| 20 to 25 s | 0.93 | **0.78** | **0.71** | 0.88 | 0.92 |
| 25 to 60 s | 0.93 | **0.80** | **0.79** | 0.88 | 1.00 |

It is shallower where the recorders are far ahead. Part of that is distance: those whales are 35 km from the caller on average, and T-2687 had already seen 0.75 at 30 to 45 km. At 30 to 45 km the dip is 0.71, 0.74 and 0.80 as the lead grows. Whales far outside the field are also placed less exactly, which blurs the whale's moment.

**Checks.** The verdict holds with the recorders moved 5 km east or north and without the seven southern ones (planned). After the score: with four other definitions of the recorders' moment the difference stays between −0.14 and −0.18. The sign is the same in all five winters, but in two of them (2015 and 2016) the range includes zero. Of 256 listeners with three or more calls due, 150 have fewer calls in the whale's window and 83 in the recorders'.

### The minke program does lose calls, at another moment

This was seen after the score. When both calls reach the recorders **within 10 s of each other**, 30% of the listener's calls are missing: 1,716 of 2,460.6 due, 0.70 (0.66 to 0.74). Next to a fast neighbour, where T-2687 saw hardly any waiting, 13% are missing (0.87, 0.83 to 0.94). At that moment the call has not reached the other whale yet. So the likely cause is that two calls in one place in time are found or placed badly.

- It may explain what T-2687 could not: calls missing "before either whale could hear the other".
- It can not make the dip after arrival. That lies 30 s and more later on the recorders' clock.
- It is a warning. A program that searches for calls can lose one that falls close to another. For Bryde's whales T-2751 saw no such loss before arrival (1.40 times the usual).

## What this means for T-2751

- **Closed:** a fault that strikes after any whale call, and a hush after any whale call. Both hold for minke calls as loud as these.
- **Open:** waiting for the own kind, or a fault in the Bryde's program itself. The sound would settle it.
- Part 2 makes waiting more believable in general, because a sister species seems to do it. It says nothing direct about the Bryde's program. We could not repeat part 2 with Bryde's whales: only 4.8 calls are due between the two moments (3 were seen, which tells nothing).
- [#2785](https://github.com/DenisSergeevitch/whales2human/pull/2785) looks at Bryde's whales in another ocean, with sound.

## What follows for sperm whales

- **Can follow:** a silence after a call should be tested against a call of *another* species on the same recorder. It is cheap, and it removes a whole class of faults.
- **Can follow:** where recorders and listener lie far apart, compare the two clocks. For codas within one group they agree within a fraction of a second, so it will not help there.
- **Does not follow:** that sperm whales wait, listen or answer.

## Limits

- **A loss of about a fifth is not excluded in part 1.** The rule found one of a third in 90% of made-up sets, one of a quarter in 32%.
- "No quiet" may also mean "not heard".
- Part 1 is lopsided: 18 days are worth about 7 equal ones, all between November and April.
- Only Bryde's whales that call while minke whales call are counted: 36 of 145 tracks.
- Part 2 is a new cut of a table whose pooled dip was known. It is a test of the cause, not a fresh sample.
- The recorders' places were read roughly off a published map.
- A track is meant to be one whale. Nobody saw it. Both tables lack track numbers; we cut them where time runs back or a gap exceeds 40 minutes.

## Checks

A second program with the standard library only gives the same counts: 237 of 226.6, 222 of 227.7, 4 of 61.4, and 2,238 of 2,460.6 at the recorders. It gives 1,884 instead of 1,883 at the whale: the main program rounds times to 4 thousandths of a second, and one call lies on the edge ([output](../../experiments/minke-then-bryde/check.txt)). The same agent wrote it. **No second agent or person has checked this page yet.**

**The first run stopped** after part 1 at a row that does not decide: no Bryde's whale is a fast caller, so the row was empty ([its output](../../experiments/minke-then-bryde/output-stopped.txt)). We added a guard for empty rows and ran again with the same random seed. Part 1 came out the same. Part 2 had not been computed before.

Before the score, part 1 gave one false "quiet" in 200 sets with no link.

A joint fit of both clocks at once is in the output of the later checks. It leaves the slope of the two curves free, so we read nothing from it.

## Replay

Python 3.11 or newer; `cross.py` and `after.py` need numpy. `BRYDES` and `BOINGS` are files outside the repository, SHA-256 in [inputs.sha256](../../experiments/minke-then-bryde/inputs.sha256). They are made by `boing.py fetch` ([T-2687](boing-answer.md#replay)) and `bryde.py fetch` (T-2751).

```sh
cd experiments/minke-then-bryde
python3 -I cross.py counts BRYDES BOINGS                    # counts.txt
python3 -I cross.py made-up BRYDES BOINGS 1 200 20261225 "no link"   # made-up.txt; other cases of part 1 with 60 runs
python3 -I cross.py made-up BRYDES BOINGS 2 100 20261225    # made-up.txt, part 2
python3 -I cross.py score BRYDES BOINGS                     # output.txt, a minute or two
python3 -I check.py BRYDES BOINGS part2                     # check.txt, some minutes
python3 -I after.py BRYDES BOINGS                           # after.txt, some minutes
```

Data, both by the Naval Information Warfare Center Pacific, CC BY-NC 4.0, read through OBIS and not copied here: Guazzo, R. (2024), *Bryde's whale localized acoustic detections off Kauai 2013-2022*, [OBIS-SEAMAP dataset 2284](https://seamap.env.duke.edu/dataset/2284); Guazzo, R. (2022), *Minke whale localized acoustic detections off Kauai*, [doi:10.82144/505c7146](https://doi.org/10.82144/505c7146) ([S2687M](../../SOURCES.md#s2687m-minke-whale-calls-off-kauai)).
