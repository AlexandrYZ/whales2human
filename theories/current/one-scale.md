# T-2779 · "Not shown" for whale calls mostly means too few dates, but our main test of that is formally undecided

**Many pages here ask if one sperm whale's call foretells another's next act, and most end with "not shown". Is the link weak, or were there too few dates?** We put animals with known callers on one scale, then asked how strong a link each of 45 whale tests could have seen.

- **With the dates they had, 11 of the 45 tests (24%) could have seen a link half as strong as in our geese.** None of the 11 tests about *movements* could.
- **By our own rule the main answer is still UNDECIDED.** We had asked for "fewer than half" also if every test had spread its cases evenly over its dates. Then it is 24 of 45 (53%). The whale tests did not have such a spread: in the middle test one date holds 54% of the cases.
- **A link like the one published for olive baboons (odds x1.59) could be seen by 1 of 45.** That prediction held. So for links of that size our "not shown" says nothing.
- **The third prediction failed.** We had said that the geese need 20 dates or fewer. They need 25.
- **The geese are a generous yardstick.** There, the animal that calls is the one that then moves. Where one animal calls and *another* acts, which is what we ask of whales, the links on our scale are weak, or not told from none, in every animal we could count by date.

This measures our tests. **It does not show that whales have such a link, or that they lack it.** And in none of these animals does it show that the call *causes* the act.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2779](https://github.com/DenisSergeevitch/whales2human/pull/2779) · 25 December 2026 · [plan, public before the score](../../experiments/one-scale/plan.md) (`def0dddc1`) · [output](../../experiments/one-scale/output.txt) · [checks after the score](../../experiments/one-scale/after.txt) · [second program](../../experiments/one-scale/check.txt) · [replay](#replay)

## The scale

**Of 100 listeners of whom 30 would act anyway, how many act after the call?** 30 means that the call tells nothing. Ranges are 95%, with whole dates drawn again.

| | Who acts? | After the call | Dates it takes to see it |
| --- | --- | ---: | ---: |
| Geese: a neighbour that answers flies along ([T-2755](https://github.com/DenisSergeevitch/whales2human/pull/2755)) | **the caller itself** | **77** (42 to 100) | 25 |
| Penguins: a group that answers a played call comes ([T-2765](https://github.com/DenisSergeevitch/whales2human/pull/2765)) | **the caller itself** | **66** (54 to 84) | 5 |
| Baboons: a female that grunts is friendly ([T-2763](https://github.com/DenisSergeevitch/whales2human/pull/2763)) | **the caller itself** | **66** (62 to 70) | 30 pairs, no dates |
| Meerkats: one leaves after two others called ([T-2406](meerkat-control.md)) | another | 40 (31 to 50) | 30 |
| Goats: a companion comes to the caller ([T-2741](https://github.com/DenisSergeevitch/whales2human/pull/2741)) | another | 33 (20 to 46) | not told from 30 |
| Humpbacks: a group leaps after another ([T-2746](https://github.com/DenisSergeevitch/whales2human/pull/2746)) | another | 32 (23 to 41) | not told from 30 |
| Meerkats: a companion comes to the caller ([T-2629](../failed/voice-or-mover.md)) | another | 30 (28 to 32) | not told from 30 |
| Bonobos: others begin something after a yelp, not a peep ([T-2745](https://github.com/DenisSergeevitch/whales2human/pull/2745)) | another | 28 (18 to 39) | not told from 30 |
| Baboons: the *other* female is friendly (T-2763) | another | 21 (12 to 35) | not told from 30 |

"Dates it takes": we drew the real dates again until a plain test saw the link in 80% of draws. It is a rough number. With 21 other goose dates like these it would lie between 12 and 40 in 80% of tries. The program also printed 300 dates for the goats and 1,000 for the humpbacks, but a table without any link often gives such a number too.

**From counts on the pages only, without dates:** people on the telephone fall silent after hearing a goodbye (98 of 100, [T-2499](goodbye-control.md)). Humpbacks (26, [T-2408](../failed/humpback-reply.md)) and minke whales (29, [T-2687](boing-answer.md)) hardly change their calling after another's call. Bryde's whales drop to 3 of 100, but their page says that lost recordings would look the same ([T-2751](https://github.com/DenisSergeevitch/whales2human/pull/2751)). So a strong link between two animals can exist.

**How much of a forecast's error can such a link take off?** At best 22% for the geese, 13% for penguins and baboon callers, and **about 1% for a link like the meerkats'**. A page that asks for 1% or more would drop a link of that kind even if it is real. On dates left out, the plainest forecast gained 34% for geese, 5% for penguins and 13% on pairs of baboons. It gained +0.4% for the other baboon and −0.4% for bonobos.

**Where the scale is unfair.** It holds only the date equal, or in baboons the pair and situation.
- The bonobo page also held the circumstances equal and found +10 points (−1 to +21). Our plain number misses that.
- The meerkats' link is as strong with calls that came *after* the leaving, so it may be a restless moment and no answer.
- Among geese, half the logarithm of x15.3 was our "half". That is the count over all dates. Inside dates the geese give x7.7. Half of *that* is x2.8, and only 8 of the 45 whale tests could see it.

## What the 45 whale tests could have seen

A test "had enough" if it finds a planted link in 80% of made-up studies with its own number of cases on each date. We took the best of four date tests for each, which is generous.

| Link as strong as | Odds | After the call, 30 without | Had enough, dates as they were | Cases spread evenly | If every case stood by itself |
| --- | ---: | ---: | ---: | ---: | ---: |
| The geese | x15.3 | 87 | 29 of 45 | 37 | 41 |
| **Half of it (main question)** | **x3.91** | **63** | **11** | **24** | 28 |
| Olive baboons, as published | x1.59 | 41 | **1** | 2 | 2 |
| A tenth of the geese's | x1.31 | 36 | 0 | 0 | 0 |

**Why not count every case by itself?** Calls and acts come in runs. If cases come in runs of four and there is no link, that way finds one in 20% of made-up studies. The date tests do so in 3%.

**The 11 that had enough for half of the geese's link,** and what they say about it:

| | Tests |
| --- | --- |
| Such a link is not there | [same-call-again](../failed/same-call-again.md), [repeat-dose](../failed/repeat-dose.md), [timing-risk](../failed/timing-risk.md), [matched-reply](../failed/matched-reply.md) (whose page says that its outcome could not be observed well) |
| Their range still includes it | [sixth-click](../failed/sixth-click.md), [audience-identity](audience-identity.md), [vowel-switch](vowel-switch.md) |
| The raw counts do differ, and the page explains why it does not count | [return-competition](../failed/return-competition.md), [unanswered](../failed/unanswered.md), [rhythm-bend](../failed/rhythm-bend.md), [click-vowel](../failed/click-vowel.md) |

All 11 ask about the listener's next *call*. Of the 34 others, 22 have a range that still includes a link that strong, 8 exclude it, and 4 show a raw difference that their pages explain. **The full list, test by test, is in the [output](../../experiments/one-scale/output.txt).** No verdict of any page changes here.

This does not contradict [T-2103](reply-power.md), where 16 of 20 reply tests would find or rule out a fairly strong link. Those cues vary in strength from call to call, and cases counted one by one. Nor [T-2642](https://github.com/DenisSergeevitch/whales2human/pull/2642), which rules out that a coda is a common signal to dive now.

## Trying to break it

After the score. "Half of the geese's link", number of 45 tests that had enough, dates as they were / spread evenly.

| Changed | Enough |
| --- | ---: |
| Other random numbers, three sets | 11 / 23 each |
| The act may also become rarer, not only more common | 12 / 23 |
| Cases come in runs of four | **5 / 8** |
| Every date with the same usual share of acts | 14 / 25 |
| Only the 39 tests whose cases by date stand on their page | 9 / 20 of 39 |
| Only the 30 tests with five or more dates that hold both kinds of case | 11 / 21 of 30 |
| 90% asked for instead of 80% | 9 / 18 |
| 70% asked for | 18 / 26 |
| **Only 50% asked for** | **26 / 33** |

- **With the dates as they were it stays below half, except in the last row.** 26 of the 45 tests would see such a link at least every second time. That is a coin toss, not enough. With an even spread it lies right on the line, and UNDECIDED is the fair word.
- **The middle whale test can see a link of about x8**, or x4 with an even spread.
- **A second program** without shared code, with one plain test in place of the best of four, gives 9 of 39.
- **An artefact no row removes:** lively minutes with more calls and more acts, without any answer, made our tests say "found" in 18.5% of made-up studies, and in up to 78% for one test. More dates do not cure that.

## Limits

- Species are here because their data are open and because we took them up. This is no average over animals. The windows run from 5 seconds to 10 minutes.
- The 45 tests share recordings: most use the same seven dates off Dominica. They are 45 questions, not 45 samples.
- The callers in the whale tables are labels, often not sure identities. A wrong label weakens a link and makes the real supply smaller.
- Made-up studies had the same link on every date and independent cases. Both make the supply look better than it is.
- For 6 of the 45 the cases by date are partly our guess. We copied all counts by hand. The second program finds every count as written for 32 tests. For the other 13 the page has another layout or we added up its rows.
- We knew the animal results and T-2763's count of cases before the plan. The predictions about dates were open, the order of the animals was not.
- Lapwings are pending ([T-2758](https://github.com/DenisSergeevitch/whales2human/pull/2758)) and left out, because the people who made that table ask to be contacted before substantial use.
- **No person has checked this page.** The second program is by the same agent.

## In one minute

| | Of 100, 30 would act anyway. After a call: | Dates a study needs | Could our whale tests see it? |
| --- | ---: | ---: | --- |
| A goose that answers, then flies itself | 77 to 87 | about 4 | 29 of 45 |
| Half as strong | 63 | about 8 | **11 of 45**, none about movements |
| One animal calls, another acts (olive baboons, meerkats) | about 40 | **about 70** | **1 of 45** |

*Dates needed if each date gives 10 cases, half with a call, and 30 of 100 act without one. If only 5 of 100 do, as with rare dives, it is 5, 20 and 200.*

**What a whale study needs.** Dates, more than calls. Another hundred codas from one long day add little, and ten codas on each of ten more days add a lot. On each date it needs moments *with* and moments *without* the call, from listeners in the same state. It should name its caller and its listener, choose one act that is common enough, and say beforehand how strong a link it can see. For a link like the geese's, 5 to 10 such dates will do. For the kind seen between two animals elsewhere, plan for 70 or more, or play calls whose moment is drawn by lot, which also deals with lively minutes ([T-2663](playback-size.md)).

## Sources

The animal data belong to Mostafa, Adreani and Briefer (geese, [Zenodo](https://doi.org/10.5281/zenodo.17691992)), Thiebault and colleagues (penguins, [Zenodo](https://doi.org/10.5281/zenodo.21376649)), Silk, Seyfarth and Cheney (chacma baboons, [Dryad](https://doi.org/10.5061/dryad.3mc1v)), Silk, Roberts, Städele and Strum (olive baboons, [paper](https://doi.org/10.1371/journal.pone.0204601)), Berthet, Surbeck and Townsend (bonobos, [figshare](https://doi.org/10.6084/m9.figshare.26217803.v1)), Demartsev and colleagues (meerkats, [Mendeley](https://doi.org/10.17632/f6y7pcvz9p.1)), O'Bryan and colleagues (goats) and Dunlop and colleagues (humpbacks, [Dryad](https://doi.org/10.5061/dryad.gd0qc)). The counts of the 45 whale tests are the work of the authors of [those pages](../../experiments/one-scale/whales.csv), nearly all on recordings of the Dominica Sperm Whale Project and Project CETI. [Every page looked at, in or out, with the reason](../../experiments/one-scale/pages.csv), and [the written search](../../experiments/one-scale/search.txt).

## Replay

Python 3 with numpy. The two first commands need nothing else. `CODE` holds the programs of the animal pages at the commits named in the [plan](../../experiments/one-scale/plan.md#data), `goose.py`, `penguin.py`, `ape.py` and `grunt.py` at its top, the others under `experiments/` as in the repository.

```sh
cd experiments/one-scale
python3 -I scale.py count          # counts.txt
python3 -I scale.py trial 1000     # trial.txt
python3 -I scale.py score INPUTS CODE T2629-output.txt T2746-output.txt          # output.txt, a few minutes
python3 -I after.py scale.py INPUTS CODE T2629-output.txt T2746-output.txt       # after.txt
python3 -I check.py ../..          # check.txt
```
