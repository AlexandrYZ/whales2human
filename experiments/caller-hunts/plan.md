# Plan · T-4223 · Does a hunt begin where a sperm whale has just called?

Owner @sergey-nechaev, by Claude Code (Opus 5.6). Follows [T-2152](../../theories/failed/coda-then-hunt.md) by @ponikarovskii.

**This text, [the calls](rows.csv), [the program](callers.py) and [what it can see](gate.txt) are public before anybody looks at what the callers do.** The score is run once, **not before 29 December 2026, 12:00 UTC**, and only after the outputs of [T-3198](https://github.com/DenisSergeevitch/whales2human/pull/3198) are public. Both ask the same calls, and until then nobody opens the clicks beside them. Everybody is asked to look for faults before that.

**Rebuilt on 28 December, before any score:** @abarsegov showed that the first version called something a forecast that nobody can know in time. There are now two questions, and only the second one is a forecast. **Changed once more at 02:53 UTC:** @siriusfreak [checked the plan](https://github.com/DenisSergeevitch/whales2human/pull/4223#pullrequestreview-6525260747) and found that a hunt under way could pass as silence, and that some rules stood in the program only ([what changed and why](#changes-before-the-score)).

## Question

Off Dominica, tagged whales that had been silent often switched on their hunting clicks where a call of their own ended: within 30 s in 19 of 106 cases, where 2.5 are usual. **Do other whales, in another sea and heard by another instrument, do the same?**

| | 1. Does a hunt begin where a call ends? | 2. Can it be foretold after any row? |
| --- | --- | --- |
| **Sound** | A call: a row of 5 to 14 clicks like a coda, or several such rows from one direction less than 60 s apart | One such row |
| **Moment** | 3 s after the last click. **A look back:** that no row follows is known only a minute later | 3 s after the last click. **A forecast:** nothing later is used, and it stays whatever follows |
| **Who is asked** | Calls out of silence: no steady clicks from there from 45 s before the call to 3 s after it, and in these 3 s not one slow click | The same for the row. After a forecast the next one for this direction waits 30 s |
| **Expected** | Steady clicks, as of a hunting whale, begin from the same direction 3 to 30 s after the call | The same after the row |
| **Compared with** | The same calls at all other times of the same recording at which they come out of silence too. And with hunts that had ended just before a call | The same |
| **Cases with room** | 138 calls, 98 recordings, 26 encounters | 203 rows, 106 recordings, 26 encounters |

"The caller" is whatever whale lies in that direction. At 2 km the 10 degrees are 700 m from side to side, so a companion there cannot be told apart. The unit is the call or the row, for the uncertainty the encounter: dates at most two days apart, at all recorders together. The chain of dates runs over all 181 calls, or all 445 rows asked, with or without room and forecast. No listener takes part. This asks what a call says about the next move of the whale that made it or of one beside it (stage "Caller" of the [progress bar](../../README.md), now at "found").

## Why ask

- **T-2152** is the closest result: 24 of 128 hunts off Dominica started 7.5 to 52.5 m below the whale's own coda, 7.9 expected. In the Azores 13 came and 8.5 were expected, p .074, not held. It measured depth, not time, and asked for the wait in seconds as the next test.
- [T-1623](../../theories/failed/sonar-wait.md) by @kateryna-che found a weak lead the same way on the same tags. [T-3469](../../theories/current/caller-pause-resume.md) by @aklto asked it for pauses below 100 m. 108 of its 116 codas came on the climb, so it could not decide.
- All of them used tags, mostly of the same whales off Dominica. The [recorders at Blake Escarpment](../../theories/current/blake-calls.md), off the south-eastern United States, have heard hundreds of calls of sperm whales, and nobody has asked them what the caller does next. No tag of S429C or S19A was worn there. So no encounter is shared.

## Where the rule comes from

These whales have been looked at many times. Everything here is **exploratory**, and the rule was chosen on it ([program](tags.py), [output](tags.txt)). Codas are from [S19A](../../SOURCES.md#s19a-retagged-deployment), clicks from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), depths from [S06](../../SOURCES.md#s06-depth-and-posture): 22 tags on 14 dates.

| Out of silence | A hunt begins within 30 s after | Usual | A hunt had ended within 30 s before | Usual |
| --- | ---: | ---: | ---: | ---: |
| **1. The wearer's own calls** | **19 of 106 (17.9%)** | **2.5** | 1 of 87 | 1.3 |
| … no coda of another whale within a minute | 7 of 22 | 0.4 | 1 of 15 | 0.5 |
| Calls of other whales, as heard by the tag | 9 of 94 | 1.5 | 1 of 86 | 1.1 |
| … no coda of the wearer within a minute | 1 of 21 | 0.3 | 1 of 21 | 0.3 |
| **2. The wearer's codas with a forecast** | **20 of 278 (7.2%)** | **6.8** | 2 of 255 | 3.6 |
| … no coda of another whale in the minute before | 8 of 60 | 1.7 | 2 of 61 | 1.1 |
| Codas of other whales with a forecast | 19 of 365 | 7.1 | 1 of 340 | 4.4 |
| … no coda of the wearer in the minute before | 4 of 130 | 1.9 | 1 of 121 | 1.4 |

*Usual: how many hunts would begin if every call stood 1 to 10 minutes earlier or later, where it comes out of silence too. The test below moves all calls of a recording together, so its usual numbers are not the same quantity.* A [second program](second_tags.py) in plain loops, by the same agent, gives the same [counts](second_tags.txt).

- **It is quick.** From the end of the call to the first steady 15 s it takes 4 to 7 s in the middle half of the 19 cases, and 6 to 18 s after a coda with a forecast. The hunts come on 10 of the 14 dates, at most 4 on one.
- **Depth alone does not explain it.** Whales call on the way down, and on the way down they begin to hunt. But at silent moments of the same depth (within 15 m) and the same sinking (within 0.3 m/s) 4.3 hunts would begin after the calls, not 19, and 5.9 after the codas with a forecast, not 18 (counted where there are at least twenty such moments: 98 calls, 250 codas). All 19 calls were made while sinking. After the 57 calls above 100 m of whales that were not sinking no hunt began.
- **Whales that go down together call together.** After calls of others the wearer's hunt begins more often than usual too. So on a recorder a "yes" may be about the caller or about a whale beside it.
- `Focal` = 1 marks the wearer's own codas. On the tags with public sound that label [goes by loudness](../../tools/known-faults.md), so some "own" calls may be a neighbour's.

## Data of the test

- **Calls:** [rows.csv](rows.csv), made by `callers.py make` from the public list of T-3198 at [`b3a80b1bfc`](https://github.com/sergey-nechaev/whales2human/blob/b3a80b1bfc/experiments/coda-answer/rows.csv). It has 802 rows like a coda, found by @yesetsissenov, @lemonleks and us. T-3198 asks 445 of them, in 129 recordings from June 2018 to July 2020: the others show no pulses of a sperm whale, or have none near, or were heard by the recorder beside. How they were found stands in [its plan](https://github.com/sergey-nechaev/whales2human/blob/b3a80b1bfc/experiments/coda-answer/plan.md).
- **What that list knew afterwards.** The search looks no further than 3 s before and after a row. But a row is asked only if some whale clicks within two hours of it, before or after, and not on days of other animals. 48 of the 203 rows of question 2 show no clear pulses themselves. They are asked because sperm whales are marked at that hour, up to two hours before or one after, or because a row with pulses from the same direction lies beside them. So a reading must also stand on rows with pulses alone (rule 11), and two lines without a vote ask rows that T-3198 left out because no whale was near.
- **Clicks:** the public tables of [T-2986](../../tools/whale-minutes.md) by @lemonleks, made from the sound of [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive): time, direction, loudness. 18 of the 129 recordings are not in them and come from [a second table](https://github.com/lemonleks/whales2human/releases/tag/coda-clicks-2) of the same detector. [inputs.csv](inputs.csv) has every file with its SHA-256. No sound is needed.

**What has been seen before.** The times and directions of all calls. At moments at least 20 s from every call, the clicks of whales 15 degrees or more to the side of the caller (gate of T-3198). From how deep [41 of the callers](../../theories/current/caller-place.md) called: 28 of them above 300 m, as off Dominica. At 104 of the 445 rows what whales in other directions did ([#3090](https://github.com/DenisSergeevitch/whales2human/pull/3090), [#3099](https://github.com/DenisSergeevitch/whales2human/pull/3099)), and since the score of [T-3198](https://github.com/DenisSergeevitch/whales2human/pull/3198) at all of them. T-3312 also placed 1,172 stretches of hunting in these recordings, and found that ten of 373 calls came in from low, seven of these from within 6 degrees of a whale that hunts somewhere in the same recording. It did not ask when. As far as we know, nobody has looked at what comes from the caller's own direction just before or after a call. **Whoever has, please say so here before the score.**

## Rules

Angles are between directions in space, given by `bearing` and `height`. An angle of exactly the limit is outside. A stretch of time holds its first moment and not its last when clicks are counted. A window lies in it if all its 15 s do. It begins between two moments if its first second is not before the one and not after the other. *a* is the first click of a call or row, *z* the last, in milliseconds.

1. **Calls, for question 1.** The rows of a recording are taken in the order of their first clicks, all 802, asked or not. A row joins the earliest call that ended less than 60 s before it and whose last row lies within 10 degrees of it. Otherwise it begins a new call. A call counts if T-3198 asks at least one of its rows. Its direction is the mean of its rows.
2. **Forecasts, for question 2.** The rows T-3198 asks, in the order of their last clicks, each in its own direction. A row gets a forecast 3 s after its last click, unless it begins less than 30 s after the last click of a row within 10 degrees that has got one.
3. **Clicks** centred below 4.6 kHz that the tables do not mark as surface echoes. Clicks within 6 degrees of one of the 802 rows, from 0.01 s before its first click to 0.12 s after its last, are taken out: they are calls and copies of their clicks, not hunting. A recording that is in neither table is left out.
4. **Regular interval.** It differs by less than a quarter from the median of the eleven intervals around it (five before, five after, fewer at the ends), and that median is more than 0.4 and less than 2 s. The clicks of a coda come faster: the slowest row asked has 0.345 s from click to click.
5. **Steady clicks from a direction.** A window of 15 s that begins at a whole second and ends inside the recording. Of the clicks of the window within 13 degrees of the direction, count for each how many others lie within 3 degrees of it. This is done once, with all of them. Start with the one that has most, the first of equals. It must have six or more. The middle of it and its others (median of *x*, of *y* and of *z* of the directions, scaled to length one) is the direction of a whale. If it lies within 10 degrees of the call, take all clicks within 3 degrees of it, drop each that comes 0.12 s or less after the one before, dropped or not, and count regular intervals: six or more make the window steady. If the window is not steady by this whale, set aside this click and all within 6 degrees of the whale, and go on with the click that has most others among those left, by the first count.
6. **Room.** The recording, in whole seconds, must hold 45 s before *a* and 45 s after *z*. **Out of silence:** no steady window lies between *a* − 45 s and *z* + 3 s, and no slow click comes from within 10 degrees between *z* and *z* + 3 s. A click is slow if no other within 6 degrees of it comes more than 0.12 and up to 0.4 s before or after it. So a hunt that has begun already is no forecast, and a coda nobody has found does no harm. A copy of a click within 0.12 s does not hide it, and neither does another whale more than 6 degrees aside. Of the seconds at which a whale hunts all the time, 2 to 3% pass as silent by this rule, and a third to two thirds did by the first one ([gate](gate.txt)). The first one stays as a line without a vote.
7. **A hunt begins:** a steady window begins between *z* + 3 s and *z* + 30 s. Windows across *z* + 3 s count for neither.
8. **The mirror image.** Do hunts begin after calls, or do calls merely stand beside hunts? The same with time running backwards: No steady window begins between *a* − 3 s and *z* + 30 s, no slow click comes from within 10 degrees between *a* − 3 s and *a*, and a steady window lies between *a* − 45 s and *a* − 3 s: a hunt had just ended. The forecasts are chosen anew, from the last row to the first. For every encounter we take the hunts that begin, less the usual number (rule 9), less the same of the mirror image. If calls merely stood beside hunts, this could as well have the other sign. So 9,999 times every encounter gets its sign by a coin. *p of the turn* is the share of these sums and the true one, 10,000 in all, that are at least as large as the true one.
9. **Usual.** All calls of a recording that come out of silence are moved together by 0, 1, 2 … whole seconds, round the end of the recording. A place counts if all of them come out of silence there too, which needs room as well. The true place is one of these. The usual number of hunts is the mean over the places. If calls and hunts have nothing to do with each other, the true place is like any other. *p:* a place is drawn for every recording by itself, 9,999 times (numpy's `default_rng(2152)` for the whole score, 999 times in made-up studies). *p* is the share of the draws and the true places, 10,000 in all, with at least as many hunts as the true places.
10. **Uncertainty.** The excess is the number of hunts less the usual number, per call out of silence. For its 95% interval the encounters with a call out of silence are drawn anew 2,000 times, and each time the sum of hunts less usual numbers is divided by the sum of calls (2.5th and 97.5th percentile). The upper end is at least that of the exact interval for the counts (Clopper and Pearson), less the usual share.
11. **Three conditions.** Without any one encounter at least half of the excess is left. Callers with pulses alone show at least half of it, with the places of rule 9. *p* of the turn is .05 or less. For question 1 a call has pulses if one of its rows shows them or stands beside such a row, for question 2 if the row itself shows them.

**Of the calls** 181 count and 138 have room, the largest encounter has 20. 106 have pulses. The other 32, of 2018, are known by place and hour alone. 67 are one row, 19 last longer than a minute, the longest 146 s. **Of the rows** 243 get a forecast and 203 of these have room, the largest encounter has 29. 155 show pulses. (With the forecasts of the mirror image, which is chosen the other way round, the rows stand in 107 recordings, as the gate says.)

**Reading.** For each question the first that applies:

| | Reading |
| --- | --- |
| Fewer than 40 calls out of silence, or fewer than 10 encounters with one | **too few calls** |
| *p* > .05, and for question 1 the interval ends below 5 in 100 | **less than off Dominica if all are heard.** 5 is the mean excess if all callers do as the tagged whales and are heard hunting ([below](#what-could-this-study-detect)). It is no word on callers of whom only a part is heard |
| *p* > .05 otherwise | **cannot tell** |
| Less than half of the excess is left without one encounter | **it hangs on one encounter** |
| Callers with pulses alone show less than half of it | **not shown for callers with pulses alone** |
| *p* of the turn > .05 | **calls stand beside hunts, before or after we cannot tell** |
| None of these | **the rule of Dominica holds here** |

**Question 2 is read only if question 1 reaches the last line.** Then both together say "holds" by accident in no more than 5%. If question 1 says anything else, question 2 has no reading, whatever it shows: the page prints its numbers and what it would have said, and calls that at most a lead for new calls. Without a call this came up 3 times in 200 rehearsals. The prediction fails unless question 1 reaches the last line, and the forecast fails unless question 2 does. If only question 1 does, the page says: hunts begin where calls end, but after a row nobody can tell yet. The page prints the share, the usual share, the interval and the mirror image beside every reading. *p* takes recordings of one encounter for independent. So if the interval, which is drawn by encounters, does not lie above 0, the same sentence says so.

**No vote:** without the recordings that [T-1545](../adeon-coupling.md) keeps closed for click timing between whales (26 calls, 43 rows). We time no two whales against each other, but the result must be readable without them. Calls of one row and of several. Without rows slower than 250 ms from click to click, which could be hunting. Each recorder. For question 2 also the rows left out because no whale clicked within two hours (224 rows with room in all), and only rows with pulses of their own, whale near or not (177): these were chosen by nothing that lies later. Hunts within 15, 60 and 120 s, out of 30, 75 and 135 s of silence. There a new forecast for the same direction waits as long as the last one runs, so question 2 has other rows. Whales within 6 or 15 degrees of the call, in rules 5 to 8. The 10 degrees of rules 1 and 2 stay. 8 or 10 regular intervals, and then the densest click needs as many others too. Intervals of 0.3 s and more, for slow clicks as well. Slow clicks as first published: no other from within 10 degrees of the call 0.4 s or less from it. And every hunt that begins after a call, with its wait. If many begin within 4 s, their first clicks may have been taken for a call, and the page will say how many.

**A second program.** [second.py](second.py) counts rules 1 to 9 and 11 again in plain loops, with both *p* exact, written from this text by the same agent. So it tests the wording, not the idea. In eight sets of recordings without a call it gives the same counts and the same usual numbers, the same answer for all of 2,287,451 single windows, 73,169 of them steady, and the same 156,895 slow clicks. It is run beside the score.

## What could this study detect?

None of these checks used a recording with one of the 802 rows. The smallest effect that matters here is one call in ten, half of what the tags show: below that a call would say little about the caller.

**Tagged whales in the place of the callers** ([laid.txt](laid.txt), last part of [tags.py](tags.py)) come closest to the real test. Each recording with a call is exchanged for another of the same recorder in which nobody has found one, with all the clicks in it. Into this we lay a piece of a tagged whale's record, in the direction of the call. 22% of its codas become rows, so that as many stand together as at Blake Escarpment. The others stay in as clicks, and so do the codas of its companions, up to 5 degrees beside it. And the recorder misses clicks: whales that it follows are steady in 80 to 85% of the time from their first click to their last, and tagged whales look like that once 30% of their clicks are taken away at random. So 30% are taken away. 200 made-up studies each:

| The callers … | More than usual, in 100 | 1 holds | 2 holds | Both |
| --- | ---: | ---: | ---: | ---: |
| do as the tagged whales, and all are heard hunting | 5.0 | **67%** | **32%** | 31% |
| … and no click is missed | 6.0 | 78% | 52% | 51% |
| … but only half of them are heard | 2.3 | 28% | 10% | 9% |
| … but only a quarter | 1.1 | 12% | 4% | 3% |
| do as the companions of the tagged whales | 2.9 | 23% | 18% | 12% |
| *hunt as at other silent moments of the same depth and sinking* | −0.5 | 1% | 0% | 0% |
| *… and every coda becomes a row* | 1.1 | 6% | 0% | 0% |
| *hunt as at any other silent moments* | 0.1 | 2% | 0% | 0% |
| *… and every coda becomes a row* | 1.1 | 5% | 0% | 0% |

In the last four lines a call says nothing about what comes, but a hunt puts an end to the calls.

- **"Holds" will mean something, anything else little.** Even if all callers did as off Dominica, question 1 would miss it in one study of three, and question 2 in two of three. A whale that points away from the recorder is not heard at all.
- Each piece was drawn by itself. Real callers of one encounter share their mood, so the real chances are lower than in this table.
- **If question 1 holds with an excess of 4.4 in 100 or less, the same sentence says that a hunt which merely ends the calls reaches as much in one study of twenty** (the lines in which every coda becomes a row).
- The clicks laid in have no copies, while those of the recorder do. Rules 5 and 6 leave copies out.

**Calls laid beside hunts** ([gate.txt](gate.txt)). Into 1,786 recordings without a call we laid the calls as they are, up to 24 times each. After 0.3% of the calls out of silence, and after 0.4% of the rows, a hunt began by accident. Then some of them were laid just before a hunt that our rules find there, or just after one. 400 made-up studies each (seed 2152), with all readings. None failed to be scored.

| Calls laid just before a hunt | 1 holds | Rows laid just before a hunt | 2 holds |
| --- | ---: | --- | ---: |
| none | 0% | none | 0% |
| 5% | 31% | 4% | 41% |
| **10%** | **75%** | 8%, and 1% just after one | 67% |
| 19%, and 2% just after one | 93% | 12% | 96% |
| 10%, and 10% just after one | 6% | 8%, and 8% just after one | 7% |
| 19%, and 19% just after one | 7% | 12%, and 12% just after one | 11% |
| *With half of the recordings:* 10% | 30% | *With half of the recordings:* 8% | 40% |
| *19%* | 77% | *12%* | 70% |

The planted ones are spread evenly over the encounters, and only hunts that the rules find were used. So these shares are too kind, and those of the first table are the ones to go by.

**The caller is simply there.** At other times often no whale lies in that direction, and the usual share could be low for that reason alone. So we also laid calls at silent moments of whales that hunt at another time of the same recording: at any such moment, or only before the first hunt, for a quarter, half or all of the calls. In these twelve sets of 400 studies question 1 held in at most 0.2% and question 2 in at most 0.8%. The usual number came out higher than what was seen, by 0.6 to 5.1 in 100. So where this is true, the excess is understated.

**[Rehearsed](rehearsal.txt)** 200 times, with every recording of a call exchanged for one without: question 1 said "less than off Dominica if all are heard" 184 times and never "holds".

## What no result can settle

- **Caller or companion.** The recorder knows a direction, not a whale. So "holds" says that a hunt begins where a whale has called, not that the caller begins it. On the tags both begin to hunt after calls. What could tell them apart is the size of the whale: the time between the pulses inside a click, in the call and in the hunt ([T-3213](../../theories/current/blake-calls.md) has it for some calls). It needs the sound and will be tried on the hits only if the rule holds, as an exploratory step.
- **What else comes with a call.** Whales call before they part and go down, and then they hunt. The way down alone is no good rival: with tagged whales it passes in 0 to 6 of 100 studies ([see above](#what-could-this-study-detect)). But the call may mark the last moment together, or a companion may leave, and here neither depth nor company is known.
- **The first clicks of a hunt taken for a call.** The click lists of 118 tagged whales should hold no codas. Still the softest rule of the search finds 131 rows in them: 21 just before one of 2,076 hunts, and 16 just after one ([program](false_rows.py), [output](false_rows.txt)). 14 and 12 of these are from Norway. Nobody knows whether they are codas that stayed in the lists or the first and last clicks of a hunt. It matters: in the recordings without a call alone 2,788 hunts begin out of silence. If one hunt in a hundred began with such a row, the search would have found about thirty of them, more than the hunts we expect after calls. But they stand after hunts nearly as often as before them, and rule 8 is there for that.
- **Heard is not made.** A whale that turns its beam to the recorder begins to be heard. If it did so just after calling, that would look like a hunt.
- **A rhythm that a whole encounter shares.** Rule 9 and the made-up studies draw a place for every recording by itself. If whales call and hunt in one rhythm for hours, recordings of one encounter are alike, and *p* comes out too small. Rules 8 and 10 and the first condition of rule 11 go by encounters, *p* does not.
- **Cause.** A coda and a hunt that follow each other may both come from a third thing, such as the companions leaving.

## Afterwards

Whatever comes out, the page gets the output as it is. If question 1 holds, a rule written down in advance will have held on whales that were not used to choose it, in another sea. The recorder knows no single whale, so we will ask the maintainer whether that passes a check of the stage "Caller" at all, and which. If it does not hold, the page moves to the failed theories, like every prediction here that did not come true. **That refutes nothing.** Its first sentence then says how often this test misses the effect: in 33 of 100 studies if the hunting of all callers is heard, in 72 if it is heard of half, in 88 if of a quarter. What is known off Dominica stays what it is: a pattern on a few tags.

## Changes before the score

- 27 December 2026, 21:10 UTC: added the second count of the tags, what could tell the caller from a companion, and the smallest effect that matters. No rule, count or program of the test changed.
- 27 December 2026, 21:20 UTC: the gate now also tries callers that are simply there, and callers that do as the tagged whales. Both use only recordings without a call and the tags. New is one duty: what the page says if the excess is 4.2 points or less. The reading "at most half as often" is now named "at most half the excess", which is how it has always been computed: a caller that is there anyway raises the share seen and the usual one alike. No rule, limit or count of the test changed.
- **28 December 2026, 00:12 UTC: the plan is rebuilt.** [The first version](https://github.com/sergey-nechaev/whales2human/blob/2613fce9d53d66b9adc5774165f659eae33a9c6c/experiments/caller-hunts/plan.md) stays readable. All of this was chosen on the tags and on recordings without a call. No click beside a real call has been opened.
  - **No hindsight in a forecast.** @abarsegov [pointed out](https://github.com/DenisSergeevitch/whales2human/pull/4223#issuecomment-8130855173) that nobody can know 2 s after a row whether it ends the call. The first version joined rows less than a minute apart, took the direction from all of them, and still said "forecast". Now question 1 is called a look back. Question 2 is the forecast they proposed: made after the first row that may have one, with what is known then, and kept if another row follows. It is made after 3 s, not 2, because the search for rows looked 3 s ahead.
  - **The comparison was too kind.** Calls that were moved into a hunt dropped out, so recordings with much hunting counted too little. A whale that calls at any moment before its first hunt passed in up to 8.5% of the studies. Now all calls of a recording are moved only to places where they come out of silence too, and it passes in none.
  - **The power was stated too high.** It put tagged whales in the place of the callers as if the recorder heard every click and no other whale. The real one misses about 30%, and other whales click and call beside the caller. With that put in, eight regular intervals of 0.3 s and more find the effect of Dominica in 40% of the studies, six of 0.4 s and more in 67%, with no more false ones (two constants in [steady.py](steady.py)). So these are the new limits. On the tags they change next to nothing.
  - **Smaller changes.** A hunt must not have begun in the 3 s after a call: no slow click. Before "more hunts after calls than before them" is tested, the usual numbers are taken off. Without one encounter, and with pulses alone, the first version asked for *p* ≤ .05 once more. Now half of the excess must be left, because a part of the calls sees less. Nothing is read below 40 calls or 10 encounters, before it was 60 or 12. The reading "at most half the excess" with a limit of 8.7 points is now "less than off Dominica" with 5. The duty for an excess of 4.2 points or less is now one for 4.3 or less, for another reason.
  - The score is put off by a day, to 29 December, 12:00 UTC, so that everybody can read this version.
- **28 December 2026, 02:53 UTC: a hunt under way no longer passes as silence.** @siriusfreak [read rules and programs side by side](https://github.com/DenisSergeevitch/whales2human/pull/4223#pullrequestreview-6525260747) before the score and recounted all numbers that follow from the list of calls. Again all of this was chosen without opening a click beside a real call.
  - **Slow clicks.** "A hunt must not have begun" was asked of clicks with no other from within 10 degrees 0.4 s or less from them. The tables hold copies of many clicks, a few hundredths of a second later, and often other whales in the same 10 degrees. Then no click is slow, and a third to two thirds of a hunt passed as silence. Now copies within 0.12 s and whales more than 6 degrees aside do not count, and 2 to 3% pass. Both limits stood in the programs before. For the same reason copies of the last click of a row are taken out with it (rule 3). On the tags nothing changes, since their lists have neither copies nor directions. The first way is reported beside it, without a vote.
  - **Rules that stood in the program only** are now in the text: how the densest click is counted, which limits are excluded, what the chain of encounters runs over, how the interval is drawn, the seed, and what the lines without a vote change beside what they are named for.
  - **Decided now:** if question 1 does not hold, question 2 has no reading. If the interval by encounters does not lie above 0, the sentence with the reading says so. "Less than off Dominica" is now called "less than off Dominica if all are heard".
  - **Named as what it is:** the title says where a hunt begins and not whose it is, the caller or a whale beside it. A result that does not hold is said to refute nothing. T-3312 has looked at hunting whales in the direction of calls, and is named.
  - **What it costs:** next to nothing. With tagged whales in the place of the callers question 1 holds in 67 of 100 studies, it was 67, and with half of them heard in 28, it was 30. Question 2 holds in 32 and 10, it was 30 and 11. The duty for a small excess now ends at 4.4 points, it was 4.3. All outputs are made anew with these rules.
