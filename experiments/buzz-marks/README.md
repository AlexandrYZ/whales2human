# T-2964 · Are the marks of feeding complete?

@sergey-nechaev with Claude Code (Opus 5.6) · 25 December 2026 · [Plan](plan.md), pushed in [`a5c82ccc4`](https://github.com/sergey-nechaev/whales2human/commit/a5c82ccc4) before any new output was opened · Extended the same day after a [recount by @solucas1](https://github.com/DenisSergeevitch/whales2human/pull/2964#issuecomment-8066769278)

**No. Two of the whales tagged off Norway in 2019 chased prey through ten whole dives that our main table calls empty.** [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) says "no buzz" for 257 minutes of sw19_244a and sw19_255b in which the field team's own plots show one. We put these marks back and ran the published programs again. **Seven of 114 studies change their verdict by their own rule, nineteen more lose a sentence, and no discovery changes.** Four of the seven move from "no" to "maybe", three the other way. Only three change in every repair that was tried: T-368, T-1286 and #1295. None of the four is a sign of listening yet: three need a pair of whales that were more than 20 km apart, and the fourth still loses to a simpler rule.

The click lists of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) have gaps too. The list named sw19_243a holds the clicks of another whale, and 13 of the 40 lists that we could compare miss more than a fifth of the buzzes that a person marked. No verdict that rests on these lists changes in the main run. One sentence does.

This checks our records. It says nothing new about whales.

## How we know

