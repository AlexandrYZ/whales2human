# Plan · T-4223 · Does a sperm whale start hunting right after its own call?

Owner @sergey-nechaev, by Claude Code (Opus 5.6). Follows [T-2152](../../theories/failed/coda-then-hunt.md) by @ponikarovskii.

**This text, [the calls](rows.csv), [the program](callers.py) and [what it can see](gate.txt) are public before anybody looks at what the callers do.** The score is run once, **not before 28 December 2026, 12:00 UTC**, and only after the outputs of [T-3198](https://github.com/DenisSergeevitch/whales2human/pull/3198) are public. Both ask the same calls, and until then nobody opens the clicks beside them. Everybody is asked to look for faults before that.

## Question

Off Dominica, tagged whales that had been silent often switched on their hunting clicks right after a coda of their own: within 30 s in 20 of 106 cases, where 1.6% is usual. **Do other whales, in another sea and heard by another instrument, do the same?**

| | |
| --- | --- |
| **Sound** | A call: a row of 5 to 14 clicks like a coda, or several such rows from one direction less than 60 s apart |
| **Caller** | The whale in that direction. A companion within 10 degrees of it cannot be told apart |
| **Moment of the forecast** | 2 s after the last click of the call |
| **Forecast** | Steady clicks, as of a hunting whale, begin from the same direction 2 to 30 s after the call |
| **Who is asked** | Calls out of silence: no steady clicks from there in the 45 s before the call and during it |
| **Compared with** | The same calls moved to other times of the same recording, where they come out of silence too |
| **Expected** | Hunts begin more often than usual |
| **Unit** | The call. For the uncertainty the encounter: dates at most two days apart |

No listener takes part. This asks what a call says about the caller's own next move (stage "Caller" of the [progress bar](../../README.md), now at "found").

## Why ask

- **T-2152** is the closest result: 24 of 128 hunts off Dominica started 7.5 to 52.5 m below the whale's own coda, 7.9 expected. In the Azores 13 came and 8.5 were expected, p .074, not held. It measured depth, not time, and asked for the wait in seconds as the next test.
- [T-1623](../../theories/failed/sonar-wait.md) by @kateryna-che found a weak lead the same way on the same tags. [T-3469](../../theories/current/caller-pause-resume.md) by @aklto asked it for pauses below 100 m. 108 of its 116 codas came on the climb, so it could not decide.
- All of them used tags, mostly of the same whales off Dominica. The [recorders at Blake Escarpment](../../theories/current/blake-calls.md), off the south-eastern United States, have heard hundreds of calls of sperm whales, and nobody has asked them what the caller does next. No tag of S429C or S19A was worn there. So no encounter is shared.

## Where the rule comes from

These whales have been looked at many times. Everything here is **exploratory**, and the rule was chosen on it ([program](tags.py), [output](tags.txt)). Codas are from [S19A](../../SOURCES.md#s19a-retagged-deployment), clicks from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), depths from [S06](../../SOURCES.md#s06-depth-and-posture): 22 tags on 14 dates.

| Calls out of silence | A hunt begins within 30 s after | Usual | A hunt had ended within 30 s before | Usual |
| --- | ---: | ---: | ---: | ---: |
| **The wearer's own** | **20 of 106 (18.9%)** | **1.6%** | 2 of 88 (2.3%) | 1.3% |
| … no other whale called within a minute | 7 of 21 (33.3%) | 2.1% | 2 of 16 (12.5%) | 2.8% |
| Of other whales, as heard by the tag | 12 of 97 (12.4%) | 1.5% | 1 of 86 (1.2%) | 1.1% |
| … the wearer did not call within a minute | 2 of 22 (9.1%) | 1.3% | 1 of 21 (4.8%) | 1.6% |

*Usual: the same calls moved by 1 to 10 minutes.* A [second program](second_tags.py) in plain loops, by the same agent, gives the same [sixteen numbers](second_tags.txt).

- **It is quick.** From the end of the call to the first steady 15 s it takes 5 to 10 s in the middle half of the 20 cases. They come on 10 of the 14 dates, at most 4 on one.
- **Depth alone does not explain it.** Whales call on the way down, and on the way down they begin to hunt. But at silent moments of the same depth (within 15 m) and the same sinking (within 0.3 m/s) 4.8 hunts would begin, not 20 (counted for the 99 calls with at least twenty such moments). All 20 calls but one were made at 100 m or deeper, all while sinking. After the 57 calls above 100 m of whales that were not sinking no hunt began.
- **Whales that go down together call together.** After calls of others the wearer's hunt begins more often than usual too. So on a recorder a "yes" may be about the caller or about a whale beside it.
- `Focal` = 1 marks the wearer's own codas. On the tags with public sound that label [goes by loudness](../../tools/known-faults.md), so some "own" calls may be a neighbour's.

## Data of the test

- **Calls:** [rows.csv](rows.csv), made by `callers.py make` from the public list of T-3198 at [`b3a80b1bfc`](https://github.com/sergey-nechaev/whales2human/blob/b3a80b1bfc/experiments/coda-answer/rows.csv). It has 802 rows like a coda, found by @yesetsissenov, @lemonleks and us. T-3198 asks 445 of them, in 129 recordings from June 2018 to July 2020: the others show no pulses of a sperm whale, or have none near, or were heard by the recorder beside. How they were found stands in [its plan](https://github.com/sergey-nechaev/whales2human/blob/b3a80b1bfc/experiments/coda-answer/plan.md). The search looks no further than 3 s before and after a row. One condition looks further: some whale must click within two hours of it. It treats before and after alike.
- **Clicks:** the public tables of [T-2986](../../tools/whale-minutes.md) by @lemonleks, made from the sound of [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive): time, direction, loudness. 18 of the 129 recordings are not in them and come from [a second table](https://github.com/lemonleks/whales2human/releases/tag/coda-clicks-2) of the same detector. [inputs.csv](inputs.csv) has every file with its SHA-256. No sound is needed.

**What has been seen before.** The times and directions of all calls. At moments at least 20 s from every call, the clicks of whales 15 degrees or more to the side of the caller (gate of T-3198). From how deep [41 of the callers](../../theories/current/caller-place.md) called: 28 of them above 300 m, as off Dominica. At 104 of the 445 rows what whales in other directions did ([#3090](https://github.com/DenisSergeevitch/whales2human/pull/3090), [#3099](https://github.com/DenisSergeevitch/whales2human/pull/3099)). As far as we know, nobody has looked at what comes from the caller's own direction after a call. **Whoever has, please say so here before the score.**

## Rules

Angles are between directions in space, given by `bearing` and `height`. *a* is the first click of a call, *z* the last.

1. **Calls.** The rows of a recording are taken in the order of their first clicks, all 802, asked or not. A row joins the earliest call that ended less than 60 s before it and whose last row lies within 10 degrees of it. Otherwise it begins a new call. A call counts if T-3198 asks at least one of its rows. Its direction is the mean of its rows.
2. **Clicks** centred below 4.6 kHz that the tables do not mark as surface echoes. Clicks within 6 degrees of one of the 802 rows, from its first click to its last (0.01 s of slack), are taken out: they are calls, not hunting. A recording that is in neither table is left out.
3. **Regular interval.** It lies within a quarter of the median of the eleven intervals around it (five before, five after, fewer at the ends), and that median lies between 0.3 and 2 s.
4. **Steady clicks from a direction.** A window of 15 s that begins at a whole second and ends inside the recording. Of the clicks within 13 degrees of the direction, start with the one that has most others within 3 degrees, the first of equals. The middle of these (median of each coordinate) is the direction of a whale. If it lies within 10 degrees of the call, take all clicks within 3 degrees of it, drop those within 0.12 s after the one before, and count regular intervals: eight or more make the window steady. If not, set aside the clicks within 6 degrees of that whale and go on with the next densest click, as long as it has eight others within 3 degrees.
5. **Room.** The recording, in whole seconds, must hold 45 s before *a* and 45 s after *z*. **Out of silence:** no steady window lies between *a* − 45 s and *z* + 2 s.
6. **A hunt begins:** a steady window begins between *z* + 2 s and *z* + 30 s. Windows across *z* + 2 s count for neither.
7. **The mirror image.** The same with time running backwards: no steady window between *a* − 2 s and *z* + 45 s, and one that ends between *a* − 30 s and *a* − 2 s: a hunt had just ended.
8. **Usual.** All calls of a recording are moved by the same number of whole seconds, drawn at random from one to its length less one, round the end of the recording, 999 times. Directions stay. Rules 5 to 7 are applied again. *p* is the share of the true calls and the 999 moves, 1,000 in all, in which hunts begin after at least as large a share of the calls out of silence.
9. **Uncertainty.** Encounters are drawn anew 2,000 times, for the 95% interval of the share less the usual one. Its upper end is at least that of the exact interval for the counts. **More begin than end:** in every encounter hunts that begin less hunts that had ended, signs turned at random 9,999 times.

**138 of the 181 calls have room,** in 98 recordings and 26 encounters, the largest with 20 calls. 106 have a row with the pulses of a sperm whale, or one beside such a row. The other 32, of 2018, are known by place and hour alone. 67 are one row, 19 last longer than a minute, the longest 146 s.

**Reading.** The first that applies:

| | Reading |
| --- | --- |
| Fewer than 60 calls out of silence, or fewer than 12 encounters with one | **too few calls** |
| *p* > .05, and the interval ends below 8.7 points more than usual, half of what the tags show | **at most half the excess of Dominica** |
| *p* > .05 otherwise | **cannot tell** |
| *p* > .05 without the encounter that has most hunts | **it hangs on one encounter** |
| *p* > .05 for callers with pulses alone | **not shown for callers with pulses alone** |
| *p* > .05 for more begin than end | **calls stand beside hunts, before or after we cannot tell** |
| None of these | **the rule of Dominica holds here,** "with at most half the excess" if the interval ends below 8.7 points |

The forecast fails unless the last line is reached. The page prints the share, the usual share and the interval beside every reading.

**No vote:** without the 26 calls in recordings that [T-1545](../adeon-coupling.md) keeps closed for click timing between whales. We time no two whales against each other, but the result must be readable without them. Calls of one row and of several. Calls without a row slower than 250 ms from click to click, which could be hunting. Each recorder. Hunts within 15, 60 and 120 s, out of 30, 75 and 135 s of silence. Whales within 6 or 15 degrees of the call. 6 or 10 regular intervals. And every hunt that begins after a call, with its wait. If many begin within 4 s, their first clicks may have been taken for a call, and the page will say how many.

**A second program.** [second.py](second.py) counts rules 1 to 7 again in plain loops, written from this text by the same agent. So it tests the wording, not the idea. With the calls laid into four sets of recordings without one, both programs count the same, and they agree on 1,440 single windows, 793 of them steady. It is run beside the score.

## What could this study detect?

[gate.txt](gate.txt) used only 1,786 recordings of the same three recorders in which nobody has found a call.

- **Nothing there:** the calls were laid into other recordings as they are, up to 24 times each. After 1.0% of those out of silence a hunt began by accident, and 1.2% stood just after one.
- **Something there:** 1,063 calls were laid 3 to 15 s before a hunt that does begin in those recordings. The rules find 96% of these hunts.

400 made-up studies each (seed 2152), with all readings. None failed to be scored. The smallest effect that matters here is one call in ten, half of what the tags show: below that a call would say little about the caller.

| Share of the calls laid just before a hunt | "The rule holds" | "At most half the excess" | Another reading |
| --- | ---: | ---: | ---: |
| 0 | 0% | 98% | 2% |
| 5%, a quarter of Dominica | 42% | 15% | 43% |
| 10%, half of Dominica | **93%** | 0% | 7% |
| 19%, as off Dominica, and 2% just after one | **99%** | 0% | 1% |
| 10% before a hunt and 10% after one | 2% | 2% | 97% |
| *With only 80 of the calls:* 0 | 0% | 96% | 4% |
| *5%* | 17% | 21% | 62% |
| *10%* | 64% | 1% | 35% |
| *19%* | 97% | 0% | 3% |

The calls of one recording stay together when they are laid into another. The planted ones are spread evenly over the encounters: if only some groups of whales did it, more would be missed. [Rehearsed](rehearsal.txt) 200 times with every recording of a call exchanged for one without, the whole score never said that the rule holds, and *p* was .05 or less in 10.

**The caller is simply there.** At other times often no whale lies in that direction, and then the usual share is low for that reason alone. So we also laid calls at silent moments of whales that hunt at another time of the same recording. After 18.3% of these calls a hunt begins within 30 s, and before 23.3% one had ended, though the call says nothing. But the moved calls see the same whale, so the usual share rises with the share seen. When a quarter, half, three quarters or all of the calls are made like this, "the rule holds" comes up in 0.2, 0, 0 and 0% of the studies. If all these calls lie somewhere before the whale's first hunt of the recording, it is 7.2, 8.5, 0.8 and 0%.

**If whales there do as those off Dominica.** For [this table](laid.txt) each of the 138 calls was exchanged for a moment of a tagged whale, with what that whale did around it, cut to the length of the recording ([program](tags.py), last part).

| The callers do as tagged whales at … | Heard by the recorder | A hunt begins | Usual | More by, in 9 of 10 studies | "The rule holds" |
| --- | --- | ---: | ---: | ---: | ---: |
| their own calls | all | 19.2% | 4.4% | 9.8 to 19.8 points | **99%** |
| | half | 9.4% | 2.0% | 4.0 to 11.3 | **87%** |
| | a quarter | 4.7% | 0.9% | 1.3 to 6.4 | 45% |
| calls of others | half | 6.2% | 1.8% | 1.5 to 7.5 | 58% |
| **silent moments of the same depth and sinking** | all | 4.4% | 3.1% | −1.3 to 4.2 | **3%** |
| | half | 2.3% | 1.4% | −1.1 to 3.1 | 4% |
| any silent moments | all | 1.7% | 1.2% | −1.0 to 2.2 | 2% |

So depth and sinking alone seldom pass for the rule, because the moved calls lie on the same way down. Every call was drawn by itself. Real callers of one encounter share their mood, so the real chances are lower than in this table. **If the rule holds with an excess of 4.2 points or less, the same sentence says that depth and sinking alone reach as much in one study of twenty.**

## What no result can settle

- **Caller or companion.** The recorder knows a direction, not a whale. On the tags both begin to hunt after calls. What could tell them apart is the size of the whale: the time between the pulses inside a click, in the call and in the hunt ([T-3213](../../theories/current/blake-calls.md) has it for some calls). It needs the sound and will be tried on the hits only if the rule holds, as an exploratory step.
- **What else comes with a call.** Whales call before they part and go down, and then they hunt. The way down alone is no good rival ([see above](#what-could-this-study-detect)). But the call may mark the last moment together, or a companion may leave, and here neither depth nor company is known.
- **The first clicks of a hunt taken for a call.** The click lists of 118 tagged whales hold no codas, and still the softest rule of the search finds 17 rows just before one of 1,636 hunts, and 14 just after one ([program](false_rows.py), [output](false_rows.txt)). 15 and 10 of them are from Norway. In the Azores, the Gulf of Mexico, off Dominica and Delaware it is 0 and 3 of 1,090 hunts. So such rows stand after a hunt about as often as before it, and the last reading but one is there for them.
- **Heard is not made.** A whale that turns its beam to the recorder begins to be heard. If it did so just after calling, that would look like a hunt.
- **Cause.** A coda and a hunt that follow each other may both come from a third thing, such as the companions leaving.

## Afterwards

Whatever comes out, the page gets the output as it is. If the rule holds, a rule written down in advance will have held on whales that were not used to choose it, in another sea, and we will ask the maintainer which check of the stage "Caller" that passes. If it fails, the page moves to the failed theories, and what is known off Dominica stays what it is: a pattern on a few tags.

## Changes before the score

- 27 December 2026, 21:10 UTC: added the second count of the tags, what could tell the caller from a companion, and the smallest effect that matters. No rule, count or program of the test changed.
- 27 December 2026, 21:20 UTC: the gate now also tries callers that are simply there, and callers that do as the tagged whales. Both use only recordings without a call and the tags. New is one duty: what the page says if the excess is 4.2 points or less. The reading "at most half as often" is now named "at most half the excess", which is how it has always been computed: a caller that is there anyway raises the share seen and the usual one alike. No rule, limit or count of the test changed.
