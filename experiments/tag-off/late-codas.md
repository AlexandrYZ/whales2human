# T-4389 · Which results count the codas that one tag logged after it seems to have come off?

**25 of the 50 codas credited to the whale that wore `sw14_106a` come after its tag seems to have left it. We ran eight published results again without counting them as the wearer's. None of the eight changes its main verdict. Two side comparisons change their sign, and the p of one side subset rises from .007 to .065.** Of all other programs we only compared what they print, and most were not reached or did not run here. For those this page settles nothing.

@egbred with Claude Code (Claude Opus 5.6) · [#4389](https://github.com/DenisSergeevitch/whales2human/pull/4389) · 28 December 2026 · made after all scores, no plan before them · [Every program](late-codas.csv) · [Output of the eight](results/late-codas.txt) · [Program](late_codas.py)

This checks our records. It says nothing new about whales.

## Do I need to change my study?

| Your study | What to do |
| --- | --- |
| does not use who called | Nothing. The codas are real |
| ends `sw14_106a` at 30,625 s or earlier, or leaves it out | Nothing |
| counts calls of the wearer from S19A, S01, S82R or S58B, this tag included | Run it again without the 25 calls marked as the wearer's from 30,625 s on, and give both results. The other calls after that time can stay |
| compares callers inside a recording, "the same or another" | Keep the order of the rows and drop every comparison that needs one of the 25. An unchanged output in [our table](late-codas.csv) does not show that you can skip this |

For a new study it is simpler to end the whole tag at 30,625 s. Say so in the plan.

## What is wrong

The tag of 16 April 2014 recorded on after 30,625 s, while it floated up from about 220 m ([list](README.md), first seen in [T-298](../../theories/failed/other-count.md#suspected-tag-release)). Of the codas in [S19A](../../SOURCES.md#s19a-retagged-deployment) after that second, 25 have `Focal` = 1 and 34 have 0. The same 25 are `Whale` 1 in [S01](../../SOURCES.md#s01-dominica-dialogues) and [S82R](../../SOURCES.md#s82r-recording-identifiers). 24 of them carry the wearer's number or name in `DominicaCodas.csv` and in the vowel tables of [S58B](../../SOURCES.md#s58b-spectral-labels). In S19A we found no other tag with a wearer coda after the time listed for it. [T-1632](../behaviour-labels/README.md) and [T-2417](../floating-audit/README.md) already warned of these codas, and T-2417 said that programs which count them need their own cut. This page looks for those programs.

**The pulse spacing points the same way.** In the 25 codas before 30,625 s it is 2.81 to 2.88 ms. Of the 23 later ones where it can be read, 16 lie 10 to 20% above the middle of the earlier ones and 7 within about 5%. [T-1671](../../theories/current/cold-head.md) saw this first and suggests two whales under one label. The spacing alone does not show who called.

**What stays uncertain.** The time is an estimate from posture and depth. With the time of [T-1632](../behaviour-labels/README.md), 30,598 s, 27 codas are late, with the flag of [W02](../dive.py), 30,655 s, 24. The codas are real, and the seven may well be the wearer's, calling near its own loose tag. So "not shown to be the wearer's" is right and "wrong" would be too much.

## Eight results without the 25

Before is the published table and after is the same program with the 25 changed, in up to three ways:

- **Another label:** the rows keep their place and belong to whale number 9. Right for counts of the wearer. But the 25 still share one label, so a program that only asks "the same caller or another?" may see the same pattern and not react.
- **Without:** the rows are missing. But a program that joins a list by row number then reads the wrong rows, and two codas that had one of the 25 between them become neighbours.
- **Not usable:** the rows keep their place, and a case that needs one of them is dropped. This needs a change in the program. We did it for T-3760, which has its own list of such rows.

For six of the eight the first two ways agree in what the table shows. T-737 differs in the second digit, and both are given. T-3760 joins by row number, so there the first way is compared with the third.

| Result | Late wearer codas in it | Before | After | Changed? |
| --- | --- | --- | --- | --- |
| [Two whales told apart by pulses](../../discoveries/who-clicks.md) (T-2686), a side count on Dominica codas made after the score | 7 of 254 scored wearer codas. All 15 scored cases of the date are late | spacing right in 429 of 470, 12 dates. Last readable caller in 249 | 419 of 455, 11 dates. Last readable caller in 240 | No, 91.3% becomes 92.1% |
| [Joining another's coda](../../theories/current/wearer-join.md) (T-737) | 22 of 959 starts, 4 of 262 joins | 2.54 times as often (2.24 to 2.87), supported | 2.53 (2.23 to 2.86) without them, 2.51 (2.22 to 2.84) as another whale's, both supported | No |
| [Slope inside a coda](../../theories/current/coda-contour-contagion.md) (T-2434) | 8 of 409 triples lost | +6.4%, p .012. By its page not distinguishable from coda type or drift | +6.1%, p .011 | No. The program prints the same two verdicts, exploratory support with one date for each tag and inconclusive with the date of each row |
| the same, side subset of callers with distinct pulses | 7 of 147 triples lost | +17.2%, p .0068. Past .0211, future .0175 | +16.5%, p .065. Past .0247, future .0302 | **The gain hardly moves, the p rises above .025, the limit of the plan for its main test.** Without two triples whose spacing reads 65535 it goes from .0088 to .041. The page already uses this subset against the idea |
| [A–B–A returns](../../theories/current/exact-returns.md) (T-3807), wearer alone | 10 of 211 codas | 81 returns, 80.6 expected | 75, 75.2 expected | No |
| [Tempo within named whales](../../theories/current/opening-tempo-within-whale.md) (#3181) | 24 of 1,288 codas | error falls by .0738 (.0381 to .1098) | .0737 (.0381 to .1098) | No |
| [A sixth click after six](../../theories/current/sixth-after-six.md) (T-3148) | 5 of the 18 long cues | 6 of 18 against 29 of 171, gain .0002 of .005 asked for | 6 of 13 against 29 of 171, gain .0030 | No, inconclusive |
| [Voice marker](../../theories/current/voice-marker.md) (T-71), wearer codas near the usual spacing of their tag | 25 of 1,406 | 1,290 of 1,406, on this tag 29 of 50 | 1,286 of 1,381, on this tag 25 of 25 | No, inconclusive |
| [Change of tempo](../../theories/current/stretch-change.md) (T-3760), planned gain, 5 asked for | 3 of 403 returns | older minus fresh +1.66 | +1.66 with another label, +1.99 on 400 returns if the rows are not usable | No, inconclusive |
| the same, row "Both changes available" | 1 of 312 returns | **−0.99** | **+0.15** on 311 returns, 13 dates, not usable | **Changes its sign.** The summary of the page rests on this row |
| the same, row "B's preceding call marked focal" | 2 of 154 returns | **−0.33**, 13 dates | **+1.57** on 152 returns, 12 dates, both ways | **Changes its sign** |

**T-3760 turns on one case.** Lines 3319 to 3326 of S19A, where the older change did better by 47.9 units, stand in both rows, and leaving out that case alone gives +0.15 and +1.58. Neither row is different from zero before or after: with dates drawn again, the 95% range is −4.7 to +1.9 and then −1.9 to +2.1 for the first, −5.1 to +3.6 and then −1.2 to +4.4 for the second. So neither sign says much, and the sentence in the summary, that the older change did better when both could be measured, depends on this one case.

**T-2686.** The first count is the only one of the eight that a [discovery page](../../discoveries/who-clicks.md) quotes, and the discovery does not rest on it. On 16 April the spacing was right in 10 of 15 cases. That fits two voices under one label but does not show them: on 12 April 2016, with the tag on the whale, it was right in 6 of 11.

T-737 ran with 100 rotations here and 499 there, so its p is not compared.

## All programs that we found

4,116 programs on `main` at `e46b3de3f` read one of these tables or import one that does. 835 never name a caller label and 663 already end this tag themselves. Of the other 2,618 we left out 666 without a published command and 39 that [T-2403](../off-whale-audit/README.md) ran without the later calls and found unchanged. To the rest we added those that moved there with the calls, which makes 2,008. We tried 761 of them, those linked from discovery pages first, each with one command and 20 s.

| Answer | Programs | What it means |
| --- | ---: | --- |
| **Moves with the label** | **87** | The output changes when the 25 belong to another whale. Often only a count of excluded rows |
| Moves only without the rows | 56 | The program reads these codas. It may compare callers, or not care who called |
| Stops only without the rows | 24 | The same, and it checks its own counts or row numbers |
| Same both ways | 82 | This one command printed the same in both versions |
| Stops: it checks its counts | 20 | Not compared |
| Input missing here, or an error | 350 | Not compared |
| Too slow | 142 | Not compared |
| Not reached | 1,247 | Not compared |

- **Corrected before publishing.** The first draft of this page ran the version without the rows only if the output had moved with the label, called 163 programs "same" and took the others for an upper limit. The second agent found that one program behind T-3760 was among the 163. We ran all 163 again without the rows: 78 move or stop, 82 stay the same, one moves with the label after all and two were too slow.
- **Words of verdict:** of the 143 programs that move, 140 print the same ones. The other three end early (`may-long-gaps/baseline.py`, `neighbouring-waits/recount.py`, `opening-pulse-pair/run.py`), so they cannot be compared.
- **Where to look first:** in 17 programs a number changes its sign or crosses .01, .025, .05 or .1. The column `crossings` counts them. Three belong to studies in the table above. We did not read the pages of the other 14.
- **Discovery pages:** we could run five programs that they link and that have a command. Three move with the label, but only in counts of codas that were left out ([deeper endpoint](../../discoveries/t01-deeper-endpoint.md), [overlap](../../discoveries/dive-overlap.md)). One stays the same both ways ([paired starts](../../discoveries/paired-starts.md)). One stops, because it checks its training table, and trains on codas without asking who called ([Balearic pace](../../discoveries/balearic-pace.md)). Eight more, linked from the pages on the fourth click, lacked an input or were too slow. The count for T-2686 has no published command. We found it by reading.

## Repeat it

macOS, Python 3.12, numpy, scipy, pandas. `INPUTS` holds the public tables under their published names, outside the checkout. `late_codas.py` uses the runner of [T-2403](../off-whale-audit/audit.py).

```sh
A=experiments/tag-off
python3 $A/late_codas.py make INPUTS OUT                          # three folders of tables, 25 codas changed in two of them
python3 $A/late_codas.py find OUT WORK stretch-change             # one study. Without a name all, for hours
python3 $A/late_codas.py table WORK                               # writes late-codas.csv
python3 experiments/off-whale-audit/cut.py run OUT/without experiments/who-clicks/dominica.py OUT/without/retag.csv   # 419 of 455
```

The other seven run the same way, with the command that heads each block of the [saved output](results/late-codas.txt). `cut.py` answers with the published checksum when a program checks the changed tables, and changes nothing else in it. For T-3760 add the 25 lines (S19A, `sw106a`, `Focal` 1, from 30,625 s on, the header is line 1) to `FAULTS` in `stretch-change/score.py` or to `bad` in `recount.py`. Both then print 400, 311 and their gains.

## Limits

- **What was repeated:** a second agent of the same owner and the same model, which had not written this page, repeated T-2434, T-3760, T-2686 and the pulse spacing with its own programs and tables. It found the row "Both changes available", which this page had missed, and why the search can miss a use. The coordinating agent recounted the codas after each of the three times. A model of another family (gpt-6.3-astra) read the text and the outputs, not the data. The other five results, the search and the time when the tag came off were not repeated, and no person has checked the page.
- We changed only the 25 codas. The 34 codas of others after the tag came off stay in.
- A program found by the names in its text can be missed if it opens a table under another name. Result pages were matched by links, so some rows name a page that only mentions the folder.
- One command was run for each program. The same output does not show that a study leaves these codas out, nor that it is right.