A whale closing in on prey clicks faster and faster, a *buzz*. `BUZZ_pres` in S160W says for every minute whether one starts. The [cruise report](../../SOURCES.md#s300f-norwegian-depth-plots) draws the same audit over each dive, with a circle at every buzz start. We read the circles, the clock and the depth line from the vector drawings and compared them with the table minute by minute.

| Recordings of 2019 | A mark and a circle | A mark alone | A circle alone |
| --- | ---: | ---: | ---: |
| The 12 others drawn in detail | 2,115 minutes | 8 | **0** |
| sw19_244a | 175 | 1 | **140** |
| sw19_255b | 136 | 0 | **117** |

So on these pages the two agree everywhere else, to the minute. The nearest circle to the nine marks without one stands 2.5 to 124 s outside their minute.

- **Whole dives are missing.** On sw19_244a five dives in a row have no mark at all, from 15:51 to 20:14 on 2 September (UTC). Its lost minutes hold 168 circles, at depths of 323 to 1,578 m. On sw19_255b five dives between 11:04 and 18:41 on 12 September have none. Its lost minutes hold 149 circles, at 461 to 1,906 m. [output.txt](output.txt) lists every dive.
- **A third source agrees.** S429C has a click list for sw19_255b, made from the sound. It holds a buzz in 116 of the 117 lost minutes, in all 136 minutes with a mark and a circle, and in 24 of 589 minutes that are empty in both. sw19_244a has no such list.
- **This is not the gap already known.** [T-401](../../theories/failed/norway-pair-separation.md), @antonakulov, noted 165 minutes without a value at the end of sw19_244a. There the table itself says that it does not know, and we leave them alone. The minutes here say 0. We found no earlier note of them.
- **Counted again without the plots.** @solucas1 [compared the table with the click lists](https://github.com/DenisSergeevitch/whales2human/pull/2964#issuecomment-8066769278) over whole recordings and found the same gap: 118 minutes of sw19_255b with a listed buzz and no mark, against 50 to 57 on eight other recordings together.

### The minutes that no detailed page draws

The table above covers 8,809 of the 17,426 minutes of 2019 that have a value. @solucas1 pointed this out, so we checked the others too ([rest.py](rest.py), written after the score).

- **Pages that draw a whole day add 2,359 minutes, and no mark is lost there.** They show 968 buzz starts. On sw19_241a, 241b, 243a, 244a, 250a and 255c each one lies inside a marked minute. The clock labels of the other four are up to 12 s off, and there each one lies less than 30 s from a marked minute.
- **No other whole dive is lost.** 304 dives of 2019 last ten minutes or more and reach 200 m. In 15 of them the table has a value for every minute and no mark. Ten are the lost ones. One more is drawn in full, without a circle (sw19_244a, 2 September, 14:57). In three a whole click list has no buzz either. The last is sw19_259b on 16 September from 11:02: a third of it is drawn, without a circle, and its list, which is not whole, has no buzz.
- **3,540 more minutes have a whole click list,** that of sw19_259a by the table's own marks (145 of 145). A buzz starts there in 27 of 2,492 minutes without a mark, 1.1%. On drawn minutes, where the plots show no lost mark, it is 24 of 2,990, 0.8%. 17 of the 27 are on sw19_248b, most in shallow dives of one night, and none of these stands 100 s or more from a marked minute. Nothing looks like a lost block.
- **2,718 minutes have neither.** 1,155 of them are all of sw19_250b, 671 are on sw19_243a, 448 on sw19_245a, 200 on sw19_259b, 173 on sw19_241b and 71 on three others. Single marks can be missing there.

## The verdicts that change

*Put back* is the main run: `BUZZ_pres` becomes 1 in the 257 minutes. *Left out* is a check that adds nothing: the dives that lost five marks or more leave the baseline, 487 minutes. *From clicks* was proposed by @solucas1 and takes no mark from a plot: sw19_255b gets 118 marks from its click list, and the six dives of sw19_244a are left out.

| Study | What its rule asks | As published | Put back | Left out | From clicks | Verdict |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [A buzz after a gap](../../theories/failed/buzz-direction.md) T-368, @9yocat-rgb | a gain on three of four pairs, and one that survives without any pair | 1 pair, −.0015 | 3, +.0030 | 3, +.0025 | 3, +.0025 | retired → **candidate** |
| [Which tag starts](../../theories/failed/buzz-side.md) T-1286, @storozhukkk | .002 less error than with its own history and than with both (the smaller saving is shown), and a gain on three pairs | −.0086, 2 pairs | +.0095, 3 | +.0104, 3 | +.0109, 3 | retired → **candidate** |
| [Clock agreement](../../theories/failed/buzz-agreement.md) T01, [#1295](https://github.com/DenisSergeevitch/whales2human/pull/1295), @maximlafe | a saving of .001 | .0008 | .0017 | .0013 | .0010 | retired → **inconclusive** |
| [Depth on the next descent](../../theories/failed/dive-layer.md) T-331, @9yocat-rgb | a gain on three of four pairs | 2 | 3 | 2 | 2 | retired → **candidate**, only if put back |
| [Stroke highs](../../theories/current/stroke-high.md) T-495, @zelibobi4, the 2019 part | a gain on three of four pairs | 3 | 2 | 2 | 3 | inconclusive → **retired** |
| [Breaks in feeding](../../theories/current/paired-lull.md) T-175, @TeaOwl | a gain above zero | +.0013 | −.0005 | +.0013 | +.0015 | inconclusive → **retired**, only if put back |
| [One adjacent exchange](../../theories/failed/restart-exchange.md) T-1962, @zelibobi4 | whether moving one mark can clear two limits | 28 of 1,447 moves do | 0 of 1,591 | 47 of 1,441 | 25 of 1,495 | "can" → **cannot**, only if put back |

- **Three changes hold in all three repairs:** T-368, T-1286 and #1295, the last one by .00003. T-331, T-175 and T-1962 change only when the marks of sw19_244a are put back, and the plots are the only source for those. T-495 is on the edge: *from clicks* its third pair gains again, by .00002.
- **The four "maybe" are not yet a reason to look for listening.** T-368, T-1286 and T-331 reach their third pair only with sw19_244a and sw19_245a. T-401 puts these two whales more than 20 km apart, so a gain there can hardly come from a buzz that was heard. In T-331 a later control still speaks against the idea: its corrections, dealt out at random among the dives of the same whale, do as well in 51% of all ways (50% before). In #1295 the plain rule without the check of clocks still does better, .4818 against .4831. All four use the pairs on which the ideas were formed.
- **T-495** stays retired as a whole. It had lost on the whales of 2005 and 2017.
- **T-1962** asked how fragile the forecast of [T-810](../../theories/failed/restart-repeat.md) is. With the marks back that forecast loses on average, so no single move saves it.
- When the dives are left out, two more words move. [Feeding clicks and extra strokes](../../theories/failed/buzz-stroke-coincidence.md) T-1263, @levdikpavel, goes from retired to inconclusive, with a gain of −.0001 before, −.0004 with the marks put back and +.0001 without the dives. [Mid-dive strokes](../../theories/failed/concurrent-stroke-change.md), @SeiOkami, [#2364](https://github.com/DenisSergeevitch/whales2human/pull/2364), reads no marks, but keeps 29 of its 34 pairs of dives where it asks for 30, so "unsupported" becomes "inconclusive coverage".

With so many limits, a small push will send some numbers across. A number that crossed says that the result was weak, not that the new side is the right one.

## Same verdict, but a sentence no longer holds

| Study | On the page | Put back | Left out |
| --- | --- | --- | --- |
| [Feeding buzz starts and zeros](../../theories/current/buzz-start-credit.md) T-2566, @karasunokami | "earned 70% of a small improvement. That majority depended on two encounters" | 78%, and it holds without any one pair. It leads and beats its controls in 40 of 81 clock settings, 72 before | 94%, the same; 37 of 81 |
| [Buzz recency](../../theories/failed/buzz-recency.md) T-95, [#374](https://github.com/DenisSergeevitch/whales2human/pull/374), @GusevV1987 | "Even choosing the timing weights after seeing the answers cannot improve our fixed paired forecast on all four experiments" | Some weights can, for recent buzzes and for old ones alike | They can |
| [Where feeding clicks occurred](../../theories/failed/buzz-locality.md) T-273, @Waland2 | "Its own history gave a better forecast on average. On all four pairs, hiding the order of the first whale's marks [...] improved the two-whale forecast" | The two-whale forecast is 0.3% better than own history, 1% asked. Hiding the order helps on three | Own history wins again; on three |
| [Two matching minutes](../../theories/failed/buzz-clustering.md) T-581, @apodgaiko | "The adjustment raised error on all four deployments" | On three | On two |
| [Which minute has a start](../../theories/failed/buzz-timing.md) T-1006, @artkruglov | "The forecast worsened on all four test pairs" | On three | On four |
| [Movement toward a buzz](../../theories/failed/buzz-depth-target.md) T-163, @Waland2 | "The forecast got worse on three of four whale pairs" | On two | On three |
| [Levelling off](../../theories/failed/buzz-level.md) T-300, @lazarevtill | "worse on three of four tag pairs" | On two, and +.0006 on average instead of −.0002 | On three |
| [Passing an earlier depth](../../theories/failed/layer-pass.md) T-629, @weals-theater | "adding the buzz flag made it worse on three of four later pairs" | On two | On three |
| [Two feeding depths](../../theories/failed/coda-1110.md) T-1110, @weals-theater | "slightly worse on three of four evaluation experiments" | On one. It saves .0015, .002 asked | On one, .0002 |
| [Repeat after a restart](../../theories/failed/restart-repeat.md) T-810, @zelibobi4 | "helped predict a repeat on two of four pairs" | On one, and +.0062 becomes −.0027 | On two, +.0077 |
| [Delayed buzz](../../theories/failed/delayed-buzz.md) T-95, [#160](https://github.com/DenisSergeevitch/whales2human/pull/160), @vezmenov | "helped two pairs and hurt two" | Helps one, hurts three | The same |
| [Buzzes at similar depths](../../theories/failed/buzz-layer.md) T-442, @gulldan | "gave no reliable gain over the second whale's own history" | Error .1227 against .1236; it was .1391 against .1330. It saves .00099 over both histories, .001 asked | .1271 against .1270, .0008 |
| [Buzz recency](../../theories/failed/buzz-recency-746.md) T-746, @TeaOwl | "Even choosing pairs with knowledge of the answers reached at most 43.01%" | 51.7%. The score itself goes from 42.5% to 47.9%, 60% asked | 51.9%; 50.6% |
| [Matching vertical speed](../../theories/failed/buzz-velocity.md) T-518, @SergeyRolich | "Even a smaller positive weight on this same adjustment would have lost on every pair" | Not on 244a and 245a. At full weight it still loses on all four | The same |
| [Hunting depths](../../theories/current/prey-profiles.md) T-1787, @ERuban | "retained 80%", and without pair 241 "just +0.14 points" | 75% and +1.85 points | The program stops |
| [Azores controls](../../theories/current/azores-decoys.md) T-340, @TeaOwl | "slightly lower forecast error than matched Azores tags in all four experiments" | In three | In three |
| [Stroke restart](../../theories/current/stroke-restart.md) T-170, @TeaOwl | "The average error fell slightly when using the buzz indicator" | It rises, .2553 to .2605. Before, .2537 to .2517 | Too few cases for an average |
| [Feeding-start spacing](../../theories/failed/feeding-start-spacing.md) T01, [#1495](https://github.com/DenisSergeevitch/whales2human/pull/1495), @SeiOkami | "saved only 0.000126 Brier loss" | It costs .00028 | It costs .00003 |
| [Peak placement](../../theories/failed/peak-placement.md) T01, [#1269](https://github.com/DenisSergeevitch/whales2human/pull/1269), @axlsane | "a small improvement [...] on each of four deployments", and .000050 over own history | On three, and a loss of .000013 | On three, and a loss |

## The click lists of S429C

**The list sw19_243a belongs to another whale.** 91% of its 135,228 clicks stand on the list of sw19_241a, two days older, at the same time since the start of the recording, to 2 ms. By chance 7% would. No other two lists share more than 3%. Of the buzzes plotted for sw19_243a it holds 8%.

**Where a person marked the buzzes, many lists are short.** The lists hold 2,490 of 3,349 buzzes (74%) marked in [S101B](../../SOURCES.md#s101b-buzz-tables) at 100 m or deeper, and between 55% and 100% of the starts plotted for 2019, sw19_243a and sw19_248a aside. Lists below 80%: sw05_199a and b with none at all, sw05_199c, sw08_152a, sw09_141a, sw10_147a, sw10_149a, sw17_186a, sw19_241b, sw19_243a, sw19_245a, sw19_248a and sw19_259b. [recordings.csv](recordings.csv) has the shares. For the other 110 lists we found no marks by a person.

A list without a buzz also shows a gap in the clicks there, so a hunt can pass for a rest. We scored the 28 studies that read sw19_243a or take buzzes from these lists: without sw19_243a, which decides, and again on whole lists alone. The word stays in all 28 without sw19_243a.

- **One sentence falls,** and its section says that it had no plan. [Click gaps](../click-gaps/README.md) T-2438, @Danikanik, finds 14 of 55 silences of two minutes in which whales off Norway stayed deep. Twelve of the 14 come from sw19_243a, sw19_241b and sw19_259b. Without sw19_243a 5 of 45 are left, on whole lists 2 of 23. The main result gets firmer: a gap of eight minutes meant a visit to the surface in 206 of 209 cases, 197 of 198 without sw19_243a and 142 of 142 on whole lists.
- **By the letter only, on whole lists.** Six studies would end otherwise by the rule of their own plan.
  - Three lose sw19_241b and with it a whole date. Checks A1 and A2 of the [thirty](../../theories/failed/thirty-checks.md) in T-429, @lazarevtill, ask for two dates and would give no verdict instead of "failed". [Clicks before a buzz](../../theories/failed/before-buzz.md) T-2082, @Waland2, asks for both of its encounters and could not be scored. [Toward a companion's buzz](../../theories/failed/towards-buzz.md) T-2061, @kateryna-che, goes from p .118 to .075 without the buzzes of sw19_241b ([whole.py](whole.py)). Without that date altogether it is .040, a row that its page prints and calls one of four, not corrected.
  - Three by @boris-timofeenko stand close to a limit. [A set number of clicks](../../theories/failed/click-budget.md) T-1926 leaves open whether time alone ends a hunt. That rests on two short lists: without sw10_147a and sw10_149a the slope of its listed tags is +.10 (−.18 to +.29) instead of +.22 (−.08 to +.53), and its plan would say "by time". [A rest before a longer hunt](../../theories/failed/breath-ahead.md) T-1862 goes from "little planning" to "undecided": the interval ends at +.30, before at +.17, and .2 was asked. [A beat through silence](../../theories/failed/silent-beat.md) T-1833 goes from "does not" to "undecided", from .0250 to .0252 with a limit of .025. Its page had already called this too close.

## How close the others are

The other 88 studies on S160W keep their word, and we found no sentence on their pages that falls: 86 with other numbers, two with the same. So do 18 of the 28 on S429C with other numbers, and three with the same output. [decisions.csv](decisions.csv) has a row for each: what its rule asks, the word on the page, the word now and what moved.

T-442 above now ends .00001 short of its limit. The one discovery that reads these marks, [T-2258](../../discoveries/slow-click-hunt-over.md), stands: its test is on whales of 2005 and 2010.

## What this cannot clear

- **2,718 minutes of 2019** that no page and no whole click list covers, as said above.
- **The marks of 2005 to 2017** in [S148M](../../SOURCES.md#s148m-norwegian-minute-records) are unchecked. The report draws those of 2016 and 2017 on pages of 9 to 15 hours, too coarse for minutes.
- **Three columns cannot be repaired.** `state`, `NF_prob` and `LRS_prob` of S160W come from the authors' model, which used the marks. For studies that read them only the run without the dives is a fair check.
- **110 of 150 click lists** have nothing to be compared with. Some look short, among them sw03_253a, b and c, sw21_215b, sw21_230a and pm10_228b. They stay in.
- We do not know how the marks were lost. That both whales lost whole dives in a row suggests a step of the file's making, not a slip of the ear.
- All recordings are reused, and we had seen the fault before we wrote the plan. Everything here is exploratory.

## What was run

Every command on the pages of `main` at `b0a770703`, with [tools/rerun.py](../../tools/rerun.md): twice on the published files, then on the repaired ones. A program counts if it reaches the word `BUZZ_pres` or the file `clall.txt` by itself or through a program that it imports or names ([reach.py](reach.py)). [commands.csv](commands.csv) has a row for each command, with how it ended or why it was not run.

- **S160W, 385 programs.** 262 ran, 42 of them by hand because the tool cannot follow their command. With the marks put back 176 print something else, 57 the same, 20 never open the table, and 9 stop at their own check of the published numbers or want the output of a score. The other 123 were not run. About half of them read other recordings or no marks, and most others are second programs of a study whose score was run.
- **S429C, 571 programs:** 556 that reach `clall.txt` and 15 that only get it in their command. 132 ran, 36 of them by hand. Without sw19_243a 50 print something else, 81 the same, and one never opens the archive. The other 439 were not run: 392 take a fixed set of recordings without sw19_243a, 14 keep to the authors' list of tags used, which lacks it, and commands.csv gives the reason for the other 33. We searched the code of all of them for this and read it where the search was not clear.
- **Whole lists alone.** 37 of these programs stop, because they name a list that was taken out. 31 belong to eight of the 28 studies. For six of these we took the row that their own output gives without that date, T-2061 has whole.py, and T-2082 cannot be scored. The other six programs read search clicks, not buzzes, and we left it at that.

**What differs from the plan.**

- Added after the score: [rest.py](rest.py), and the column *from clicks*. @solucas1 ran the seven programs on that table and again without the 487 minutes. We ran them on our own copy of it, by hand. All values agree.
- The plan asked for every published command. On S429C we ran only the programs that sw19_243a can reach. [T-2481](../sonar-audit/README.md), @Danikanik, had run 113 commands without all 32 whales exposed to sonar, sw19_243a among them, and found no changed verdict.
- Not run although they take every list: `silent-beat/score.py` of T-1833 needs a file of S1767C that we do not have. Its verdict comes from `shuffle.py`, which prints the same interval. [T-2729](../../theories/current/hunt-clock.md), @weals-theater, gives its scores without the exposed whales on its own page, with the same directions.
- The plan did not say how a marked buzz is found on a click list. [lists.py](lists.py) asks for a listed buzz within 1 s of the interval marked in S101B, and within 5 s of a plotted start. sw19_248a has no plot of its own and is compared with those of sw19_248b, the other tag on the same whale, over its own hours.
- S243C adds nothing. Its seven tags carry the same marks as S101B.
- The run without the dives was read for every study in the two tables above and wherever a program prints a verdict, not for every number of the other 88.
- Four programs ran with `python -O`, which skips their checks of counts. Under Python 3.15 the tool stops programs that ask for a file's size. We used it with a one-line repair. It also reports the size of the published file. With a shorter one pandas 3.1 reads past the end and stops, so five second programs were run by hand. Those runs answer a check of the archive's SHA-256 with the published one, as the tool does.

## Until the tables are mended

Read S160W through `plots.py repair` and give the result with both tables. Leave out sw19_243a, and take buzzes or pauses only from lists that [recordings.csv](recordings.csv) calls whole.
