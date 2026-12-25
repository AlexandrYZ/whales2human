# T-2793 · One day under two names: no verdict changes

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · 25 December 2026 · [#2793](https://github.com/DenisSergeevitch/whales2human/pull/2793) · [Plan](plan.md), public before any program ran on a corrected table · [Every command](commands.csv) · [every program](programs.csv)

**This checks our records. It says nothing new about whales.**

**Two tables of Dominica codas write four recording days in two ways, so a program can count one day as two. We ran our published programs again with one name for each day. No page changes its verdict.** That was the planned "no", and it only just reached the coverage the plan asks for: 450 of 553 programs, 81%, 80% needed. For the others we read how they take the date.

**Few programs fall into the trap.** In five studies a number depends on it. Three of the five pages already say so. In the other two the change is in a side number and does not touch the conclusion.

## The trap

| Day | S19A, rows | `DominicaCodas.csv` (S01), rows |
| --- | ---: | ---: |
| 2 March 2015 | 1,270 | 1,205 |
| 19 March 2015 | 254 | 249 |
| 31 March 2015 | 628 | 607 |
| 12 May 2016 | 209 | 206 |
| **Share of the table** | **60%** | **26%** |
| Second way of writing | `02-<March in Hebrew>-2015` beside `02-03-2015` | `02/03/2015` beside `02-03-2015` |

It was known. [SOURCES.md](../../SOURCES.md#s19a-retagged-deployment) names it for S19A, [T-1290](../../theories/failed/final-gap-latency.md) mended itself, and [T-1844](../../tools/corpus-hygiene.md) and T-1868 check new work. Open was which older programs fell into it.

## Studies in which a number moves

| Page | What moves | Published | One name a day | Verdict |
| --- | --- | --- | --- | --- |
| [An inner clock?](../../theories/current/inner-clock.md) T-1374 | Side check on the tag wearers, only in [an output file](../inner-clock/results/rivals.txt): likeness of neighboring gaps, one whale at a time | +0.099 (+0.010 to +0.188), p .020, 16 dates | +0.130 (+0.041 to +0.219), p .001, 13 dates | Same. The page does not use these lines, and they lean further its way |
| | The same, uneven calls | +0.070, p .146, 15 dates | +0.100, p .024, 12 dates | |
| [Small variations in a rhythm](../../theories/current/within-rhythm.md) T-338 | Side check on triples of calls with a catalogue label | 95 triples. Error 2.755 for Repeat, 4.315 for Copy, 6.863 for Local | 117 triples. 3.166, 3.581 and 6.116 | Same, "inconclusive". Repeat still does better than Copy here, by less |
| [Distant groups](../../theories/failed/distant-groups.md) T-1090 | Interval of the ratio on the tags | Program: 1.26 to 1.61, against far groups 1.08 to 1.84 | 1.24 to 1.64, and 1.07 to 1.85 | Same. **The page already prints the right ones** |
| [Width of a forecast](../../theories/current/width-library.md) T-743 | The withdrawn first analysis: dates in the library, and the gain over a fixed width | 98 dates, 0.0325 (0.0097 to 0.0554) | 94 dates, 0.0331 (0.0102 to 0.0562) | Same. **The page already says 94** |
| [Vowels and length](../../theories/current/vowel-length.md) | Codas credited to two whales | The planned check missed 10 of 29 | | **The page already corrects it.** Not run here: no command in a page |

[T-1290](../../theories/failed/final-gap-latency.md) and [the joining test](../../theories/current/near-join.md) met the trap too and mended it before. Their programs print the same now. The first two rows are for the owners to decide. We changed no page. No page of @NikitaZhidkov is concerned.

In T-338 the program looks for the ending `03/2015`, so the 762 rows of March 2015 written `03-2015` got no label. That is the same two ways of writing, but it loses rows and does not count a day twice.

## All programs

The list holds 1,549 programs that name one of the tables and the date, and 192 more whose page hands them the table. Those tested belong to about 370 pages of theories and discoveries.

| | Programs |
| --- | ---: |
| Print the same with one name for each day | 683 |
| Only the spelling of a date or the order of lines moves | 8 |
| **Something moves**, see below | **14** |
| Stop on the changed table, see below | 5 |
| Ran, but opened neither table | 127 |
| Could not be tested, read instead | 373 |
| Not started: all but one do not read the date themselves, and the text of the programs that they use shows how the two ways are brought together | 222 |

The class "something moves" holds the four studies above that we ran and these, which we read one by one: programs that count the ways of writing on purpose ([the check for new work](../../tools/corpus-hygiene.md), a recount), checks that print a hash or how many dates are written in numbers, one label of a row count (901 or 1,203 of the 1,270 rows of 2 March), and one program that cannot read the new spelling and prints the same with the other one.

"Stops" are second programs that compare their result with the published one, or that start another program which refuses the changed file.

**Those that we could not test.** Most need sound recordings or files that we do not hold, some took too long. We read every line in them that takes the date ([list](reading.csv)). Nearly all bring the two ways together first, or use only the year. Five group by the text, but only on days up to 2012, and those have one name. 254 more programs have no command in a page. Among them only the one of the vowel study groups by the text of these days.

## Can this test find a fault?

- **A second count.** A few lines of our own code, written apart, give the same groups for T-1374: 31 groups on 16 dates by the text, 29 on 13 with one name.
- **It finds the known ones.** For T-1090 it gives the interval of the page's own recount to the last digit, and for T-743 the 94 dates of its own correction.
- **A made-up case.** On a made-up table a test that leaves one date out prints "held" only because half of the day stays in training. With one name it prints "failed", and the chain reports it. [All 13 made-up programs](test.txt) are sorted right.
- **A planted second name for a clean day** moved a number in 2 of the 309 commands that got it. So few of our programs group by the text of a date, and this is why so little changes. The copy ran on a part of the commands only, and none of the studies in the table above was among them.
- **The same bytes again** moved nothing in 182 commands. At first 11% moved. That was a fault of our setting, a newer Python, and is mended ([note](plan.md)).
- **A sham**, where the two names change places, showed what moves for silly reasons. In T-1374 it moves p by 0.004 at most, the right reading by 0.12.

**Two of our three guesses held.** We expected 10 to 60 programs with a number that moves: it is 14, most of them trivial. We expected 0 to 2 changed verdicts: it is none. We also expected that more than half of the programs that move with the planted name would move with the right reading. Neither of the two did: they are the programs of the joining test, where joining the two halves of 2 March happens to change nothing.

## Limits

- **The 80% was reached late.** The first passes gave 54% and 71%. We then added missing tables and more time until it was reached. We chose the added programs by what was untested, not by results, but we had seen outputs by then. The reading of the rest does not depend on this line.
- Four programs of the 450 only show that they refuse a changed file. Without them it is 446, still 81%.
- As a check of the list, 60 programs that name a table but never the date were drawn by chance. 27 opened a table, and nothing moved. 11 opened none and 22 did not run.
- "Same" is about what a program prints. It does not show that a study is right.
- Small tables in this repository that were once made from S19A stay as they are.
- Only programs on main at `f5762c9fa`. Open pull requests were not looked at.
- One reader judged the pages. We did not read every program that ran, only those whose output moved or that did not run. They ran without network and could not write outside their own folder.

## For new work

Bring the date to one form before you group by it, or take the day from the name of the tag. [`normalize_s19a_date`](../../tools/check_corpus_hygiene.py) does it for S19A. For `DominicaCodas.csv` replace `/` by `-`. We add no new helper.

## Repeat it

`$D` holds the inputs under the names that the pages use, `$FIX` and `$WORK` are new folders outside the checkout. Several hours. Python 3.14, numpy 2.5.5, scipy 1.18.1, pandas 3.1.2.

```sh
E=experiments/one-day-two-names
python3 -I $E/test.py
python3 -I $E/spell.py "$D/retag.csv" "$D/DominicaCodas.csv" "$FIX"
python3 -I $E/again.py run "$WORK" "$D" nothing="$FIX/nothing" one="$FIX/one" other="$FIX/other" swap="$FIX/swap" slash="$FIX/slash" split="$FIX/split" --jobs 1 --limit 120
python3 -I $E/again.py run "$WORK-2" "$D" nothing="$FIX/nothing" one="$FIX/one" other="$FIX/other" swap="$FIX/swap" slash="$FIX/slash" split="$FIX/split" --jobs 1 --limit 120 --reads unnamed
python3 -I $E/sort.py "$WORK,$WORK-2" commands.csv programs.csv
python3 -I $E/reading.py programs.csv reading.csv
```

`--all` runs every copy on every command. We ran in ten parts with limits from 45 to 400 seconds, so a single run can test a few programs more or less.

The two tables: Assayag, Gero, Paradise and Diamant with the Dominica Sperm Whale Project ([S19A](../../SOURCES.md#s19a-retagged-deployment), SHA-256 `17b37605…`) and Sharma et al. with Project CETI ([S01](../../SOURCES.md#s01-dominica-dialogues), `53dd44fb…`). The runner is [T-2643](../../tools/rerun.md). No rows of the tables are published here.
