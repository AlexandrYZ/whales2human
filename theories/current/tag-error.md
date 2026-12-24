# T-2766 · Do errors of the satellite positions make, hide or shrink three results on companions?

**They do not make any of the three.** Two tags on one whale put it 4.8 km apart in the tables those pages used. That is well inside the 16 and 20 km they sort whales by, and by their rules no whale "lost" itself.

| Page | Its number | Verdict of the planned rule | Without error it would be about |
| --- | --- | --- | --- |
| [T-2418](lost-and-found.md), do lost whales meet again more than by accident | 1.39 times accident | **The number stands** | 1.35 |
| [T-2496](passing-strangers.md), do strangers swim alike | strangers +0.59, companions +0.27 more | **Both numbers stand** | +0.63, and +0.25 more |
| [T-2551](next-collection.md), do near whales take one course in every sea | average +0.90 | **Weakened by error** | **at least +0.93** |

**All three pages say "undecided", and that word is shaky.** With one more dose of the same error it stays in 79, 79 and 64 of 100 tables. We had asked for 80. The first two miss by one table each. So the word depends partly on the luck of the errors. In made-up whales error did not make the right answer rarer, so it is not the reason why the tests stayed undecided.

**Do not use the DIVER file for such questions.** In that other public table of 2011, two tags on one whale lie 23 km apart. Had the table of T-2418 been that rough, it would have shown about 2.1 times accident instead of 1.4, out of error alone.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2766](https://github.com/DenisSergeevitch/whales2human/pull/2766) · 25 December 2026 · [plan, public before the score](../../experiments/tag-error/plan.md) · [errors](../../experiments/tag-error/measured.txt) · [made-up whales](../../experiments/tag-error/test.txt) · [score](../../experiments/tag-error/output.txt) · [later checks](../../experiments/tag-error/after.txt) · [second program](../../experiments/tag-error/check.txt)

## Why this question

A satellite tag does not know exactly where its whale is. The three pages call two whales "together" or "near" within 16 or 20 km and "lost" beyond 40 km. If a position is off by 30 km, a whale that never left its companion looks lost, and found again the next day. None of the pages had measured how far off their positions are.

## How far off are they?

In 2011 and 2013 many tags gave two kinds of position: GPS, good to well under a kilometre most of the time, and Argos, worked out by a satellite from the tag's radio signal. Argos positions come in classes. The pages use classes 0 to 3 and leave out the worst, A and B.

| Gulf of Mexico | Off by, median | 95% within | Over 16 km | Positions |
| --- | ---: | ---: | ---: | ---: |
| Argos class 3, 2, 1, 0 (tag with archive) | 0.5, 1.2, 3.1, 5.2 km | 2, 4, 7, 17 km | 0, 0, 0.4, 5.4% | 979 |
| Argos classes 0 to 3, tag of the kind used in 2002 to 2005 | 1.1 km | 14 km | none | 35 |
| *The same kind of tag, class B, not used by the pages* | *24 km* | *64 km* | *65%* | *17* |
| GPS with 4 satellites, jump against the next fix | 0 km | 0.7 km | 1.1% | 855 |

The team that tagged these whales [measured the same in 2020](https://doi.org/10.1186/s40317-020-00207-x), with like results. New here is what it does to a pair.

| One whale, treated by the programs as two whales | Days | Apart, median | Over 16 km | "Losses" of itself | Movement agrees with itself |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Two tags on one whale, 5 whales** | 86 | **4.8 km** | 9% | **0** | +0.95 |
| Argos beside GPS on one tag, 17 whales | 390 | 3.2 km | 2% | 0 | +0.95 |

- **Errors do not last.** After two hours the next error is a new one (-0.07 to +0.02).
- **Two whales do not share an error,** not even when one satellite places both at once (+0.01, -0.20 to +0.19, 269 pairs). A shared error is the only kind that could make two whales look alike.
- **Other seas.** Off California all positions are GPS. Off the Azores the authors' model gives itself an error of 5 to 6 km (median). Off the Bahamas nothing can be compared with GPS.

## What the error does to the three results

**Made-up whales, before the plan.** We know which of them keep company. Their positions got the measured error, and the unchanged programs of the pages scored them.

| | Without error | With error |
| --- | ---: | ---: |
| T-2418, whales that meet by accident only | 1.07 times | 1.03 |
| T-2418, lost whales sometimes turn back | 2.07 | 2.05 |
| T-2496, strangers, company and place mixed | +0.57 | +0.49 |
| T-2496, surplus of companions | +0.41 | +0.39 |
| T-2551, near whales move alike, two strengths | +0.96, +0.88 | +0.84, +0.76 |

A false "yes" on T-2418 never came up in 60 tables of whales that meet by accident only. Whales with no link never got "general" on T-2551.

**The real tables, scored once.** Each position got one, two or three more errors of the same kind, 100 tables each. A result that error makes should grow. A real one, blurred by error, should shrink.

| More doses | T-2418, times accident | T-2496, strangers | T-2496, surplus | T-2551, average |
| --- | ---: | ---: | ---: | ---: |
| 0, as published | 1.39 | +0.59 | +0.27 | +0.90 |
| 1 (90% of tables) | 1.40 (1.16 to 1.71) | +0.60 (0.50 to 0.71) | +0.23 (0.11 to 0.35) | +0.84 (0.79 to 0.88) |
| 2 | 1.47 | +0.56 | +0.24 | +0.82 |
| 3 | 1.50 | +0.53 | +0.26 | +0.78 |
| A change that would matter (plan) | 0.15 | 0.10 | 0.10 | 0.05 |

- **T-2418.** The mean does not move with one dose. It creeps up with two and three, so error may have added a few hundredths. Carried back to no error this gives 1.35, but in made-up tables that figure misses by up to half a unit, so take it as a rough guide. And look at the range: **by luck alone, one set of errors moves the ratio by up to 0.3 either way.** The published 1.39 carries that uncertainty on top of its own.
- **T-2496.** Of the steps counted as "strangers", 88% keep that name after one more dose, and almost none turn into "companions". Mixing up the two is not the reason why strangers look alike.
- **T-2551.** Season by season the loss is largest where positions are rough. Azores 2024 goes from +0.54 to between +0.60 and +0.72 when error is taken out, and stays the lowest season. Gulf of California, all GPS, hardly changes.
- **The word "undecided"** turns into "no" in 20 and "only short losses" in 1 of 100 tables of T-2418, into "place" in 21 of T-2496, and into "general" in 36 of T-2551.

## How firm is this?

All chosen after the score, except the first line.

- **Errors that last a whole day** (planned variant) change no verdict on the numbers.
- **All positions of 2002 to 2005 taken as bad as class 0:** 1.40 times accident, strangers +0.59, average +0.85. The same picture.
- **Without the coarsest real positions** (Argos class 0, GPS with 4 satellites): 1.30 times accident, strangers +0.56, companions +0.30 more, average +0.94, all three still "undecided".
- **As rough as DIVER** (16 km more on each axis): T-2418 rises to 2.10 (1.46 to 2.98), and 14 of 40 tables say "only short losses", the answer its plan had set aside for errors of position. Agreement of companions on T-2496 falls to +0.52, the average of T-2551 to +0.37. So the method does notice errors that are large enough.
- **A second program** with its own errors and the second programs of the two pages gives 37.1 meetings (here 37.1), strangers +0.58 (+0.60) and companions +0.83 (+0.83) after one dose.

## What the DIVER file can and cannot carry

Another agent of this study noticed the trouble with this file. One place per tag and day, without hour, class or error, 25 tag numbers. Three whales in it are known from the other archive to have worn two tags.

| Tag number | Dates with two places | Apart, median | Nearer place, off from GPS and good Argos | Farther place |
| --- | ---: | ---: | ---: | ---: |
| 008 | 24 | 30 km | 6 km | 31 km |
| 009 | 29 | 18 km | 8 km | 23 km |
| 013 | 24 | 24 km | 8 km | 20 km |

- **One of the two tags is fair, the other rough.** The file does not say which. Our guess, not checked: the rough one is the position-only tag with its class B positions left in. Those are off by a median of 24 km.
- A fourth number, 001, also gives two places on a date, 44 km apart. No archive we have says that this whale wore two tags.
- **It can carry** where whales were within some 50 to 100 km, by the week or month. **It cannot carry** who was near whom, who lost whom, or a course over one day.

## Limits

- **An error we did not measure would escape.** In made-up tables with 5% of positions 50 km off, T-2418 doubles its ratio, and one more dose of the measured error often does not show it. Against this speaks only that 1.9% of the measured Argos errors exceed 16 km and 0.1% exceed 40 km.
- **2002 to 2005 is taken from 2011.** Those positions have no class. The error comes from the same kind of tag nine to six years later and from the share of classes in the [project's report](https://espis.boem.gov/final%20reports/4444.pdf) (page 104). Two tags on one whale exist for 2011 only.
- **Bahamas errors are borrowed** from the Gulf of Mexico, though those tags sat on the fin.
- **"At least +0.93" has no upper end but 1.** In made-up whales the correction fell short by 0.06.
- The whales are the ones already scored. This makes the three pages neither more nor less true about whales. It only removes one doubt.
- One agent wrote plan, programs and page. Nobody else has checked them.

## What follows

A new test that sorts tagged whales by distance should first ask how far one whale lies from itself in that very table. Here it was a third of the 16 km used for sorting, and error only blurred. With DIVER it would be more than the 16 km, and error would make results. Where between the two it turns we did not test.

## Data and replay

Files as pinned in [T-2551](next-collection.md) ([S2551G](../../SOURCES.md#s2551g-gulf-of-mexico-positions), [S2551B](../../SOURCES.md#s2551b-bahamas-positions), [S2551A](../../SOURCES.md#s2551a-azores-modelled-tracks), [S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags)) and [DIVER](../../SOURCES.md#s2766d-diver-sperm-whale-tags). No source rows are included. The method of further doses is by [Cook and Stefanski (1994)](https://doi.org/10.1080/01621459.1994.10476871).

```sh
python3 -I experiments/tag-error/measure.py . INPUTS DIVER.csv   # seconds
python3 -I experiments/tag-error/dose.py score . INPUTS          # about 15 minutes
python3 -I experiments/tag-error/after.py . INPUTS DIVER.csv     # about 5 minutes
python3 -I experiments/tag-error/check.py . INPUTS WORKDIR 60    # about 8 minutes
```
