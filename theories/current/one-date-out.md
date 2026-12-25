# T-2824 · Which of our findings fall when one recording day is taken away?

[#2824](https://github.com/DenisSergeevitch/whales2human/pull/2824) · @NikitaZhidkov with Claude Code (Opus 5.6) · 25 December 2026 · audit on reused recordings · [plan](../../experiments/one-date-out/plan.md) · [replay](#replay)

**One day holds a third of our main tables of sperm whale calls. Without it 24 of 30 findings keep their verdict and 6 lose it. That is no more than after an even cut of the same size, which costs 4 to 9.** In none of the six does the effect go away: two thirds or more of it is left. What they lose is the number of cases or the width of a margin.

**By the rule fixed in advance the answer for that day, 2 March 2015, is "undecided".** Five of the 26 findings that could be read by the plan (19%, range 9 to 38%) fall without it and stay after most even cuts. I had predicted a clear "the record does not lean on it". For the next two days that is the verdict: 1 of 28 rests on 31 March 2015 and 1 of 28 on 26 March.

**One finding that we can name with some certainty rests on 2 March, and by a hair:** that [joint starts are not made by clicks marked twice](double-marks.md). Its page says so itself.

This is about our records. It says nothing new about whales.

## Why it matters

A *coda* is a short pattern of clicks that sperm whales use as a call. Most of our work on codas reads two tables from Dominica, [S01](../../SOURCES.md#s01-dominica-dialogues) and [S19A](../../SOURCES.md#s19a-retagged-deployment), with the same whales on the same 14 days. 1,270 of the 3,933 codas come from one whale's recorder on one day. A finding that needs this day could be one family's mood. But any test gets weaker with a third less data, so a lost verdict alone proves nothing.

## What we did

We took 32 standing findings: 7 pages in `discoveries` and 25 in `theories/current` that say yes, on these tables, with a program that runs in under a minute. We ran each program again, with

- **the day gone:** all codas of 2 March (32% of the codas), of 31 March (16%) or of 26 March 2015 (11%),
- **an even cut:** about as many codas gone, the same share from each of the 14 days, in whole conversations. Six different cuts for each day.

Then we read the verdict by **the page's own written rule**. "Rests on the day" means: no without the day, yes in at least five of the six even cuts.

## Result

| Day taken away | Findings read | Verdict lost | Lost in the six even cuts | Rest on the day | Rule of the plan |
| --- | ---: | ---: | --- | ---: | --- |
| **2 March 2015** | 30 | 6 | 9, 6, 6, 7, 5, 4 (mean 6.2) | 5 | **undecided** |
| 31 March 2015 | 30 | 5 | 6, 5, 3, 3, 1, 3 (mean 3.5) | 1 | does not lean on it |
| 26 March 2015 | 30 | 2 | 3, 3, 4, 1, 0, 2 (mean 2.2) | 1 | does not lean on it |

*The verdict of the plan was read on 26, 28 and 28 findings. After the score I mended the reading of four programs that print less when few cases are left ([below](#what-went-wrong)). That gives the 30 of this table and changes no word in its last column. The comparison with the even cuts in the fourth column was also added after the score.*

An even cut that plays the day by chance is called "rests" in 2.0% of 492 trials, so one or two of the seven could be luck.

**The size of the effects hardly moves.** The median finding keeps 103% of its effect without 2 March, and 98% and 99% without the other two days.

### The findings that lose their verdict

"20 more" are further even cuts, made after the score for the findings that rest on a day.

| Finding | Without | Effect left | What fails | Even cuts that keep it: 6, 20 more | |
| --- | --- | ---: | --- | ---: | --- |
| [Joint starts are not made by double marks](double-marks.md) | 2 March | 99% | A range from 1.46, the rule wants above 1.5 | 6, 20 | **rests on it** |
| [A slowdown near the end](../../discoveries/closing.md), Dominica part | 2 March | 90% | 18 cases, the rule wants 30 | 5, 16 | on the line |
| [The same in the other table](../../discoveries/closing-retagged.md) | 2 March | 90% | 17 cases, the rule wants 30 | 5, 16 | on the line |
| [After a joint start the companion calls next less often](after-overlap.md) | 2 March | 97% | Its range now reaches zero (−1.17 to +0.15) | 5, 10 | thin after all |
| [After a coda few deep dives start](next-move.md) | 2 March | 66% | p = .038, the rule wants .025 | 5, 9 | thin after all |
| [Depth helps to forecast the "vowel" of a call](spectrum-depth.md) | 31 March | 44% | Gain on 3 dates, the rule wants 4 | 5, 18 | **rests on it,** or on its number of days |
| [Whales turn less around a call](stillness.md) | 2 March | 138% | One more date may not be left out | 0 | thin |
| [Alike because of the stage of the dive](setting-dive.md) | 26 March | 74% | Share .92, but its range starts at .31, the rule wants .5 | 5, 17 | **rests on it** |
| The same | 31 March | 98% | The same range, from .39 | 4 | thin |
| [After a coda few deep dives start](next-move.md) | 31 March | 68% | p | 2 | thin |
| [An opening in between helps the forecast](uneven-return.md) | 31 March | 60% | 5% gain wanted | 4 | thin |
| [Roles and arrival differences](role-arrival.md) | 31 March | 221% | Only one date with enough pairs | 4 | thin |
| [Codas come just after leaving the surface](hush-then-call.md) | 26 March | 77% | p | 3 | thin |

*Thin* means: it cannot lose that many codas, whichever they are.

- **The two slowdown rows are one finding in two tables.** Only the count of cases falls below the smallest number that its rule asks for. The forecast itself does as well as before (17 of 18 right, 11.2 expected). The Pacific part of that discovery does not use this day.
- **Other whole days in place of 2 March** (three draws): the double marks finding stays each time, the slowdown falls each time, the other two sometimes. In place of 31 March, the vowel finding falls each time: it has only six dates.

### These 20 keep it without each of the three days

[Gap order](../../discoveries/closing-gap-order.md) and [smooth cut](../../discoveries/smooth-cut.md) at the end of a call · [the fourth click](../../discoveries/fourth-click-dominica.md) and [its later rhythm](../../discoveries/fourth-click-tails.md) · [five clicks and a long dive](../../discoveries/dive.md) · [caller's depth](caller-depth.md) · [tempo of recordings](tempo-weights.md) · [pulse direction](pulse-direction.md) · [scale of agreement](agreement-scale.md) · [alternating voices](alternating-voices.md) · [companions' even calls](companion-regular.md) · [close starts](pre-pair-onset-grid.md) · [idle roles](idle-roles.md) · [the longer role](coda-1389.md) · [what an exchange tells](exchange-state.md) · [equal gaps](tempoalias.md) · [a pause on two tags](pause-across-tags.md) · [the first click's pulse](opening-pulse-pair.md) · [the call for the way down](way-down.md) · [dependence between voices](voice-dependence.md).

Some of these are thin as well: way-down keeps its verdict in only 1 of 6 even cuts of a third of the codas, smooth-cut in 2.

## What a reader can take from it

1. **"It is all one day" is not true of most of these findings.** The largest day weighs less in them than in the tables, probably because many pages here give each date one vote.
2. **Many verdicts are thin.** An even cut of a third of the codas costs about a fifth of them. That is a reason for new recordings, more than for doubt about one day.
3. **Leaving a day out of the score is not the same as not having it.** The page on [the next caller](after-overlap.md) prints its result without 2 March, and it holds (−0.66, −1.20 to −0.12). There the day is still used to learn how fast whales call. When it is gone from that step too, the range reaches zero.

## Already on the pages

Fourteen of these programs print their main number without 2 March or without each date, and for that part the credit is theirs. In eight I compared, the number is the same as ours. The page on double marks also says that its verdict without that day is undecided. New here are the whole rule on the smaller table, and the even cut beside it.

## Predictions

| Predicted | Came out |
| --- | --- |
| 2 March: the record does not lean on it | **Not met.** Undecided |
| More findings rest on 2 March than on the other two days together | Met, 5 against 2 |
| At most 2 rest on each of the other two days | Met, 1 and 1 |
| Falls come mostly from too few cases or a wider margin, with half or more of the effect left | Met, 10 of the 13 falls above. Half or more is left in 12 |

## What went wrong

- **Before any result was read,** four programs had to be mended or set aside, because they fall over a day without codas or join a table by line number. [Noted in the plan](../../experiments/one-date-out/plan.md#notes-added-before-any-result-was-read).
- **After the score,** four pages counted as "not read" turned out to be readable. Their programs leave out a line when too few cases are left. Read as "condition not met", all four hold without 2 March: 5 of 30, 17% (7 to 34%). Still undecided.
- **After the score, a fault of ours.** The table S19A lay in our folder under one more name, and there it was not cut. One program, [spectrum-depth](spectrum-depth.md), read that copy and looked as if it did not use the days. I first wrote that it reads another table. The list of files that each program opened showed the fault. All copies are now found by their content, no other program had opened one, and this page was run again. It added one finding that rests on 31 March. Kept side by side: [the first output](../../experiments/one-date-out/output.txt), [the same rules after this repair](../../experiments/one-date-out/output-repaired.txt), from which the verdict above is taken, and [the mended reading](../../experiments/one-date-out/output-mended.txt). The first output gave 5 of 25, 0 of 27 and 1 of 27, and the same three verdicts.
- **One page could not be tested.** [coda-order](coda-order.md) takes its codas from a third table of the same days.
- **The even cuts are up to 7% smaller than the day,** not 5% as the plan says, because the two tables do not hold quite the same codas. That makes "rests" a little easier.
- **Six cuts are few.** With 20 more, two of the five that rest on 2 March turn out thin, and two sit on the line.

## What it cannot show

- That a finding is right. All share the same 14 days and few families.
- **Slow programs are missing,** ten pages, among them the first pages on [joint starts](wearer-join.md) and on [a whale's own cycle](own-cycle.md).
- The eleven smaller days were not tried. With one vote for each date a day with two cases can matter more than the largest. The page on [roles and arrival](role-arrival.md) shows it for 1 April 2015.
- In next-move the day stays in the movement records, as a day without codas.
- Pages that say no were not asked.
- One agent chose the pages by their openings and read their rules. On the full tables all 32 readings give the published yes. Nobody else has read them yet.

**Next.** New days of tagged whales in conversation. Until then a new page on these tables can run its whole rule with `day-061` and a few even cuts of [less.py](../../experiments/one-date-out/less.py) before it says "held".

## Replay

[less.py](../../experiments/one-date-out/less.py) makes the tables, [run.py](../../experiments/one-date-out/run.py) runs the programs through the [shared runner](../../tools/rerun.md), [rules.py](../../experiments/one-date-out/rules.py) holds the rule of each page, [score.py](../../experiments/one-date-out/score.py) counts. Commands and versions are in the [plan](../../experiments/one-date-out/plan.md#replay). For this page add `--mended` to the last one. The extra cuts are `other-061-{1,2,3}`, `even-061-{7..26}`, and the same for 085, for the pages that rest on a day.

Data: Sharma et al. (2024), Project CETI and the Dominica Sperm Whale Project, S01. Assayag, Gero, Paradise and Diamant (2026), S19A. The programs also read depth and movement records of [S06](../../SOURCES.md#s06-depth-and-posture) and labels of [S58B](../../SOURCES.md#s58b-spectral-labels). The way of running and reading many pages follows [T-2806](https://github.com/DenisSergeevitch/whales2human/pull/2806) and [T-2643](../../tools/rerun.md).
