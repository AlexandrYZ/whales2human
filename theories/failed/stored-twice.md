# T-2829 · No stretch of recordings is stored again under another date in ten more collections

**We found none among 1,367,945 files, as listed on 25 December 2026.** [T-2700](https://github.com/DenisSergeevitch/whales2human/pull/2700) by @abarsegov had found 1,547 recordings of summer 2018 stored again as spring 2020 in one collection of NOAA's sound archive. Such a copy can put the same whales into both halves of a test. The other collections on which our pages rest show nothing like it.

**We read lists of files, not the sound or its checksums.** So this holds for stretches of about ten files or more that were packed anew in the same way, and for single files copied byte by byte. A single file packed anew would escape. So would most copies cut elsewhere.

**One recording does lie there twice,** under two times of the same day (below). No page of ours names it.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2829](https://github.com/DenisSergeevitch/whales2human/pull/2829) · 25 December 2026 · [plan, public before the comparison](../../experiments/stored-twice/plan.md) · [output](../../experiments/stored-twice/score.txt) · [replay](#replay)

## How sizes can show a copy

FLAC files are larger when the sound is louder. The sizes of files that follow each other are therefore a trace of the sea's loudness, and a copy keeps that trace. In T-2700's case copy and original differ by at most 4,094 bytes, in files of 1.2 GB.

1. **Same bytes:** two files with one checksum of the whole file.
2. **Same sizes:** a row of files in two places, forward or backward, with sizes equal to within 4,096 bytes, and rare enough not to be chance.
3. **Same trace:** 192 changes of size in a row that rise and fall alike (correlation 0.68 or more). This is for copies at another sampling rate.

A copy counts if its two dates are more than a day apart.

## Result

"Would be found" is the share of stretches of 10 files, drawn at random, whose sizes are rare enough to be found if they lay there twice. The last column counts pages that name the collection or link to a file that does ([list](../../experiments/stored-twice/pages.txt)).

| Collection | Files | Same bytes | Same sizes | Same trace | Would be found | Pages |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PASCAL, 2016 | 53,827 | 0 | 0 | 0 | 94% | 11 |
| CCES, 2018 | 56,414 | 0 | 0 | 0 | 97% | 15 |
| PIPAN, 10 kHz | 53,492 | 0 | 0 | 0 | 99% | 4 |
| PIPAN, 200 kHz | 278,911 | 0 | broke off, then 0 | 31, a daily rhythm | 100% | 4 |
| ESRF, 8 kHz | 430,970 | 0 | 0 | 0 | 97% | 2 |
| ESRF, 250 kHz | 419,581 | 0 | broke off, then 0 | 0 | 69% | 2 |
| DCLDE 2015 | 5,611 | 0 | 0 | 0 | 100% | 7 |
| DCLDE 2018 | 2,861 | 0 | 0 | lists too short | 100% | 1 |
| DCLDE 2022, Hawaii | 26,332 | 0 | 0 | 0 | 99% | 46 |
| DCLDE 2027 | 20,766 | 0 | 0 | 0 | 99% | 2 |
| FLIP | 16,067 | 0 | 0 | 0 | 100% | 10 |
| SHRU | 3,113 | 0 | 0 | 0 | 100% | 5 |

**By the plan, two rows are "cannot be told".** At PIPAN 200 kHz and ESRF 250 kHz the second look broke off, because about 735 nearly empty files in a row and many quiet files of like size gave millions of chance rows. **After the score** we looked up only rows whose sizes say something, which the plan asks of a found row anyway. Then the look ran through and found nothing in any collection ([output](../../experiments/stored-twice/after.txt)). It still found the same 1,135 pairs of T-2700.

**The 31 alarms by trace are no copies, as far as we can see.** All are at Palmyra, a reef island where the sound rises and falls with the hour. In 20 of 31 the two stretches start within an hour of the same time of day. With the usual size at each hour taken away, their correlation of 0.68 to 0.76 falls to 0.41 or less. No row of like sizes supports them.

## The one recording with two times

PASCAL, drift 12, 5 September 2016: `1543540774.160905013146.flac` and `1543540774.160905083146.flac` are the same bytes. The times are exactly seven hours apart, the step between Pacific summer time and universal time. The size fits the neighbours of 08:31 better than those of 01:31. So the sound of 01:31:46 is probably missing. Do not use the file under that name.

## How good is the search?

| Test | Found |
| --- | --- |
| T-2700's own copies, by sizes alone | 1,135 of 1,547, none that is not on its list |
| False alarms on 399,653 files that T-2700 had cleared | 0 |
| False alarms on 300 made-up lists without a copy | 0 |
| The same recordings at 10 and at 200 kHz (PIPAN) | 79% of 66 pieces of 193 files |
| Hours of the Gulf **cut half a file later** | **6%** of 172 pieces |
| Copies put into the real lists, 20 in each collection, 10 files in a row (after the score) | 233 of 240 |
| The same, 7 files in a row | 163 of 240, **at ESRF none of 40** |

In the last two rows no wrong pair came up ([output](../../experiments/stored-twice/planted.txt)).

The limits were chosen on the cleared lists and the PIPAN pairs, so the first zero is partly by choice.

## What it does not show

- **The checksum of the sound was not read.** We meant to, as T-2700 did. But we had a limit of 500 MB from the archive and our lists of files alone took about 0.7 GB, because we had not counted them. We stopped all downloads. T-2700's program on these folders would settle single files.
- **Not looked at:** ESRF station 19, the second year of station 17, and stations 2 to 9, 18 and 20, because our list was cut off. The finding on [air guns](../../discoveries/air-guns.md) uses stations 13 to 17 and 19. Also not: WAV files (3,574 in DCLDE 2027) and sound outside this bucket, such as the WhAM clips, the Watkins cuts and WhaleSonic.
- Copies in mixed order, in rows shorter than about ten files.
- Whether a date is right when the sound is stored once.

## For later studies

**You may cite:** "No stretch of recordings stored again under another date was found in PASCAL, CCES, PIPAN, ESRF (stations 1, 10 to 16 and the first year of 17), DCLDE 2015, 2018, 2022 and 2027, FLIP and SHRU, by file sizes, lists of 25 December 2026 (T-2829)."

**Two addresses, one recording.** All 26,332 files of DCLDE 2022 also lie in the bucket `noaa-pifsc-bioacoustic`, under the same names and with the same bytes. PIPAN keeps 46,810 recordings at both 10 and 200 kHz. Names and dates are right in both, but count them once.

## Replay

[search.py](../../experiments/stored-twice/search.py) as scored is in commit `aa3512b46`. Later it gained one option that only the programs written after the score use.

The lists are not in the repository. [list.py](../../experiments/stored-twice/list.py) fetches them, about 230 bytes a file and 0.2 GB for ESRF. [lists.txt](../../experiments/stored-twice/lists.txt) has their SHA-256. Python 3 and numpy. The search takes about two minutes, the tests about a quarter of an hour:

```sh
python3 -I experiments/stored-twice/search.py score LISTS alarms.csv
python3 -I experiments/stored-twice/search.py test CLEARED LISTS repeated.csv      # repeated.csv from T-2700
python3 -I experiments/stored-twice/after.py CLEARED LISTS repeated.csv            # chosen after the score
python3 -I experiments/stored-twice/planted.py LISTS                               # chosen after the score
```

`CLEARED` holds the lists of `boem/audio/boem_ngomexpam/rockhopper/` and `adeon/audio/sav/`.

**Sources:** [PASCAL](../../SOURCES.md#s285p-pascal-recordings), [CCES](../../SOURCES.md#s279a-california-current-audio), [PIPAN](../../SOURCES.md#s2636p-pacific-islands-recordings-of-noaa), [ESRF](../../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada), [DCLDE 2015](../../SOURCES.md#sdclde15-dclde-2015-california-harps), [DCLDE 2022](../../SOURCES.md#s08-hawaiian-array), [FLIP](../../SOURCES.md#smbarc-mbarc-flip-raw-audio), [SHRU](../../SOURCES.md#s1812g-gulf-receivers), all kept open by NOAA's National Centers for Environmental Information.
