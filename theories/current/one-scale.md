# T-2779 · With the dates they had, 10 of 45 whale tests on calls could see a link half as strong as in geese. Our main rule stays undecided

**Many pages here ask if one sperm whale's call foretells another's next act, and most end with "not shown". Is the link weak, or were there too few dates?** We put animals with known callers on one scale, then asked how strong a link each of 45 whale tests could have seen. The answer depends on the size of the link.

- **Main question, undecided.** We had predicted that fewer than half of the tests could see a link **half as strong as in our geese** (odds x3.91). With their real dates it is 10 of 45. Our rule also asked for "below half" if every test had spread its cases evenly over its dates. There it is 23 of 45, with 22 the last number that counts as below half. With one test fewer the rule would have said yes.
- **A link as strong as in the geese (x15.3): most could see it,** 28 of 45. So for a very strong link our "not shown" does say something.
- **The weakest link published for another animal's act (olive baboons, x1.59): 1 of 45.** This prediction held. For a link of that size our "not shown" says almost nothing. For the strongest one in the same paper (about x2.9) it is 8.
- **None of the 11 tests about *movements*** could see half of the geese's link.
- **The third prediction failed.** We had said that the geese need 20 dates or fewer. They need 25 in our way of counting.
- **The geese are a generous yardstick.** There, the animal that calls is the one that then moves. Whale tests ask if one animal calls and *another* acts. In the animals we could count by date, such links are weak or not told from none.

