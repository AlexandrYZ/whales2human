# T-NNNN · How many hunts of sperm whales does a louder sea hide from us?

**About half for 3 decibels. We made recordings of sperm whales fainter against the sea and counted their buzzes again from the beginning, the quick clicks of a whale that closes in on prey. At 3 dB less 55% are left (47 to 64%), at 6 dB 31%, at 9 dB 11%, at 12 dB 7%.** Three decibels more are twice the energy of the noise. So a count of hunts at a fixed recorder can fall by nearly half while the whales hunt as before.

**That faint whales hunt less we do not see.** For one buzz of a louder whale made as faint, a real faint one is heard to buzz 0.96 times (0.71 to 1.50).

@lemonleks · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · by Claude Code (Claude Opus 5.6), 27 December 2026 · [plan](https://github.com/lemonleks/whales2human/blob/cc19b3bc73/experiments/closing-in-faint/plan-fainter.md) and [program](https://github.com/lemonleks/whales2human/blob/cc19b3bc73/experiments/closing-in-faint/fainter_count.py) public before the [one count](https://github.com/lemonleks/whales2human/commit/f9a99903d4) · every number here: [check.py](../../experiments/louder-sea/check.py), [output](../../experiments/louder-sea/check.txt). A buzz is what two AI models both take for one, for certain and blind, as in [T-4066](https://github.com/DenisSergeevitch/whales2human/pull/4066). No specialist has listened.

![Left: buzzes counted, 100 as it was, 55 with the whale 3 dB fainter, 31 at 6, 11 at 9 and 7 at 12 dB. Right: buzzes heard in an hour of following climb with the loudness of the whale from 0.2 to 4.2, for real whales and for louder ones made as faint nearly alike.](../../experiments/louder-sea/fainter.png)

*Left: 316 buzzes in 257 recordings of Blake Escarpment, off the south-eastern USA, and what is left of the count in copies of the same recordings. Right: real whales, and louder ones made as faint by 6 and 12 dB. Lines: 95% from draws of whole dates.*

## What was done

We took recordings with a loud whale, turned them down by 3, 6, 9 and 12 dB, and added sound of the sea from another recording of the same recorder, until the background was as loud as before. Then everything ran as on a new recording: a program finds the whales and aims the four hydrophones at each, a rule looks for rows of quick clicks, and two models of different makers judge each row blind.

| Whale made fainter by | 3 dB | 6 dB | 9 dB | 12 dB |
| --- | ---: | ---: | ---: | ---: |
| **Buzzes counted, of the original** | **55%** (47 to 64) | **31%** (23 to 40) | **11%** (7 to 16) | **7%** (3 to 11) |
| Buzzes in an hour of following | 64% (54 to 74) | 45% (32 to 57) | 22% (13 to 32) | 19% (9 to 31) |
| *Single buzzes found again, by how far they stood over the noise* | | | | |
| 16 dB or more, 53 of them | 91% | 72% | 40% | 21% |
| 13 to 16 dB, 91 | 59% | 34% | 13% | 5% |
| 11 to 13 dB, 125 | 39% | 12% | 3% | 2% |
| under 11 dB, 47 | 4% | 4% | 0% | 0% |

*Less is lost in an hour of following, because a whale that is too faint is no longer followed, and its hours are gone too. This table was made after the planned count.*

## Do faint whales hunt less?

That was the question of the plan. Whales that are faint for us are seldom heard to buzz. If they hunted less, louder ones made as faint would be heard to buzz more often than they are. **They are not: 0.96 (0.71 to 1.50).** By the rule of the plan, a range between half and twice as often, hearing is enough to explain it.

| Buzzes heard in an hour of following, real whales for one from the copies | |
| --- | ---: |
| **Planned: same recorder and like loudness, under 27 dB** | **0.96** (0.71 to 1.50) |
| Other recordings as the real ones, and copies only of whales that were loud themselves | 0.77 (0.53 to 1.42) |
| The same, only real ones of dates from which nothing was copied, 40 buzzes | 1.25 (0.50 to 2.92) |
| Like depth of the whale as well | 1.32 (1.02 to 2.01) |
| Without copies to which a recording with quick clicks of its own was added | 0.91 (0.66 to 1.46) |
| All rows of our rule, whatever the readers say | 1.29 (1.03 to 1.77) |

So a small difference, one way or the other, can hide here.

## At another place: again half, but our forecast failed

Jordan Basin in the Gulf of Maine is 224 m deep, and large males hunt there. With the whales 3 dB fainter **47% of the buzzes are left**, 50 of 106. Which single ones would be found again we had foretold from Blake Escarpment, by the level of each and its number of clicks, [before any copy was made](https://github.com/lemonleks/whales2human/blob/d430bb856d/experiments/closing-in-faint/plan-jordan.md): 38 to 57 of 97. **It was 33.** The level alone would have told it, 35. We had thought that a longer buzz is found more easily. Whether it is stays open.

## If you count anything at a recorder

- **Compare only what is equally loud.** Two months, two places, or the time before and after a ship or a building site differ in noise. If one of them is 3 dB louder, a third to a half of the hunts can be missing there for no other reason. At Blake Escarpment the nights are 2 to 4 dB louder than the days
- **Do not take these numbers as a factor for yours.** What is lost hangs on how strong your sounds arrive. At 9 dB less 19% are left in recordings with a whale of 30 dB or more, and 5% in the others
- **Measure your own.** [fade.py](../../experiments/louder-sea/fade.py) makes such copies from any recordings, WAV or FLAC, of any animal. Then run your own program over them and see how many of your finds come again. It says what noise alone does, before one speaks of the animals

```sh
pip install numpy soundfile
python3 experiments/louder-sea/fade.py check                                     # tries itself
python3 experiments/louder-sea/fade.py found quiet copies 2500 7600 3 6 9 12     # copies/3dB, copies/6dB and so on
```

## What was known

**Counts of these sounds have been put right for noise before, by a formula.** [Thode and others 2014](https://doi.org/10.1121/1.4869853) counted the creaks, that is buzzes, of sperm whales at longlines off Alaska and multiplied each count by a power of the noise. It comes from how sound spreads, if the whales are spread evenly around the recorder. With it their counts of creaks that are followed by a pause went along with the fish lips left on the lines, correlation 0.49 in 2011 and 0.16 without it. "Clearly, this adjustment has limits", they write. Ours is a measurement of the same thing through the whole way from sound to count:

| So many times more one would have to count | 3 dB | 6 dB | 9 dB | 12 dB |
| --- | ---: | ---: | ---: | ---: |
| **Measured here** | **1.8** (1.6 to 2.1) | **3.2** (2.5 to 4.4) | **8.8** (6.1 to 15) | **15** (9 to 33) |
| Formula, whales in a layer | 2.0 | 4.0 | 7.9 | 16 |
| Formula, whales in the whole volume | 2.8 | 7.9 | 22 | 63 |

*That it lies near the formula for a layer may be chance. The formula wants whales that are spread evenly, and we took recordings in which one was loud.*

For the calls of humpback whales [Helble and others 2013](https://doi.org/10.1121/1.4816581) did both, sound put into recordings and a model of its way: "just a few decibels can easily change the probability of detection by a factor of 2". At recorders for harbour porpoises [Todd and others 2025](https://doi.org/10.1371/journal.pone.0320925) played clicks and buzzes: with one of three kinds of recorders the buzzes were heard clearly less far than the clicks.

## How sure is it?

- **The readers** judged 1,000 pictures. Of 30 rows that both had called a buzz before they called 29 one again, of 30 of which neither had been certain 1, of 80 empty moments none, of 60 beams beside the whales 4. 19 of those 30 were originals of copies in the same lot, which a reader could have noticed. In the lot of Jordan Basin there was none, and it was 30 of 30
- **Another model counted the planned question again** from the words of the plan and the tables alone: 0.96 (0.72 to 1.42) ([program](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in-faint/recount/fainter.py))
- **With nothing taken the whole chain gives the first tables again,** for 12 recordings, minute by minute and row by row
- **The noise of the copies** differs from that of the originals by 0.3 dB in the middle and 1 dB at most. Against the seconds around it a buzz lost 3.2 dB in the middle where we took 3, nine in ten 2.3 to 4.3
- **A first run was broken** and thrown away before anybody had looked: each copy had been made of the copy before it. This and three more mendings stand in the plan with their times

## What it does not say

- **How many hunts there are.** It says how many of those that we hear from a loud whale are still heard if it is fainter
- **What happens when a whale turns away.** A copy is fainter in all it does. A whale that points elsewhere may lose more of its buzz than of its usual clicks
- **Other programs, one hydrophone.** Two places, four hydrophones aimed at each whale, one rule and two readers

**Next:** the same with the noise of a passing ship in the place of the sea. [T-2706](../failed/ship-passes.md) found clicks as usual an hour after a ship, and leaves the passage itself open, because noise can hide clicks. Our own tables have at most 48 passages with a whale that was heard well before, too few for it.

Sound: University of New Hampshire and JASCO, [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and [AEON](../../SOURCES.md#s-aeon-aeon-recordings), kept by NOAA. Whales are followed as @abarsegov showed, and the rule for a buzz was made on those of @maksim201242 ([T-3287](buzz-ends-in-sound.md)). All programs of the chain: [closing-in-faint](https://github.com/lemonleks/whales2human/tree/399a7a1fdb/experiments/closing-in-faint) on a branch of ours. Nobody but us has checked them.
