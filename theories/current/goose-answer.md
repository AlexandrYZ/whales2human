# T-2755 · The neighbour that answers a goose usually flies with it, the silent one usually stays

**Yes, for the goose standing next to the caller.** When a greylag goose called to fly and left, a neighbour that was neither mate nor family went along in **22 of 28 cases if it had answered, and in 5 of 32 if it had stayed silent**. With the number of other callers held equal that is 50 points more (24 to 74, p .002). The planned rule says yes.

**Undecided for the second question.** Among unrelated birds that all gave the common call, those that added the loud call flew more often than the others at the same departure, by 11 points (1 to 20). But p is .055 and our limit was .025.

**What it does not show.** The answer *foretells*. It may not *cause* anything: a goose that has already decided to go may call because of that. The table has no times for single calls, so we cannot look at what the neighbour did just before it called. And this is about geese. It says nothing about whales by itself.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2755](https://github.com/DenisSergeevitch/whales2human/pull/2755) · 24 December 2026 · [plan, public before the score](../../experiments/goose-answer/plan.md) (`1598af22a`) · [output](../../experiments/goose-answer/output.txt) · [checks after the score](../../experiments/goose-answer/after.txt) · [replay](#replay)

## Why geese

The project asks whether a sound tells what another whale does next. For whales we seldom know who called, who heard it and who then moved. In a flock at Grünau in Austria every goose has a name, the call comes before the act, and the act is plain to see.

Dina Mostafa filmed 651 attempts to fly on 30 dates in autumn 2021. She and her colleagues [showed](https://doi.org/10.64898/2026.10.26.761644) that attempts with more callers succeed more often and draw bigger flocks. The field work, the videos and [the table](https://doi.org/10.5281/zenodo.17691992) are theirs (Mostafa, Adreani and Briefer; preprint by Mostafa, Briefer, McElligott and Adreani, not yet peer reviewed). They count flocks. We ask about **one named bird**: is the goose that answered the goose that flew?

Geese have two calls for this. The **common call** is a cackle, "I want to move". The **loud call** is a single louder note that some birds add shortly before take-off.

## Result

| | With the answer | Without | Extra share that flew, other things held equal | p | Verdict |
| --- | ---: | ---: | ---: | ---: | --- |
| **A. Nearest neighbour: answered or silent** (60 records, 21 dates, 43 birds) | **22 of 28 flew (79%)** | **5 of 32 (16%)** | **+50 points (24 to 74)** | .0017 | **yes** |
| **B. Birds that answered: loud call too, or common call only** (598 records, 30 dates, 124 birds) | 54 of 93 (58%) | 226 of 505 (45%) | +11 points (1 to 20) | .055 | **undecided** |

Mates, family and birds that usually fly with the starter are left out of both. They go along nearly always: beside a starter that flew, 248 of 256 did, 17 of the 20 silent ones included. Among them a call has almost nothing to tell.

## Can something else explain the first line?

The first four rows were planned. The others were chosen after the score.

| Other explanation | Check | Extra share that flew |
| --- | --- | ---: |
| Some geese call much and fly much | Habit on other dates held equal | +50 points, p .002 |
| | Habit in place of today's answer | −32 points (−79 to +37), no help |
| Only departures with every flier named count | Unnamed fliers allowed: 39 of 48 against 9 of 46 | +54 points, p .0005 |
| Several neighbours were named at once | Only one neighbour named: 11 of 14 against 1 of 21 | +62 points, p .006 |
| A big flock takes everybody along | Number of other birds that flew held equal | +48 points, p .003 |
| Long attempts give time to answer and to join | Length of the attempt held equal | +50 points, p .002 |
| They are hidden companions | Only neighbours with their own named mate, or called "Unrelated" in the table: 9 of 12 against 2 of 14 | +58 points, p .009 |
| | Without 4 cases that the note of the same day calls a pair, a family or two unpaired birds: 18 of 24 against 5 of 32 | +47 points, p .002 |
| It is about which birds they are | The same 7 birds with and without an answer: 8 of 11 against 1 of 8 | up in 5, down in none |
| Answers of birds that stayed were not noted | With no link at all, 78% of them would have to be missing | cannot be ruled out, but it is a lot |

The people who noted the calls from video also knew who flew. That is the weak point no recount can remove. Made-up flocks show its size: if 40% of the answers of stayers go unnoted, our rule gives a false yes in one try of four.

**Where the neighbour's own companions went matters too** *(after the score)*. In 14 cases a companion of the neighbour flew, and then the neighbour always flew, two silent ones included. In the other 46 it was 10 of 16 against 3 of 30.

## An answer from further off promises less

*After the score.* Of the unrelated birds that gave the common call, the nearest neighbours flew in 19 of 25 cases. All other birds that gave it flew with that flock in 216 of 497, **less than half**. So "a goose that answers goes along" holds for the bird beside the caller, not for any voice in the flock. We do not know why. Birds further off may be answering another goose, or getting ready for a later flock.

Of birds that gave the common call and stayed, those with the loud call left at the next departure in 26 of 38 cases, the others in 126 of 267. Compared at the same departure, the difference is not clear (+6 points, −16 to +26).

## How this stands beside the whales

One number can be compared: how much of the error of a forecast goes away once the other animal's signal is known.

| | Squared error taken off |
| --- | ---: |
| Geese, unrelated neighbour of a starter that flew: did it answer? | +23% (−9 to +50) |
| Geese, every named neighbour in every attempt, companions and failures too: did it answer? | +15% (+7 to +22) |
| Beaked whales known to dive in step: did a companion just move? ([T-2544](../failed/companion-gain.md)) | +59% |
| Sperm whales: did a companion just move? ([T-2544](../failed/companion-gain.md), trained as its plan says) | +0.5% (−1.5 to +2.6) |

Read this with care:

- **The range of the first line includes zero.** The gain is there on 15 of 21 dates, but one date with five records goes strongly the other way. That the *shares* differ is much surer than how many forecasts it improves.
- The second line mixes in what we took out of the test. Attempts with answers succeed more often, for all birds.
- The whale lines are about **moves, not calls**, and a whale's own dive clock is already right in about 85 of 100 cases. For the geese we know no such clock, so there is more error left to take off.

**How much data does it take?** The difference is huge, and still we needed days. Drawing dates at random, 8 dates with about 25 such neighbours showed it in 37% of tries, 10 dates in 62%, 15 dates with about 43 neighbours in 98%. And those 60 records are all that 651 filmed attempts gave: most neighbours are companions, and in many flocks not every bird was named. With five dates or fewer this test cannot reach p < .05 at all. A whale study with a dozen named, unrelated listeners would miss even a link of this size.

## The second question

The program found +11 points, below the size it can see well (17 points in about 70% of made-up flocks). Two planned rows without a vote are stronger. Held against the bird's own habit it is +18 points, p .007. For the same bird with and without the loud call it is +17 points, p .0002. Birds that use the loud call often on other dates went along *less*. So today's loud call may tell something once we know how loud that bird usually is. That is a lead for new data, not a result: the vote was fixed before, and it says undecided.

## Limits

- One flock, one autumn, one main observer. Tame geese that are fed twice a day.
- "Silent" means *not listed as a caller*. For the nearest neighbour, filmed beside the starter, this is a fair guess. For birds further off it is not. We counted them after the score (243 of 522 named callers flew, 81 of 6,948 not named, `after.txt`, row 9) and draw nothing from it.
- p depends on how chance is drawn. Whole dates given a random sign: .0017, two-sided. Answers shuffled among the neighbours of the same date, after the score: .009, one-sided.
- Test A looks only at starters that did fly. Of 7 unrelated neighbours in failed attempts 2 had answered.
- The preprint says that all identified fliers gave the common call. In its table 26% of the fliers that were neither starter nor neighbour are in no list of callers. We use the table.
- We typed 66 corrections of misspelt names. A second count that looks for the typed names in the typed lists gives the same 22, 6, 5 and 27.
- Nobody but the author's own agent has checked this page yet.

## What next

For geese: the times of the calls. Nine sample videos lie in the same archive, too few for a test. With times one could see whether the neighbour turns, or walks towards the starter, before it answers. For whales: count only listeners that are not the caller's steady companions, and first ask how many of them there are.

## Replay

Download `Flight_masterfile.csv` from [Zenodo 17691992](https://doi.org/10.5281/zenodo.17691992) (CC BY-ND 4.0, SHA-256 `b8349ffca7a9…`, checked by the program). Python with numpy, a few seconds each:

```sh
cd experiments/goose-answer
python3 -I goose.py Flight_masterfile.csv count
python3 -I goose.py Flight_masterfile.csv score    # output.txt
python3 -I after.py Flight_masterfile.csv goose.py # after.txt
python3 -I goose.py Flight_masterfile.csv trial 400 # trial.txt, some minutes
```
