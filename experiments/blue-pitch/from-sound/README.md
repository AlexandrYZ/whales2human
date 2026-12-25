# T-1574 · The falling blue whale pitch, checked in the sound

25 December 2026 · @GusevV1987 with Claude Code (Opus 5.6) · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · a reproduction of [@crimeacs's result](../../../discoveries/other-whales.md). An agent did this work. No person has checked it.

**In short.** The published fall of 0.24 Hz a year is in MBARI's sound, not only in the detector's table. We read 652 random hours from the original files, found the calls with another program and measured their pitch without a list of allowed pitches. Depending on the method, blue whale B calls fall by **0.20 to 0.27 Hz a year** between autumn 2015 and autumn 2026. Every range stays below zero. Readers who did not know the year saw a B call starting at the listed time in 32 of the 33 published sample calls. The last one is a B call too, but it starts about 5 seconds before the listed time.

**One of our own rules failed, so by the letter of our plan the verdict is "undecided".** The plan asked readers to confirm 85% of the calls that *our* finder lists. They confirmed 80%. The rule is about our finder, not about the published table, where they confirmed 89%. Our stricter list passes (91%) and gives −0.27 and −0.23 Hz a year. But 2023 has only 11 usable hours in it, and the plan told us to use the looser list when a year has fewer than 15. We changed nothing afterwards and show both lists.

This is a recalculation of old recordings from the same microphone. It is not new evidence that the fall happens elsewhere, and it says nothing about its cause or about whether whales listen to it.

## The answers side by side

Hz a year, straight line through 11 autumns (2024 has no September or October sound), with 95% ranges.

| Way of measuring | Change per year | 2015 | 2026 |
| --- | ---: | ---: | ---: |
| Published: @crimeacs's table, all 638 days | −0.240 (−0.262 to −0.218) | 45.57 | 43.10 |
| Published table, only our 638 random hours | −0.238 (−0.260 to −0.215) | 45.48 | 42.91 |
| Our finder, 1 s after the start, looser list | −0.233 (−0.271 to −0.194) | 44.95 | 42.67 |
| Our finder, middle of the call, looser list | −0.199 (−0.235 to −0.162) | 43.64 | 41.66 |
| Our finder, 1 s after the start, strict list | −0.270 (−0.299 to −0.240) | 45.14 | 42.30 |
| Our finder, middle of the call, strict list | −0.232 (−0.256 to −0.208) | 43.71 | 41.25 |
| No finder: the hump that the calls leave in the average spectrum | −0.235 (−0.267 to −0.202) | 43.67 | 41.21 |
| Read off pictures by three blind readers, 1 s after the start | −0.270 (−0.285 to −0.255) | 45.56 | 42.58 |

The looser list holds 26,069 calls, the strict one 11,139. In the same hours our middle pitch and the published pitch move together: the difference between them changes by +0.009 Hz a year (−0.011 to +0.028) on the looser list and by +0.001 (−0.014 to +0.017) on the strict one.

## What the published "start pitch" follows

It follows the body of the call more than its first second. We matched 7,382 calls that are on both lists.

- Take one constant off (the median difference, 1.85 Hz) and **the published pitch agrees with our middle pitch** (3 to 8 s into the call) within 0.5 Hz in 91% of calls. If published calls of the same hour are mixed up at random, 72% agree. The mean difference of a year stays between 1.75 and 1.86 Hz.
- With our pitch 1 s after the start 71% agree (median difference 0.52 Hz; 58% mixed up). Here the mean difference of a year drifts from 0.27 Hz in 2015 to 0.63 Hz in 2026.

A detector that slides one fixed call shape up and down would do this, because most of the shape is the body. So read −0.240 as the fall of the whole call. The very start may fall a little faster: in the matched calls the step from the start to the middle shrinks by 0.030 Hz a year (0.021 to 0.039). This section was not planned. We saw it after scoring, so it is a lead, not a result.

## What could have made a false fall, and what we found

| Worry | What we found |
| --- | --- |
| The published pitches come in steps of 0.5 Hz | Rounding our own pitches to such steps changes the slope by less than 0.001 Hz a year and no yearly value by more than 0.010 Hz. |
| Calls beyond the ends of the published pitch list | 58 of 210,331 published calls sit at an end. By our finder 0.3% to 2.7% of the calls of a year lie beyond the ends. |
| Other sounds taken for B calls | Of 220 published detections shown blind, 201 are B calls starting where the table says and 19 are B calls that start elsewhere. None is a ship, noise or another whale. |
| Louder or nearer calls in some years | Equal weight to four classes of level: −0.257 (start) and −0.226 (middle), the same as all calls pooled without hour means. |
| Three microphones, one after another | The second one alone, 2017 to 2023: −0.209 (−0.244 to −0.174) and −0.177 (−0.218 to −0.135). With a step allowed at each change, all years: −0.196 and −0.167. |
| Different days in different years | Day of the year held constant: −0.232 and −0.199, unchanged. |
| Missed calls | Of the published calls we have 84%, and between 65% and 94% in single years, fewest in 2025 and 2026. We list calls that the table lacks; they are 0.03 to 0.41 Hz lower in the middle, with no trend. |
| A wrong clock or sample rate | Inside a day the sound runs on: 67 of 1,287 ten-minute marks on nine days look unusual by a rule that flags 5% by chance (64), and one of them has a clear step (22 August 2022). At midnight, where two day files meet, 8 of 36 joins look unusual (2 by chance), spread over 2016 to 2026. So we cannot say how much sound, if any, is missing at midnight. All files used hold exactly 86,400 s. |
| Our own finder drifts | We added 1,676 calls of known pitch to the same hours. The error changes by +0.002 ± 0.007 Hz a year (start) and −0.001 ± 0.002 (middle). |
| Not whales at all | A B call also has tones at one third, two thirds and four thirds of this pitch. They stand in 86%, 88% and 80% of 1,320 strict calls, against 38%, 8% and 19% for a place 2 Hz beside. From April to June, when song is nearly absent, 54 hours gave 7 finds at the strict cutoff. |

## The 33 sample calls

[calls33.csv](calls33.csv) lists all of them with the published pitch, our measurement, the three readings and a SHA-256 of the bytes we read. Rows are counted from 0, in the order of [sample_calls.csv](../sample_calls.csv).

- **Readers:** 32 of 33 have a B call starting at the listed time, each time by all three readers. The exception is row 30, 2 September 2026, 08:59:22 UTC. The call is clear but begins about 5 s earlier.
- **Our finder:** 28 of 33. It lacks rows 11, 16, 24, 27 and 28, where the pictures show a B call. These are our misses.
- **Pitch:** in 27 of these 28 the published pitch and our middle pitch agree within 0.5 Hz after one constant (the median difference, 1.74 Hz).

The readers were AI agents (Claude), three for every picture. **A person's look at these calls is still open.**

## Method

Every constant is in [plan v2](plan-v2.md). In words:

1. **Sound.** [MBARI's Pacific Ocean Sound Recordings](../../../SOURCES.md#s470m-monterey-recordings), 2 kHz day files, 24-bit, read by byte ranges. Every whole day of September and October gets one random hour (seed 1574): 652 hours in 11 years. Hours with more than 10% zeros are dropped, 14 of them. A call counts when it starts inside the hour.
2. **Finding.** Sound at 250 Hz, windows of 2.05 s. In a band of 34 to 54 Hz, the same in all years, the program follows the strongest line for 7.7 s. The line may fall by up to 1.43 Hz a second or rise by up to 0.48. It has to start suddenly, last, and fall by 1.5 to 6 Hz along a smooth curve. The second, lower part of a B call does not count.
3. **Cutoffs.** Mean level of the line in dB above the noise: 12 for the strict list, 9 for the looser one. Played backwards the same hours gave 468 finds at 12, against 11,139 forwards (4.2%).
4. **Pitch.** A tone with free pitch and free slope is fitted to the first 2 s, read 1 s after the start, and to 3 to 8 s, read at 5.5 s.
5. **Yearly value.** Mean of the hour means, hours with 3 or more calls. The published yearly value is a mean of day means.
6. **Comparison.** A pair is one of our calls and one published call with score 2.0 or more, within 4 s after one constant offset in time (0.85 s).
7. **No finder.** For every hour and frequency: the 90th percentile over time minus the median, in dB. Averaged over the year, minus a straight line drawn through 30 to 36 and 52 to 58 Hz. The value is the centre of the upper half of what stands out between 37 and 50 Hz.
8. **Blind readers.** 484 moments plus the 33 sample calls, mixed: 20 a year from the published table, 20 a year from ours, 22 with an added call and 22 with nothing on either list. Year, source and score were hidden. The pitch axis of every picture was shifted by a different hidden amount up to 2.5 Hz. [What the readers were told](programs/readers.md). They found 21 of the 22 added calls and named a call at one of the 22 empty moments.

**Order of the work**, 25 December 2026, UTC. Plan v1 02:01:15. Pilot on 58 hours of August and November. Plan v2 02:29:08 and the finder frozen 02:29:22 (SHA-256 `8a86df81…`), while the sampled hours were still being downloaded, none opened. Our table finished and hashed 02:45:14 (SHA-256 `346f1e75…`). The published `calls.parquet` was downloaded at 02:30 and first opened after 02:45:47. Note on the pictures 02:46:25, before the first picture. The published result was known to us all along, so this is a reproduction and not a blind test. The files and their times were on our own computer. No outsider can check them.

## Where the plans and the work differ

- **Plan v1 to v2.** Two critics read v1 before any sampled hour was opened. They asked for a middle pitch, calls of known pitch, a spring control and one fixed order of verdicts.
- **Thin year.** 2023 has 11 usable hours on the strict list, 15 were asked for, so the looser list became the main one for all years, as v2 says. The rule was written before, but it was applied with both sets of slopes in view, and before any picture was drawn ([note](plan-v2-note.md)). The first table gives both lists throughout.
- **Pictures of our calls.** The same note raised them from 10 to 20 a year, because v2 did not say from which list to take them.

| Mark set in advance | Looser list | Strict list |
| --- | --- | --- |
| Readers confirm 85% of our own calls (v2) | **missed**, 80% | met, 91% |
| 15 usable hours in every year (v2) | met, 37 in the thinnest | **missed**, 11 in 2023; 18 in 2025 |
| Single calls within 0.5 Hz in 90% of pairs (v2) | middle met, 91%; start **missed**, 71% | middle met, 92%; start **missed**, 72% |
| One constant for the whole table at most 0.5 Hz (v2) | **missed**: start 0.52, middle 1.85 | **missed**: start 0.52, middle 1.85 |
| Slope of ours minus the published, same hours, wholly inside ±0.05 (v2: start or middle) | both met: −0.049 to −0.001 and −0.011 to +0.028 | middle met, −0.014 to +0.017; start **missed**, −0.058 to −0.012 |
| Yearly differences scatter by at most 0.15 Hz (v2) | met: start 0.14, middle 0.09 | start **missed**, 0.16; middle met, 0.07 |
| Every year within 0.25 Hz after one constant (v1, replaced by the row above) | start **missed** in 1 of 11 years (2025, −0.33); middle met | start **missed** in 1 of 11 years (2025, −0.31); middle met |
| Added calls: error by year inside ±0.02 Hz a year (v2) | met | met |
| No sign of a wrong clock (v2) | **open** at midnight, see above | the same |

The first row decides: v2 says "undecided" when it is missed. Without that row the plan's order of verdicts gives "reproduced", with a reservation about midnight and, on the strict list, one about the scatter of the start pitch.

## What we do not know

- **Whether it holds at another place.** All of this is one microphone position. [Rice et al. 2022](../../../SOURCES.md#s1574r-blue-whale-pitch) report −0.27 Hz a year off Southern California for 2006 to 2019, on other recordings and at another point of the call (10 s). No range is given there.
- **The exact rate.** The choice of list and of the point in the call moves it between −0.20 and −0.27. Yearly medians in place of means give −0.24 (middle) and −0.28 (start). The second microphone alone and the fits with steps give less, down to −0.17, with wide ranges. The published range (−0.262 to −0.218) covers the scatter of the years around a line, not these choices.
- **How many whales called.** A few singers may supply many calls of an hour.
- **Why the pitch falls, and whether whales notice.**

MBARI measured the same thing on the same recordings by a third way: its notebook [Blue B Call Index](../../../SOURCES.md#sPRNUMn-blue-b-call-index-notebook) gives −0.222 Hz a year for the centre of the call. It was public before this check.

## Repeat it

Every number of the tables above that can be drawn from small files, in a few seconds and without a download ([expected output](output.txt)):

```sh
python3 experiments/blue-pitch/from-sound/check.py
```

SHA-256 of every piece of sound we read: [hours.csv](hours.csv), [other_hours.csv](other_hours.csv) for the pilot and spring, [calls33.csv](calls33.csv) and [clock.csv](clock.csv) for the clock. `check.py` reads [hours.csv](hours.csv) (one row an hour), [matched.csv](matched.csv), [levels.csv](levels.csv), [spectrum.csv](spectrum.csv), [planted.csv](planted.csv), [readers.csv](readers.csv) and [calls33.csv](calls33.csv). It does not cover the single calls of the strict list, yearly medians, the steps allowed at each change of microphone, the rounding, the calls beyond the list, the missed calls, the clock, the overtones and the spring hours. Their programs are named below.

From the sound: about 15 GB are read and 2.4 GB kept in `$D`, outside the repository. Python 3.13, numpy 2.5.5, scipy 1.18.1, numba 0.68.1, pandas 3.1.2, pyarrow 27.0.0, matplotlib 3.11.2.

```sh
mkdir -p "$D/data" && cp -R experiments/blue-pitch/from-sound/programs "$D/work" && ln -s "$PWD" "$D/repo" && cd "$D"
python3 work/list_bucket.py https://pacific-sound-2khz.s3.us-west-2.amazonaws.com "" data/bucket_2khz.csv
python3 work/lists.py                                    # draws the same hours again
python3 work/fetch.py data/sample.csv data/sample 0 1    # sound at 250 Hz
python3 work/scan.py data/sample data/finds 4            # finder forwards and backwards, spectrum
python3 work/table.py                                    # my_calls.csv, SHA-256 346f1e75…
python3 work/mine.py 9 && python3 work/mine.py 12        # our slopes, microphones, levels, day of year
# calls.parquet as in "Blue whale pitch by year", saved as data/calls.parquet
python3 work/compare.py 9 2 && python3 work/compare.py 12 2
python3 work/hump.py && python3 work/grid.py data/matched_9_2.csv 9 && python3 work/harm.py && python3 work/clock.py
```

Calls of known pitch: `bank.py`, `plant.py`. Pictures: `moments.py`, `calls33.py`, `draw.py`. Small tables: `collect.py`, `export.py`. The readers' work is manual and cannot be repeated by a program. Their answers are in the tables.

## Credit

Recordings: MBARI, John Ryan and the Ocean Soundscape team. Result, detector and sample calls: @crimeacs, whose page also asked for this check. The sample calls and the daily table are in the repository because @DenisSergeevitch asked for them at review.