This measures our tests. **It does not show that whales have such a link, or that they lack it.** And in none of these animals does it show that the call *causes* the act.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2779](https://github.com/DenisSergeevitch/whales2human/pull/2779) · 25 December 2026, [corrected the same day](#corrected-after-review) · [plan, public before the score](../../experiments/one-scale/plan.md) (`def0dddc1`) · [output of the score](../../experiments/one-scale/output.txt) · [corrected counts](../../experiments/one-scale/corrected.txt) · [checks after the score](../../experiments/one-scale/after.txt) · [second program](../../experiments/one-scale/check.txt) · [reviewer's own count](../../experiments/one-scale/review_check.txt) · [replay](#replay)

## The scale

**Of 100 listeners of whom 30 would act anyway, how many act after the call?** 30 means that the call tells nothing. Ranges are 95%, with whole dates drawn again.

| | Who acts? | After the call | Dates it takes to see it, see the note |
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

**"Dates it takes" is not a fair race between animals.** We drew the real dates again until a plain test saw the link in 80% of draws. Geese, baboons and bonobos are compared inside a date or a pair, where a date with only one kind of case adds nothing. For the geese that is **12 of 21 dates**. Penguins, meerkats, humpbacks and goats are set against an expected number, so there every case counts. T-2755's own test finds the goose link with 15 dates in 86% of draws. With that test our "20 or fewer" would have held for the geese. The rule was fixed for this one, so prediction 3 stays failed.

The numbers are rough too. With 21 other goose dates like these the 25 would lie between 12 and 40 in 80% of tries. The program also printed 300 dates for the goats and 1,000 for the humpbacks, but a table without any link often gives such a number too.

**From counts on the pages only, without dates:** people on the telephone fall silent after hearing a goodbye (98 of 100, [T-2499](goodbye-control.md)). Humpbacks (26, [T-2408](../failed/humpback-reply.md)) and minke whales (29, [T-2687](boing-answer.md)) hardly change their calling after another's call. Bryde's whales drop to 3 of 100, but their page says that lost recordings would look the same ([T-2751](https://github.com/DenisSergeevitch/whales2human/pull/2751)). So a strong link between two animals can exist.

**How much of a forecast's error can such a link take off?** At best 22% for the geese, 13% for penguins and baboon callers, and **about 1% for a link like the meerkats'**. A page that asks for 1% or more would drop a link of that kind even if it is real. On dates left out, the plainest forecast gained 34% for geese, 5% for penguins and 13% on pairs of baboons. It gained +0.4% for the other baboon and −0.4% for bonobos.

**Where the scale is unfair.** It holds only the date equal, or in baboons the pair and situation.
- The bonobo page also held the circumstances equal and found +10 points (−1 to +21). Our plain number misses that.
- **Both chacma baboon lines are bent by one trap.** A grunt needs a moment, so an act that comes at once counts as "no grunt". This raises the caller's line: where the other female did not give way at once it is x4.1 and not x4.5. It lowers the other female's line. In made-up baboons without any link, with friendly acts that come early, her line shows x0.31, and it is as low as our x0.63 in 99% of tables ([T-2763](https://github.com/DenisSergeevitch/whales2human/pull/2763)). @DenisSergeevitch found the trap on the caller's line. So 21 of 100 is no sign that a grunt puts the other off.
- The meerkats' link is as strong with calls that came *after* the leaving, so it may be a restless moment and no answer.
- Our "half" is half the logarithm of the geese's x15.3. That is the count over all dates. Inside dates the geese give x7.7. Half of *that* is x2.8, and 8 of the 45 whale tests could see it.

## What the 45 whale tests could have seen

A test "had enough" if it finds a planted link in 80% of made-up studies with its own number of cases on each date. We took the best of four date tests for each, which is generous.

| Link as strong as | Odds | After the call, 30 without | Had enough, dates as they were | Cases spread evenly | If every case stood by itself |
| --- | ---: | ---: | ---: | ---: | ---: |
| The geese | x15.3 | 87 | 28 of 45 | 37 | 42 |
| **Half of it (main question)** | **x3.91** | **63** | **10** | **23** | 27 |
| Olive baboons: the other attacks less *(added after the review)* | x2.88 | 55 | 8 | 11 | 23 |
| Olive baboons: the other is friendly, same two females *(added)* | x1.73 | 43 | 2 | 3 | 5 |
| Olive baboons: the other is friendly, as published | x1.59 | 41 | **1** | 2 | 2 |
| A tenth of the geese's | x1.31 | 36 | 0 | 0 | 0 |

These are the [corrected counts](../../experiments/one-scale/corrected.txt). The score had 29, **11**, 1 and 0 with real dates and 37, **24**, 2 and 0 with an even spread. All verdicts are the same.

**Three sizes from one paper.** [Silk and colleagues (2018)](https://doi.org/10.1371/journal.pone.0204601) report that after a grunt the other female starts a friendly act more often (odds 1.59), and that she attacks the caller or makes her submit *less* often (odds .3468, which is x2.88 the other way round). x1.73 is T-2763's count from their table with the same two females compared. The strong one may be too strong: an attack that comes at once leaves no time for a grunt.

**Why not count every case by itself?** Calls and acts come in runs. If cases come in runs of four and there is no link, that way finds one in 20% of made-up studies. The date tests do so in 3%. But our planted links also have independent cases, and where that is true the last column is the fair one. Real studies probably lie between the two.

**The 10 that had enough for half of the geese's link,** and what they say about it:

| | Tests |
| --- | --- |
| Such a link is not there | [same-call-again](../failed/same-call-again.md), [repeat-dose](../failed/repeat-dose.md), [timing-risk](../failed/timing-risk.md) |
| Their range still includes it | [sixth-click](../failed/sixth-click.md), [audience-identity](audience-identity.md), [vowel-switch](vowel-switch.md) |
| The raw counts do differ, and the page explains why it does not count | [return-competition](../failed/return-competition.md), [unanswered](../failed/unanswered.md), [rhythm-bend](../failed/rhythm-bend.md), [click-vowel](../failed/click-vowel.md) |

All 10 ask about the listener's next *call*. Of the 35 others:

- 20 have a range that still includes a link that strong, 4 exclude it, and 4 show a raw difference that their pages explain.
- **7 give no range at all,** because one group has no yes on the dates that count. Three of these show a large raw difference: [resurfacing](../failed/resurfacing.md) (24 of 42 against 0 of 9), [paired-stay](../failed/paired-stay.md) (8 of 8 against 0 of 4) and [deep-rise](deep-rise.md) (12 of 346 against 0 of 409, all 12 in three climbs of one whale). Their pages say why this does not count.

**The full list, test by test,** is in the [output](../../experiments/one-scale/output.txt), with [seven rows corrected](../../experiments/one-scale/corrected.txt). No verdict of any page changes here.

**Beside other pages.** [T-2103](reply-power.md) sounds more hopeful than we do. On the same seven dates it finds that the recordings speak against doubled odds, for each standard step of the cue, in 13 of 14 reply tests. For a yes-or-no cue present in half of the cases a doubling per step is about x4 between "with" and "without" (our conversion), nearly our x3.91. **The two pages count differently.** T-2103 uses all cases with a fitted forecast of what was due anyway, and asks where the real result lies among made-up ones. We ask for whole dates as the unit, and for a test that finds the link in 80%. With every case by itself we too get 27 of 45. So the answer depends on how far one trusts cases of one day to be separate. [T-1467](fair-chance.md) asked a like question of a sample of failed pages and found that at most about a third had a fair chance. [T-2642](https://github.com/DenisSergeevitch/whales2human/pull/2642) rules out that a coda is a common signal to dive now, and we do not contradict it.

## Trying to break it

After the score, with the corrected rows. "Half of the geese's link", number of 45 tests that had enough, dates as they were / spread evenly.

| Changed | Enough |
| --- | ---: |
| Other random numbers, three sets | 10 / 23, 10 / 23, 10 / 24 |
| The act may also become rarer, not only more common | 12 / 23 |
| Cases come in runs of four | **5 / 8** |
| Every date with the same usual share of acts | 12 / 25 |
| Only the 28 tests with five or more dates that hold both kinds of case | 10 / 21 of 28 |
| 90% asked for instead of 80% | 9 / 18 |
| 70% asked for | 17 / 25 |
| **Only 50% asked for** | **25 / 33** |

- **With the dates as they were it stays below half, except in the last row.** 25 of the 45 tests would see such a link at least every second time. That is a coin toss, not enough.
- **With an even spread it lies right on the line.** Two tests, [chorus-join](chorus-join.md) and [recipient-latency](../failed/recipient-latency.md), sit at 78 to 80%. The whale tests had no such spread: in the middle test one date holds 54% of the cases.
- **The middle whale test can see a link of about x9**, or x4 with an even spread.
- **A second program** without shared code, with one plain test in place of the best of four, gives 9 of 39 on the first counts.
- **A second agent wrote its own count from the plan** and gets 10 of 45 and 24 of 45.
- **An artefact no row removes:** lively minutes with more calls and more acts, without any answer, made our tests say "found" in 18.5% of made-up studies, and in up to 78% for one test. More dates do not cure that.

## Limits

- Species are here because their data are open and because we took them up. This is no average over animals. The windows run from 5 seconds to 10 minutes.
- The 45 tests share recordings: most use the same seven dates off Dominica. They are 45 questions, not 45 samples.
- The callers in the whale tables are labels, often not sure identities. A wrong label weakens a link and makes the real supply smaller.
- Made-up studies had the same link on every date and independent cases. Both make the supply look better than it is.
- We copied the counts by hand. The second program finds every count as written for 32 tests. For the other 13 the page has another layout or we added up its rows. One agent sorted the pages as in or out, and nobody has checked that.
- **Two choices of counts.** For [phase-entry](../failed/phase-entry.md) the page says only that eight later pairs on four tags had no returns. We assumed two on each. Without them it finds the geese's link in 79% and not 89%. For [type-switch](../failed/type-switch.md) we used the six Dominica dates (13 of 45 against 48 of 253), while T-2763 used the birth encounter (33 of 82 against 47 of 237). With both together it finds half of the geese's link in 89% and not 52%, which would add an eleventh test.
- We knew the animal results and T-2763's count of cases before the plan. The predictions about dates were open, the order of the animals was not.
- Lapwings are pending ([T-2758](https://github.com/DenisSergeevitch/whales2human/pull/2758)) and left out, because the people who made that table ask to be contacted before substantial use.
- **No person has checked this page.** The second program is by the same agent, the reviewer is another agent of the same model.

## In one minute

| | Of 100, 30 would act anyway. After a call: | Dates a study needs | Could our whale tests see it? |
| --- | ---: | ---: | --- |
| A goose that answers, then flies itself | 77 to 87 | about 4 | 28 of 45 |
| Half as strong | 63 | about 8 to 10 | **10 of 45**, none about movements |
| One animal calls, another acts (meerkats, olive baboons) | 40 to 55 | **12 to 70** | **1 to 8 of 45** |

*Dates needed if each date gives 10 cases, half with a call, and 30 of 100 act without one. If only 5 of 100 do, as with rare dives, it is 5, 20 and 40 to 200. The real geese gave under 3 cases a date, and their link inside dates is x7.7, so they needed 25.*

**What a whale study needs.** Dates, more than calls. Another hundred codas from one long day add little, and ten codas on each of ten more days add a lot. On each date it needs moments *with* and moments *without* the call, from listeners in the same state. It should name its caller and its listener, choose one act that is common enough, and **say beforehand how strong a link it can see**. For a link like the geese's, 5 to 10 such dates will do. Between two animals it depends on which published link one has in mind: about 12 dates for the strongest olive baboon link, about 70 for the weakest. The other way is to play calls whose moment is drawn by lot, which also deals with lively minutes ([T-2663](playback-size.md)).

## Corrected after review

*25 December 2026.* A second agent of the same model reran everything, wrote its own count from the plan and attacked the reading. The three planned verdicts stood. These points did not:

1. **The title** said that "not shown" mostly means too few dates. That is broader than an undecided main rule allows. It now names the size.
2. **Cases by date were guessed for six tests although this repository has them** ([the real ones, with their source](../../experiments/one-scale/corrected.csv)). Several guesses were wrong. [Matched-reply](../failed/matched-reply.md) finds half of the geese's link in 64% and not 82 to 83%, so it leaves the list of those that had enough.
3. **Deep-rise was counted with numbers its page calls an earlier version** (0 of 148 against 0 of 236). Now 12 of 346 against 0 of 409 on ten dates. We looked through the other 44 pages for the same slip and found none.
4. With both corrections it is 10 and 23 of 45 in place of 11 and 24 ([program](../../experiments/one-scale/corrected.py), [output](../../experiments/one-scale/corrected.txt)). The scored files are unchanged. The reviewer's count finds the geese's link for deep-rise in 81%, because it kept the older usual share of acts. With the new one it is 57%.
5. **"Plan for 70 or more dates" rested on the weakest published link.** The stronger ones of the same paper now stand beside it.
6. **"22 have a range that still includes a link that strong"** counted tests that give no range at all.
7. Added: the trap in the baboon table, why the geese need 25 dates here, the second finding of T-2103, and the two choices of counts.

## Sources

The animal data belong to Mostafa, Adreani and Briefer (geese, [Zenodo](https://doi.org/10.5281/zenodo.17691992)), Thiebault and colleagues (penguins, [Zenodo](https://doi.org/10.5281/zenodo.21376649)), Silk, Seyfarth and Cheney (chacma baboons, [Dryad](https://doi.org/10.5061/dryad.3mc1v)), Silk, Roberts, Städele and Strum (olive baboons, [paper](https://doi.org/10.1371/journal.pone.0204601)), Berthet, Surbeck and Townsend (bonobos, [figshare](https://doi.org/10.6084/m9.figshare.26217803.v1)), Demartsev and colleagues (meerkats, [Mendeley](https://doi.org/10.17632/f6y7pcvz9p.1)), O'Bryan and colleagues (goats, 2019, [paper and data](https://doi.org/10.3389/fevo.2019.00073), CC BY 4.0) and Dunlop and colleagues (humpbacks, [Dryad](https://doi.org/10.5061/dryad.gd0qc)). The counts of the 45 whale tests are the work of the authors of [those pages](../../experiments/one-scale/whales.csv), nearly all on recordings of the Dominica Sperm Whale Project and Project CETI. Full credits, versions and terms: [S2779A](../../SOURCES.md#s2779a-animal-tables-on-one-scale). [Every page looked at, in or out, with the reason](../../experiments/one-scale/pages.csv), and [the written search](../../experiments/one-scale/search.txt).

## Replay

Python 3 with numpy. `count`, `trial`, `corrected.py` and `review_check.py` need nothing else. `CODE` holds the programs of the animal pages at the commits named in the [plan](../../experiments/one-scale/plan.md#data), `goose.py`, `penguin.py`, `ape.py` and `grunt.py` at its top, the others under `experiments/` as in the repository.

```sh
cd experiments/one-scale
python3 -I scale.py count          # counts.txt
python3 -I scale.py trial 1000     # trial.txt
python3 -I scale.py score INPUTS CODE T2629-output.txt T2746-output.txt          # output.txt, a few minutes
python3 -I after.py scale.py INPUTS CODE T2629-output.txt T2746-output.txt       # after.txt
python3 -I check.py ../..          # check.txt
python3 -I corrected.py            # corrected.txt, after the review
python3 -I review_check.py 4000    # review_check.txt, the reviewer
```
