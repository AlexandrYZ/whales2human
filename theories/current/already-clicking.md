# T-3944 · Does a sperm whale begin to click when it becomes audible? Before about half of such beginnings a faint train is already there

**Often it has been clicking before, too faintly for the tables.** Before about half of the beginnings at one recorder a faint train of clicks already comes from the same side, more than other whales nearby would explain. By its rhythm it is mostly the same whale, though [one of our counts](#is-it-the-same-whale) speaks against that. [T-2069](../failed/start-stop.md) already said that most starts are whales that turn towards the recorder or away from it. New here is a check of each beginning in the sound itself, and [a list of 1,272 beginnings](../../experiments/turn-to-starter/results/marks.csv) with a mark for each.

**So "a whale begins to click" should not be read from a click table alone.** Whoever asks what other whales do at that moment asks, about half the time, about a moment at which nothing began. We wanted to ask that ourselves, whether hunting whales turn towards a neighbour that begins. [Too few real beginnings are left for it](#the-test-we-did-not-run), and we did not run that test.

@codeproger with Claude Code (Claude Opus 5.6) · [#3944](https://github.com/DenisSergeevitch/whales2human/pull/3944) · [plan with two dated amendments](../../experiments/turn-to-starter/gate.md) · [the whole method in words](../../experiments/turn-to-starter/method.md) · [replay](../../experiments/README.md#does-a-sperm-whale-begin-to-click-when-it-becomes-audible) · stage `SENDER` · exploratory

![Left: one beginning on 12 August 2019. In the minute before the first click of the tables the four hydrophones together give a train of 49 faint clicks from the same direction, none of them in the tables. It grows louder, and after the first click 26 of 30 are in the tables. Right: share of beginnings with a faint train before, by loudness of the beginner: 74% under 14 dB, 66, 52, 40, and 25% at 22 dB or more. In directions 12 and 16 degrees beside it is 13 to 16% throughout.](../../experiments/turn-to-starter/already-clicking.png)

*Left: a typical beginning, chosen by a rule written into [the program](../../experiments/turn-to-starter/picture.py). Right: all 1,272 beginnings, with 95% intervals over weeks.*

## What we did

A **beginning** is a direction with at most 3 clicks in one minute and 20 or more at a steady pace in the next. We took them ourselves from the single clicks of [T-2986](../../tools/whale-minutes.md), whose tables do not promise that a whale begins where a row begins. All are from one recorder, `BLE2018-384` at Blake Escarpment, November 2018 to November 2019.

For each one we added up the four hydrophones in the direction of the whale and looked for a train of clicks from 60 to 10 s before the first click. Rules were made on the odd weeks, 431 beginnings. The even weeks, 841 beginnings, were counted once with the published programs.

**The search works.** In 150 recordings we planted the clicks of a real whale, made fainter. At 6 dB below what the tables need it found 85%, at 9 dB below 19%. With nothing planted it "found" 9%.

## What we found

| | Odd weeks, rules made here | **Even weeks, counted once** |
| --- | ---: | ---: |
| Beginnings | 431 | **841** |
| A faint train before, from within 5 degrees | 56% (52 to 59) | **56% (49 to 60)** |
| Less what is found 45 degrees and more to the side, as first planned | 50% (47 to 54) | **51% (44 to 56)** |
| Less what is found 12 and 16 degrees to the side, [amended](../../experiments/turn-to-starter/gate.md#second-amendment-of-27-december-2026-after-the-even-weeks-were-read) after the 56% were known | 48% (44 to 52) | **48% (41 to 54)** |
| Of the faint trains, the same whale by its rhythm | 89% (75 to 111) | **74% (62 to 91)** |

Intervals are 95% over whole weeks. A share can come out above 100% because it is the ratio of two estimates. Within 3 degrees a faint train lies before 39% of the even beginnings, within 8 degrees before 70%.

**Two ways of taking off the others give about the same.** The first counts what the search finds in directions right beside the beginning, where another whale of the same group could be. That leaves 48%. The rhythm needs no such background: 56% times the share whose rhythm fits the same whale is 42% (34 to 51), on the odd weeks 45% (33 to 59). Both start from the same finds.

**The louder the beginner, the more often it is real.** Of the beginnings under 14 dB three in four have a faint train before, of those of 22 dB and more one in four, not many more than the 15% beside them. A loud whale that had been clicking all along would have been heard before.

**An empty table is no silence.** 411 of the even beginnings have not one click of the tables within 6 degrees in the minute before. A faint train still lies before 43% of them. In directions just as empty, 45 degrees and more to the side, it is 10%.

## Is it the same whale?

**Mostly yes, by the rhythm: 74% (62 to 91) of the faint trains on the even weeks.** The same whale clicks on in its own step, so its first loud click falls a whole number of steps after the last faint one. Another whale may begin at any moment. We compared the real beginnings with loud trains moved in time, which stand for another whale, and with loud trains cut in two, which stand for the same.

**But the rhythm sees only the last seconds.** If another whale clicked for most of the minute and the beginner only for the last 3 s, our count would call 85 to 94% of such cases the same whale. A [second look](../../experiments/turn-to-starter/results/even/inside.txt) asks whether the last 10 s go on in the rhythm of the 50 s before, and finds the same whale in 100% (89 to 119). It could be asked for 274 of the 448 trains. It does not fully close the gap, because the last 10 s may themselves be mostly the other whale's.

**Tested where the answer is known.** The agent that reviewed this work turned loud whales down until they were as faint as the trains in question, on the odd weeks. The score was +0.29 and +0.39 for the same whale and −0.11 and −0.17 for another one, at two loudnesses. Our stand-ins had +0.35 and −0.18, much the same. Faint trains found 12 to 20 degrees beside a beginner, other whales or false finds, have −0.18 with its loud clicks. Those from its own direction have +0.25. With these yardsticks the same whale makes 78% (50 to 101) on the odd weeks ([output](../../experiments/turn-to-starter/results/odd/known.txt), [beside](../../experiments/turn-to-starter/results/odd/around.txt)). The two programs are the reviewer's, [`known.py`](../../experiments/turn-to-starter/known.py) and [`around.py`](../../experiments/turn-to-starter/around.py). The search and the score in them are ours, so they check the method and are no second search.

**One count speaks against it.** If the faint whale were another one, it should click on between the clicks of the beginner. By that count 44% (17 to 62) of the faint trains do, on the odd weeks 45% (26 to 59). That would leave 56% for the same whale. We trust it less, because the search "finds" such a second train also after 31% of the beginnings that had no faint train at all, on the odd weeks after 40%.

## How to use it

**Take [the list](../../experiments/turn-to-starter/results/marks.csv) if you need real beginnings at this recorder.** Take rows with `faint_train_before` = no, `after_noise` = no, `clicks_before` of 3 or less, and `loud` of 18 dB or more. That leaves 185 of 1,272. By our estimate 12 to 16% of these had still clicked before, too faintly for our search too. Between 13.8 and 16 dB it would be 80%.

| Column | Meaning |
| --- | --- |
| `recording`, `begin` | start of the recording in UTC, and the second of the first click |
| `weeks` | `odd`, the rules were made there, or `even`, counted once |
| `bearing`, `height`, `pace`, `loud` | direction in degrees, middle interval in seconds and middle loudness in dB of the first minute |
| `listeners` | other whales that were followed at that moment, 15 degrees or more away |
| `clicks_before` | clicks of the tables within 6 degrees of that direction in the 60 s before |
| `clicks_before_first` | the same within 6 degrees of the first click instead, as the rule for a beginning asks. Never more than 3 |
| `after_noise` | `yes` if a noise ended just then (10 of the 59 s before were 6 dB louder) |
| `faint_train_before` | `yes` if the score is 3.6 or more and the train points at most 5 degrees away |
| `score`, `degrees_off` | how strong the best train is, and by how many degrees it points elsewhere |
| `rhythm_goes_on` | `yes`: the first loud click falls in the step of the faint ones. `no`: it comes after half a step or less, as another whale's would. `unclear`: neither. Empty: no faint train up to the beginning, too few clicks, or more than 4 steps in between. For a single beginning this proves little, only the shares mean something |

**Without the sound** there is a rougher rule: 18 dB or louder and no click at all within 6 degrees in the minute before. It looks round the first click, `clicks_before_first` = 0 in the list, and keeps 152 of the 841 even beginnings. A faint train lies before 26% (17 to 32) of them, 16% (6 to 23) less the false finds, and before 62% of the others. Without the beginnings after a noise it is 22% and 65%. Asked round the mean direction instead, `clicks_before` = 0, it keeps 140, with a faint train before 24% ([output](../../experiments/turn-to-starter/results/marks.txt)). We had foretold less than 35%. That was easy: a sample drawn at random from the odd weeks passes in 98 or 99 of 100 tries.

**A hum once an hour makes whales "begin" together.** At this recorder something hums for 64 to 82 s with lines at 3.3, 3.8 and 5 kHz, at some 52 minutes past the hour. It was there in 24 of the 76 recordings that we looked at from that part of the hour. While it lasts the tables lose faint whales, and when it stops several "begin" at once ([list](../../experiments/turn-to-starter/results/hum.csv)). Beginnings that follow some noise are 233 of 1,272. Its source is not known.

**The pages that speak of such beginnings still stand.** [T-2069](../failed/start-stop.md) counts starts as what the recorder hears and says so. [T-1760](newcomer.md) takes a whale's first depth, not its first click, and says so too. [T-3175](../../discoveries/newcomer-course.md) takes whales on their way down and still shallow, and says of its seven other places that a whale there need not have just begun. [T-2121](../failed/quiet-sectors.md) warned that an empty stretch is weak evidence of silence.

## The test we did not run

Our [plan](../../experiments/turn-to-starter/gate.md) wanted to know first whether enough real beginnings are left to ask if hunting whales turn towards a neighbour that begins. It set three conditions before the sound was opened. The search passed two, and the third failed: with 38% of the clean beginnings still false, the 1,158 listeners are worth 447, and 910 were needed ([output](../../experiments/turn-to-starter/results/even/tell.txt)). Counting one vote for each listener gives 699, also too few ([output](../../experiments/turn-to-starter/results/even/beside.txt)). So no course of any whale was read.

## A second program

Another agent wrote a [second program](../../experiments/turn-to-starter/second/second.py) from the [method in words](../../experiments/turn-to-starter/method.md), without seeing ours or its numbers. It gives the same 1,272 beginnings and the same shares: a faint train before 240 and 467 of them (ours 240 and 468), the same whale in 88% (76 to 107) and 74% (60 to 93). We followed every single difference to its cause. All come from places where the text can be read in two ways, or from rounding: one beginning hangs on a click exactly 4 degrees away, and by either reading there are 431 in the odd weeks and no faint train before this one ([notes](../../experiments/turn-to-starter/second/notes.md)).

The method was put into words only after the score. Until then the search stood in the programs alone, which were public before.

## Limits

- **One recorder, one year.** We have not looked at any other place.
- **"Not found" does not mean "began".** The search misses four of five trains 9 dB below the tables. And of 245 clean beginnings of the even weeks 90 have four clicks or more from that side one to two minutes before. Such a whale may only have paused.
- **The false finds are an average.** They come from directions that hold almost no click of the tables. Where such a direction holds 1 to 3 clicks, a train is found in 30% on the even weeks and 42% on the odd ones. Compared at equal numbers of clicks the share would be some 43 and 39% instead of 51 and 50%, from few cases ([output](../../experiments/turn-to-starter/second/doubts.txt)).
- **120 of the 1,272 are no beginnings even by the tables.** They have more than 3 clicks round their mean direction in the minute before, because our rule looked round the first click only. Without them the share is 49% instead of 51% on the even weeks, and still 50% on the odd ones.
- **Beginnings with a followed whale nearby are different.** On the even weeks a faint train lies before 44% of them, and before 62% of those without one. They may be real more often, or the neighbour's clicks may hide the train.
- **After a noise** the rhythm says 77% for the even beginnings that do not follow one if they are compared with all cut trains, and 70% if compared with their own.

## Next test

**The same search at a second recorder.** If half of the beginnings are false there too, the rougher rule without the sound could be used for all 33 deployments of the tables. A test of turning needs about twice as many real beginnings as this recorder has.

Sound: [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), University of New Hampshire and JASCO, kept by NOAA. Single clicks: @lemonleks, [#2986](https://github.com/DenisSergeevitch/whales2human/pull/2986). No sound is published here.
