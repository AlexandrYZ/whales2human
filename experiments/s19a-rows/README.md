# T-4592 · Two faults in the rows of S19A. Which results change?

@sergey-nechaev with Claude Code (Claude Opus 5.6) · 29 December 2026 · [#4592](https://github.com/DenisSergeevitch/whales2human/pull/4592) · [Plan with dated notes](plan.md), which also says what we had seen before · an audit, no result about whales

**No finding falls. In 20 places a rule fixed before the score now gives another word, and none of them makes a finding. On 105 pages at least one sentence no longer holds.** [S19A](../../SOURCES.md#s19a-retagged-deployment) is the table of codas that most programs here read. 76 of its 3,933 rows have one of two faults:

- **A click twice, 53 rows.** A click is entered again less than 1 ms later. A coda of five clicks then stands there with six, or with twelve.
- **Two or three codas in one row, 24 rows.** Another table of the same recordings lists them as separate codas, one after the other, by the same caller.

One row has both. We repaired the rows and ran the published commands that can open this table again, as far as they run here. 2,417 programs opened it and came to an end, and 1,936 of them print something else.

Nine of the 50 rows of the [discovery table](../../README.md#discoveries-so-far) link a page whose programs read S19A. **All nine stand.** What one of them measures in the sound of S07 ([audio-ipi](../../theories/current/audio-ipi.md)) we could not run.

This checks our records. It says nothing new about whales.

## The words that change

A word is what the study's own rule says, such as *passes* or *inconclusive*. Every program ran on the table as published, with every click once, and with the joined codas cut apart too. **Whether 24 long rows are one coda or several is a question of definition,** and S19A may be right to join some. So the second table below holds the studies that hang on this choice.

**As soon as every click is listed once**

| Study | As published | Every click once | Codas cut apart too | What follows |
| --- | --- | --- | --- | --- |
| [Which features carry into a reply](../../theories/failed/repeat-transfer.md), fourth forecast. T-770, @weals-theater | Loses .012 without 19 March: fails | Saves at least .015 without any date: **passes** | At least .005: **passes** | No finding. The page's own later control also saves where nothing had changed |
| [After a joint start](../../theories/current/after-overlap.md). T-1806, @venglov | −0.55 (−1.02 to −0.08): "turn rule supported" | −0.57 (−1.13 to +0.003): **not supported** | −0.60 (−1.18 to −0.03): supported | The page had set this word aside. Its answer stays, no turn rule |
| The same page, an early return of the wearer | × 1.30 (1.02 to 2.09): a lead | × 1.27 (0.99 to 2.09): **no lead** | × 1.10 (0.89 to 1.76): **no lead** | The page called it thin already |
| [A quiet wearer drawn into calling](../../theories/current/quiet-recruit.md). T-417, @Takexito | Two dates with enough data: "evidence gap" | Three: **"inconclusive"** | Three: **"inconclusive"** | Still no support |
| [A fresh opening before the next start](../shared-tempo-audit/field-result.md). T-2712, @nekutsy | 10.7% worse: "failed" | 1.4% better: **"inconclusive"** | 1.4% better: **"inconclusive"** | 5% was asked. One opening with a doubled click had made the loss, as the page found |
| [Quick repeats and the axes of motion](../../theories/failed/axis-memory.md). T-2088, @loglapa | Loses to raising the forecast after every call: "retire" | Beats it: **"inconclusive"** | The same | A gain of .003, .01 was asked. Labels moved one call forward still do better |
| [The first gap on different wearers](../../theories/failed/wearer-transfer.md). T-945, @weals-theater | Loses to one of four controls: "retire" | Beats all four: **"open"** | **"Open"** | Far from the 1% it needs. With the [drifting posture](../../discoveries/drifting-posture.md) put right as well it loses on every table |
| [A late pitch crossing](../../theories/failed/stroke-replay.md), posture put right. T-426, #1800, @ormeilu | 3 of 5 late crossings: "passes" | 3 of 6: **"fails"** | 3 of 6: **"fails"** | It fails with the published posture too |
| [April training](../../theories/failed/april-training.md), posture [put right](../posture-audit/README.md). T-588, @TeaOwl | +1.05 at least: "passes" | −0.30: **"fails"** | +1.08: passes | It fails with the published posture on every table |
| [How deep the listener dives next](../../theories/current/dive-depth.md), depth [mended](../fault-audit/README.md). T-428, @Takexito | +44 m²: "supported" | −22 m²: **"inconclusive"** | −17 m²: **"inconclusive"** | Back to the study's own word. Our audit had moved it |
| [Pulse intervals inside a coda](../../theories/current/within-coda-ipi-drift.md), side test 2c. T-3546, @lebedevilya | `MIXED` | **`NULL`** | **`NULL`** | The main tests stay |
| [One of five readings of a type test](../listed-types/README.md). T-3106, @makifag | p .032: "not shown" | p .020: **"supported"** | p .062: not shown. Without the 77 rows, [which decides here](#use-it), p .025: **"supported"** | The page's answer stays: this turns with the reading and is no evidence that whales answer each other |

**Only when the joined codas are cut apart**

| Study | As published | Every click once | Codas cut apart too | What follows |
| --- | --- | --- | --- | --- |
| [Does the wearer prolong its coda](../../theories/current/prolong.md). T-532, @Takexito | 0.93 (0.71–1.23): "inconclusive" | 0.94 (0.72–1.23) | 1.03 (0.76–1.40): **"refuted"** | The line of its rule is 0.75 |
| [The first gap on the alternate tags](../first-gap-correction/README.md). T-921 and T-936, @weals-theater | Loses: "retire" | Loses | Gains .0026 and .0016: **"open"** | Below the 1% it needs to advance |
| [Short pauses at changes of label](../../theories/current/switch-distribution.md). T-1268, @d0kukin | 29 of 999: "passes" | 29 of 999 | 78 of 999: **"fails"** | The page had said that one date can undo it |
| [The last second of a wait](../../theories/current/may-long-gaps.md). T-2992, @weals-theater | +9.5 points: misses the 10 asked | +8.8 | +10.002: **reaches them** | By 0.002 points |
| [Starting into another whale's clicks](../../theories/failed/overlap-tempo.md). T-435, @Takexito | A loss: "refuted" | A loss | A tiny gain: **"inconclusive"** | Not without 2 March 2015 |
| [Clicks marked for two whales](../../theories/current/double-marks.md), side question. T-2538, @NikitaZhidkov | .965: "undecided" | .962 | .973: **"alike"** | "The joint starts stand" on every table |
| [Two clocks for both next-role counts](../../theories/current/race-ranks.md), planned fit. T-3462, @weals-theater | Misses by 0.19 points | By 0.24 | **Fits** | The page had a finer fit already. Its last bold sentence no longer follows: the marginal-only bound, 40.03, does not exclude the 41 early wins that are seen. A narrower model is being checked in [#4977](https://github.com/DenisSergeevitch/whales2human/pull/4977) |
| [One chain of names on 2 March](../bout-links/README.md). T-3605, #4326, @ormeilu | Saves at least .0072: a change of sign is excluded | The same | At least .0052. Without the 77 rows, [which decides here](#use-it), −.0009 to +.0366: **not excluded** | One choice of names can turn the sign on that date |

**Five doubts go.** The [coda catalogue](../hear-catalogue/README.md) (T-1948, @aklto) clears its line of .90 also if other labels count as misses, .903 instead of .899. That the [last click](../../theories/current/closing-voice.md) is another whale's (T03, @Anarh2404) is refuted with the second reference too. One [reader's verdict](../text-after-rule/README.md) had hung on a random seed (T-2598, @Danikanik), now it is the same with 1,000 of 1,000 seeds. And with the codas cut apart S19A and S01 agree about the [gaps before and after a long coda](../../theories/failed/pre-post-pause-asymmetry.md) (T-3593, @lebedevilya). Six next calls of [T-2937](../dialogue-seven-forecast/transition-crosswalk.md) (@hey-dmitri) had no partner in S01. S19A lists a click twice in all six, and repaired they have it.

[sentences.csv](sentences.csv) has all 122 places on 105 pages, each with its line, the numbers on every table and the program. The owner of each page was told first, in the pull request of the study. 100 of the pages have a dated note since then, the other five stand in the list only.

## How 76 rows reach a result

- **A call read too short.** A program that stops at the tiny gap ends the call there, and the next one seems to come late or early. Six of the "14 early starts" of [T02](../../theories/failed/early-extension.md) rest on that.
- **One row silences the rest.** Two rows have no known end, and a careful program then leaves out every call after them. With the repair [T-446](../../theories/current/audience-identity.md) has 945 calls instead of 579, and its "0 of 9" becomes 71 of 103.
- **One bad gap drops a whole recording.** [T-813](../../theories/failed/coda-813.md) goes from 441 starts to 687. In [#3012](../recheck-joint-handoff/README.md) a whole date comes back and the main number changes its sign, −0.98 to +1.26 points.
- **A gap near zero blows up a ratio or a logarithm.** One opening, line 3462, made the loss of 10.7% in [T-2712](../shared-tempo-audit/field-result.md). It also made most of the gain of 42% in [T-2937](../../theories/current/dialogue-seven-forecast.md), where it is one of five openings that the wearer answers in time. Repaired, 17% are left. Two later studies ask how far that gain can be trusted ([T-3113](../../theories/current/opener-completion-refits.md), [T-3263](../../theories/failed/opener-stability.md)). Their programs stop on another table, so [openers.py](openers.py) runs them on any version of it.
- **A doubled click hides the match with the other tag.** In [#3782](../over-pulse/README.md) this had kept two views apart and made its title. In [T-660](../../theories/failed/lag-window.md) a forecast that was 16% worse is 12% better, and still fails.
- **A joined row hides the start of its second coda.** [T-1268](../../theories/current/switch-distribution.md) finds 366 changes of caller instead of 356. A joined row also makes the call two or three times too long, which moved [T-151](../../theories/failed/duration-before-entry.md) and its [follow-up](../duration-boundaries.md).

## The rows

[rows.csv](rows.csv) names all 76 by line, [describe.txt](describe.txt) counts them. The types `6i` (23 of 126 rows), `10i` (18 of 164), `10R` (17 of 30) and `7i` (6 of 35) are hit most, and 33 of the rows are on sw061b.

- **Seen and inferred.** In 50 of the 53 rows the second entry stands as a gap below 1 ms, 88 gaps in all, 86 of them below 0.01 ms. The next longer gap of the table has 2.83 ms. On lines 396, 1637 and 1802 only `nClicks` shows it. Ten of the codas were recorded by a second tag, and there every click stands once.
- **The joined codas.** The pauses at which we cut last 0.30 to 0.77 s. None of the 3,417 other pauses between two codas of one voice in one bout is as short, the shortest has 0.81 s.
- **The two tables now agree.** After the repair every coda of S19A on the 22 tags that it shares with [S01](../../SOURCES.md#s01-dominica-dialogues) has its partner there, gap for gap within 2 ms. S01 has 14 more rows, of one or two clicks. The 134 rows of sw103a have none in S01.
- **Line 3228 has two clocks.** S01 puts its second and third coda 0.65 s later than the gaps of S19A do. Nothing says which is right. Every program behind a changed word or sentence ran both ways, and none of them hangs on it.
- **The same faults stand in other tables.** `allcodas` of [S82R](../../SOURCES.md#s82r-recording-identifiers) has all 76 rows. In S01 11 rows of the dialogues keep doubled clicks (lines 110, 471, 556, 1085, 1408, 1671, 1672, 1685, 2641, 2744 and 3219), and 14 rows of `DominicaCodas.csv` do. In the sheet `FULL` of [S28V](../../SOURCES.md#s28v-eastern-caribbean-codas) 17 rows have a gap below 1 ms, and in three more only the count is one too high.

**Who saw them first.** @stghoul found the tiny gaps in S82R and S01 ([#2127](https://github.com/DenisSergeevitch/whales2human/pull/2127)). @aumkara listed 21 of the 24 joined rows on 20 December ([T03](../w01-overlap.md#where-a-marked-ending-falls-inside-a-longer-row)), and @weals-theater worked with [five](../../theories/current/overlap-boundaries.md) and [seven](../coupled-labels/README.md) of them. @Takexito described on [T-446](../../theories/current/audience-identity.md) what 14 rows with a zero gap do to one study. @lemonleks met both kinds in the [list of codas that stand twice](../../tools/coda-pairs.md), @lebedevilya counted [62 rows](../../tools/corpus-hygiene.md) with a gap under 15 ms, @nekutsy, @maxtre16 and @unomat20b each traced a result to one or a few of the rows, and @Grigory1606 found eleven codas of S01 inside longer rows ([#4576](https://github.com/DenisSergeevitch/whales2human/pull/4576)). About 200 programs here already drop gaps of a few milliseconds. No page had said which results the faults touch.

**Counted by other hands.** @Grigory1606 (with OpenAI Codex) rebuilt `rows.csv` byte for byte, ran `mend.py`, and recounts [#4236 and #4240](https://github.com/DenisSergeevitch/whales2human/pull/4604) with it. Those two pages are settled there and not here. The maintainer recovered the 88 gaps and the 16 inferred clicks. @abarsegov (with Codex) ran the caller checks of #465 on every table, and all 28 survive ([table](https://github.com/abarsegov/whales2human/blob/fe057fe47bb8d1f6226a7e093f8b4d4d80d53e1f/experiments/window-lines/README.md)). @vivogf saw that the [list of codas that stand twice](../../tools/coda-pairs.md) has to be made again after the cut.

Owners who counted their own studies again on the repaired tables:

- **@weals-theater** (with OpenAI Codex): the timing gain of #4410 ([#4910](https://github.com/DenisSergeevitch/whales2human/pull/4910)) and the margins of #3974 ([comment](https://github.com/DenisSergeevitch/whales2human/pull/3974#issuecomment-8182117051)) stand. T-770, T-3462, T-3595, T-945 and T-2992 come out as on this page ([comment](https://github.com/DenisSergeevitch/whales2human/pull/770#issuecomment-8185089389)). Of the 53 repeated clicks the one on line 2238 alone changes the word of T-770.
- **@gulldan**: T-1079, the same numbers, and the part that was too slow for us ([table](https://github.com/DenisSergeevitch/whales2human/pull/1079#issuecomment-8185423960)).
- **@lemonleks** (with Claude): all five numbers of T-949, the same ([comment](https://github.com/DenisSergeevitch/whales2human/pull/949#issuecomment-8185080309)). Of the 32 ways to complete the openings in T-3263, 4 pass on the table as published and none once every click is listed once, the same as here ([comment](https://github.com/DenisSergeevitch/whales2human/pull/1408#issuecomment-8187340515)).

## What holds

- **The slowdown near the end, repeated on this table** ([W01](../../discoveries/closing-retagged.md)): 49 of 51 against 31.2 expected, then 53 of 56 against 33.2 and 55 of 57 against 34.2.
- **The clue in the fourth click, repeated on this table** ([W04](../../discoveries/fourth-click-dominica.md)): 29 of 62 against 7.7 on every table.
- **The lead that two voices change together** ([T-1752](../../theories/current/joint-switch.md)): +.050 (p .040), then +.052 (.035) and +.044 (.069). Without the 77 rows, which decides here, +.055 (.027). It stays the lead it was.

## What was run

[programs.csv](programs.csv) has every program and what became of it, [commands.csv](commands.csv) the commands whose output changes or that stop. `python3 -I check.py` prints the counts of this page. [choose.py](choose.py) drew the list from `main` at `c311eadb09` of 28 December. The rule of the plan picked 2,659 programs. The others reach the table through a loop, a name of the page's own or the output of another program.

| Result | Picked by the plan | All |
| --- | ---: | ---: |
| **Another output** | 1,500 | 1,936 |
| The same output | 301 | 400 |
| Stops on a repaired table | 54 | 81 |
| Too slow here | 71 | 100 |
| Runs, but does not open the table | 84 | 327 |
| Does not run here: a file, a sound or a step by hand is missing | 324 | 1,078 |
| Needs the 417 MB click list of S429C or sound | 74 | 290 |
| No command that starts it | 239 | 239 |
| Not started, or only starts other programs | 12 | 25 |
| Together | 2,659 | 4,476 |

- **Past their own checks.** 334 programs stop on every repaired table at a check of their own. Nearly all of these ask for a number, a list of lines or a file of the published table. We ran the programs again without them. Such a run counts only if the program then still prints the published output on the published table.
- **Some checks are right to stop.** [tempo_window.py](../tempo_window.py) and [benchmark.py](../prefix-order/benchmark.py) ask for a known type in every row, and line 396 has none until its three codas are cut apart. [partner_bits_marks.py](../partner_bits_marks.py), [id_sourceconflict.py](../id_sourceconflict.py), [splice-slot_check.py](../splice-slot_check.py) and [analyze.py](../prefix-order/analyze.py) compare S19A with a table that keeps its doubled clicks.
- **How the outputs were read.** The runner marks an output in which a word, a p or a sign moved. We read all of these beside their pages, and 240 random ones of the rest. None of the 240 hid a changed word. But no mark had pointed to T-1268. So we also read every line in which a word of verdict changed, and searched all outputs five more times for what the marks cannot see: tails given as counts, ratios around 1, numbers written as words, every sentence before the first section of a page, and small counts in titles and first lines. The last search still found two places, sorting the checks one.
- **Two thirds of the programs with another output print no word,** 594 of the first 900. Their authors applied the rule by hand on the page. So did we, with the new numbers.
- **A small letter hid 102 commands of 95 programs from us until 29 December.** On the Mac where all this ran `s19a.csv` opens `S19A.csv`. The runner compared the names letter by letter and said that these programs do not open the table. It is mended in [#4618](https://github.com/DenisSergeevitch/whales2human/pull/4618). 87 of the 95 have run since, and we read what they print beside their pages. The other eight miss a sound, a table or a solver here, with or without the repair. Ten studies of @weals-theater and @alitsvin compare the calls that sw15_090a and sw15_090b share, and all ten hold with 228 shared clicks instead of 226 ([what moves](https://github.com/DenisSergeevitch/whales2human/pull/770#issuecomment-8187172644)). The openings of T-2937 are the ones that changed.
- Two of the changed places stood among runs that we had first set aside as too slow, and one among those that "do not run here".
- 80 programs had waited until [#4223](https://github.com/DenisSergeevitch/whales2human/pull/4223) was counted, because their commands name tables that were closed until then. They ran after it, on 29 December. [callers.py](../caller-place/callers.py) opens S19A, and its page stays as it is. So does [cap.py](../body-axis/cap.py), one of the ten studies above.

## Use it

**Use the repaired table for new work, and name it with its checksum.** It is not published here, because S19A is [link only](../../SOURCES.md#s19a-retagged-deployment). `S19A.csv` is the published file (SHA-256 `17b37605e56a21fb…`):

```sh
python3 -I experiments/s19a-rows/mend.py S19A.csv both.csv                      # both repairs, 8351d107d0d365eb…
python3 -I experiments/s19a-rows/mend.py S19A.csv clicks.csv --clicks           # every click once, 58f7b080d641f9a0…
python3 -I experiments/s19a-rows/mend.py S19A.csv exact.csv --s01 dialogues.csv # the later codas start as in S01, d8b266bf68c2402c…
```

- **Lines keep their numbers.** The first part of a cut row stays in its line, the others go to the end. `--by-time` puts them in their place in time instead.
- **Is the type your outcome?** `mend.py` gives a changed row the type of the most similar codas, so a forecast of the type from the gaps finds these rows easy. Leave the 77 changed rows out, and let that table decide. `decision_tree_coda_type` stays as listed and need not fit the repaired clicks.
- **A limit in seconds?** Run with and without `--s01`, because of line 3228.
- **Do you leave out codas that stand twice?** After the cut make the list again with `pairs` of [tools/coda_pairs.py](../../tools/coda-pairs.md). The published list does not know the new rows, so three parts would count twice (lines 3950, 3951 and 3957). Where the history of one recorder is counted keep both views.
- **Do you look up lists by line, or codas by their exact start in S01?** Take `clicks.csv` or `exact.csv`.

[replay.py](replay.py) runs any listed command on all tables and prints the lines that differ. `ORIGINALS` is a folder with the published inputs under any names, [names.csv](names.csv) has their checksums and sources:

```sh
python3 experiments/s19a-rows/replay.py ORIGINALS WORK --page theories/failed/axis-memory.md
python3 experiments/s19a-rows/replay.py ORIGINALS WORK --lot 40 --seed 1
```

The second line draws 40 of the 2,599 commands and compares each result with the list. Two draws from the list of 29 December, 11:58 UTC, with seeds 1 and 2, gave no other result than the list.

## Limits

- **The same output does not show that a study is right,** and a changed word does not show that a whale did anything.
- Programs that came to `main` after `c311eadb09` of 28 December are not covered. 86 that name the table had come by `49bf75c2db` of 29 December.
- **Not run:** what the last rows of the table above name, among them 16 programs that start more processes at once than we could give them, and 32 whose pages name an input in words of their own. A result that rests on one of these has not been checked.
- A click [marked for two whales](../../theories/current/second-voice.md) (T-2524) is another fault, and this repair leaves it.
- The repair trusts S01 for the cuts, and S01 lacks sw103a. Nothing there looks joined: the only two rows with eight clicks and a pause of 0.3 s are evenly spaced.
- We chose by reading which sentences no longer hold. A count that moves inside a sentence that stays true is not on the list, such as 26 of 29 pairs in [turns-rhythm.md](../../theories/current/turns-rhythm.md), now 27 of 30. Another reader may draw this line elsewhere.

**Next step.** New studies run `mend.py` first. [known_faults.py](../../tools/known-faults.md) says so for every plan or program that names S19A.
