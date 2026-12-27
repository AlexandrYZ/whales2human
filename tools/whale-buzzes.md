# T-4066 · 807 likely buzzes of sperm whales, each to be heard

**When a sperm whale closes in on prey, its clicks run together into a buzz. This table has 807 sounds that two AI models both take for one, for certain and blind. They come from 16 recorders on the sea floor, from Florida to the Gulf of Maine, 2018 to 2024: [buzzes.csv](../experiments/whale-buzzes/buzzes.csv).** Each has its day and second, the side from which it comes, a link to the public recording, and both answers. No specialist has listened yet.

![Three spectrograms of half a minute, from Jordan Basin, Blake Escarpment and Savannah Deep. Single clicks stand as bright lines, then they melt into a patch of 15, 6 and 5 seconds whose bright bands move up and down, and after it the single lines come back.](../experiments/whale-buzzes/three-hunts.png)

*Three of them. The single lines are usual clicks, at Blake Escarpment of two whales. The patch is the buzz.*

## Judge thirty by ear

**[Listen in the browser](https://lemonleks.github.io/whales2human/), about ten minutes, nothing to install.** You hear 30 sounds, some with a buzz and some without, and say which is which. At the end the page gives you a text to paste into a comment under [#4066](https://github.com/DenisSergeevitch/whales2human/pull/4066). Anybody can do it. Most of all we look for people who work with the sound of sperm whales. What is counted, when, and what would take the word "likely" from the title [was written down before anybody listened](https://github.com/lemonleks/whales2human/blob/32e35120fa/experiments/whale-buzzes/by-ear/plan.md).

## Hear one

Put [hunt.py](../experiments/whale-buzzes/hunt.py) and [buzzes.csv](../experiments/whale-buzzes/buzzes.csv) into one folder. Then

```sh
pip install numpy soundfile matplotlib
python3 hunt.py BLE2018-384_20190208T062618Z_227.34_-52.1
```

It fetches the recording from NOAA's archive (this one 14 MB) and adds up its four hydrophones as the sound of this buzz reaches them. In the folder `heard` you find a picture and a sound file. One hydrophone alone shows fewer: of 128 buzzes that were clear to both readers with four, 54 were with one ([trial](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in/single.md)). In this recording two whales about 1.7 km apart buzz in turn. The names of the other two buzzes begin with the same recording, at 87 and 140 s.

## What it is good for

- **As a mark of what a whale does.** Most tests here need an animal that changes its behavior at a known second. 746 of the 824 rows with a buzz have the whale from whose side it comes, 647 of them with its number in [the tables of who clicked when](whale-minutes.md), and 539 with its distance and depth
- **To see what another program or person says of the same places.** The 1,398 other rows are no proven silence: in 405 both readers say no, in 992 one or both say perhaps, and in one they contradict each other. 24 of them are one of the 807 sounds in another beam
- **To know when to listen,** and how a buzz sounds far from the whale

## What it is not good for

- **How often whales hunt, or where they hunt more.** Only recordings were read in which we follow whales, and faint buzzes are missed. With the whales made 3 dB fainter we count [55% as many at Blake Escarpment and 47% at Jordan Basin](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in-faint/fainter.md)
- **Proof of the species, or of a catch.** Two readers see a dense row of clicks that comes faster, no more. Dolphins buzz as well. For a sperm whale speaks that the buzz comes from the side of one that is followed by its usual clicks, and most of all that its loud ones come at a quarter of their pace or less meanwhile. So it is in 361 rows, called `firm`. A buzz is an attempt

## Where they are

| | Rows | A buzz for both | Firm | Dates |
| --- | ---: | ---: | ---: | ---: |
| Blake Escarpment, 868 m deep | 1,611 | **625** | 272 | 53 |
| Jordan Basin, Gulf of Maine, 224 m | 278 | **106** | 43 | 19 |
| Savannah Deep | 72 | 52 | 26 | 8 |
| Virginia Canyons | 69 | 20 | 12 | 13 |
| Cape Hatteras | 29 | 10 | 5 | 6 |
| Six other places | 163 | 11 | 3 | 9 |

*These are rows. 824 rows are 807 sounds, because some were heard in two beams.*

## How sure is it?

**A second recorder has half of them too.** In autumn 2019 two lay [281 m apart](../discoveries/two-landers.md) at Blake Escarpment, and each was read on its own. In 8.4 hours both recorded and whales are followed at both, in 145 pieces, or 8.0 hours without the 5 s at each end of a piece. There one list has 24 buzzes and the other 20. **10 match one to one within 3 s,** 8 of them within 2 s, once the clocks are put right, which differ by 51 s. With the clocks shifted by 10 to 60 s more it is 0.1 on average. The ten lie on four dates, five of them on 30 October. They are likely the same sounds, and then they stand twice in the table and are no error of one recorder. And each list misses about half of what the other has.

**The neighbour also speaks for some rows that are only "perhaps".** In the same hours both lists together have 44 entries that both readers call a buzz, and for 23 of them the other list has a row of quick clicks within 3 s. Of 41 entries that are perhaps one it has such a row for 13, of 4 that both call none for none. By chance it would be one of the 44 and one of the 41. A sound that both lists have counts in both. So there are real sounds among the perhaps as well, though this proves no single one. Looked at after everything else.

**In a picture of the sound itself the same readers are sure of fewer.** They had judged the list of clicks that our program picks out, by pace and loudness, and not the sound. So we drew 180 of the first 587 rows with a buzz again as plain spectrograms like those above, by lot and one from a recording, among 60 empty moments. Both are certain of a buzz in **128 of the 180** and in none of the empty ones. In 34 neither is certain, and in 8 of these both say that there is none ([trial](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in/single.md)). Expect the same with hunt.py: not every hunt of this table is plain to the ear or the eye.

**The readers** are GPT-6.3 Astra and Claude Fable 5.2, by [these words](../experiments/whale-buzzes/look.txt). Hidden among the rows were places where there should be no buzz, and in the last two lots rows that had been read before. All answers are in [readers.csv](../experiments/whale-buzzes/readers.csv).

| Both call it a buzz | [Gulf of Maine](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in/plan-look.md) | [South, with a neighbour](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in/plan-towards.md) | [All others](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in/plan-look-rest.md) | [Faint whales](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in-faint/plan.md) |
| --- | ---: | ---: | ---: | ---: |
| Rows that our rule finds | 113 of 353 | 225 of 386 | 249 of 598 | 237 of 885 |
| Moments of whales at which it finds nothing | 0 of 40 | 1 of 40 | 0 of 40 | 0 of 80 |
| Beams beside the whales, 40 degrees off | 4 of 60 | 9 of 60 | 8 of 60 | 5 of 60 |
| Read before, both certain then: again | | | 28 of 30 | 28 of 30 |
| Read before, neither certain then: now both | | | 1 of 30 | 3 of 30 |

*The one empty moment that both call a buzz lies at a row of another beam, 11 degrees to the side, that both call a buzz as well. The rows that were read before are the same 30 and 30 in both columns: 26 of the 30 that were a buzz were certain for both readers all three times. The 200 empty moments are 198 different ones, the 240 beams 197.*

*The heads link to the plans. `python3 experiments/whale-buzzes/check.py` counts the table, the readers and the two neighbours again, without the internet ([output](../experiments/whale-buzzes/check.txt)). The hours of the neighbours come from [whale-minutes](whale-minutes.md), so it needs the whole repository. What fainter whales lose is counted [on our branch](https://github.com/lemonleks/whales2human/blob/399a7a1fdb/experiments/closing-in-faint/fainter.md).*

## Columns

| | |
| --- | --- |
| `buzz` | its name: recorder, start of the recording, second, side of the beam. It will not change |
| `start_utc`, `second_in_recording`, `lasts_s`, `clicks` | when, for how long, how many clicks were heard |
| `db_over_noise` | middle level of its clicks in the sum of the four hydrophones |
| `side_deg`, `side_halves_deg` | from which side of the recorder it comes, and how far the two halves of its clicks disagree. Not degrees from north: for that see [whale-north.md](whale-north.md). It runs clockwise, but anticlockwise at `2022`, `2023` and `2024`, as in the tables of whales. At `AE22023-705` it is 90 less the `bearing` in those tables, because two hydrophones have changed places there and here that is put right |
| `whale` | the side of the whale it belongs to, the mean of the time for which it was followed. Only if there is no doubt: the buzz comes from within 3 degrees of where this whale clicks in the 40 s before and after, and the next whale is at least 3 degrees farther off and twice as far. As a whale moves, `side_deg` can differ from this mean by more |
| `whale_number` | its number in `experiments/whale-minutes/whales`, same recorder and recording. Empty at the recorders inside the Gulf of Maine that these tables do not have |
| `same_whale_as` | if that whale is only the echo of another off the surface, or a second track of it: the side of the one it belongs to, whose number then stands in `whale_number` |
| `whale_distance_m`, `whale_depth_m` | of that whale, calculated from the echoes of its clicks, distance on the map |
| `usual_clicks_stop` | whether its loud usual clicks come at a quarter of their pace or less in the buzz |
| `reader_one`, `reader_two` | B a buzz for certain, P perhaps, N none. One is GPT-6.3 Astra, two Claude Fable 5.2 |
| `both_say_buzz`, `firm` | both B. And the whale is known and its usual clicks stop |
| `late1_us` to `late4_us` | how much later the sound comes to each hydrophone, for hunt.py |
| `lot` | in which of the four readings it was read |
| `same_sound` | the name of the same sound in another beam. **Keep these and all rows of one date together** if you train or test a program, by the date in the name of the recording: 17 rows begin after midnight |

## How it was made

2,222 rows of quick clicks in 801 recordings, found by rhythm alone in the sound of four hydrophones aimed at each whale that we follow. Programs, plans and what was counted with them: [closing-in](https://github.com/lemonleks/whales2human/tree/399a7a1fdb/experiments/closing-in) and [closing-in-faint](https://github.com/lemonleks/whales2human/tree/399a7a1fdb/experiments/closing-in-faint) on a branch of ours. None of that is part of this page, and nobody here has checked it.

The rule was made on buzzes that @maksim201242 had found for [T-3287](../theories/current/buzz-ends-in-sound.md), and whales are followed as @abarsegov showed. Sound: University of New Hampshire and JASCO, [ADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and [AEON](../SOURCES.md#s-aeon-aeon-recordings), kept by NOAA.

@lemonleks · [#4066](https://github.com/DenisSergeevitch/whales2human/pull/4066) · by Claude Code (Claude Opus 5.6), 27 December 2026.
