# T-1574 · The falling blue whale pitch, checked in the sound

25 December 2026 · @GusevV1987 with Claude Code (Opus 5.6) · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · a reproduction of [@crimeacs's result](../../../discoveries/other-whales.md). An agent did this work. No person has checked it.

**In short.** B calls are long, low, slowly falling tones, part of the blue whale's song. The published fall of their pitch, 0.24 Hz a year, is in MBARI's sound and not only in the detector's table. We read 652 random hours from the original files, found the calls with another program and measured their pitch without a list of allowed pitches. Depending on the method, blue whale B calls fall by **0.20 to 0.27 Hz a year** between autumn 2015 and autumn 2026. Every range in the table below stays under zero. The low end, 0.20, comes from a few hours of other sounds in our own list. With their effect limited the range is 0.22 to 0.28. Readers who did not know the year saw a B call starting within about 2 seconds of the listed time in 32 of the 33 published sample calls. The last one is a B call too, but it starts about 5 seconds before the listed time.

**Under our own plan the verdict is still "undecided".** The plan asked readers to confirm 85% of the calls that *our* finder lists. They confirmed 80%. This mark is about our finder. For the published table the share is 89%. Our finder scores every call, and the stricter list keeps the clearest. It passes (91%) and gives −0.27 and −0.23 Hz a year. But 2023 has 11 usable hours in it (hours with 3 or more calls), and the plan told us to use the looser list when a year has fewer than 15. We kept that rule and show both lists. Other marks that were missed are [listed below](#where-the-plans-and-the-work-differ).

This is a recalculation of old recordings from the same place. It is not new evidence that the fall happens elsewhere. It says nothing about the cause or about whether whales listen to it.

## The answers side by side

Hz a year, straight line through 11 autumns (2024 has no September or October sound), with 95% ranges.

| Way of measuring | Hours | Change per year | 2015 | 2026 |
| --- | ---: | ---: | ---: | ---: |
| Published: @crimeacs's table, all 638 days | | −0.240 (−0.262 to −0.218) | 45.57 | 43.10 |
| Published table, in our random hours | 411 | −0.238 (−0.260 to −0.215) | 45.48 | 42.91 |
| Our finder, 1 s after the start, looser list | 570 | −0.233 (−0.271 to −0.194) | 44.95 | 42.67 |
| Our finder, middle of the call, looser list | 570 | −0.199 (−0.235 to −0.162) | 43.64 | 41.66 |
| Our finder, 1 s after the start, strict list | 408 | −0.270 (−0.299 to −0.240) | 45.14 | 42.30 |
| Our finder, middle of the call, strict list | 408 | −0.232 (−0.256 to −0.208) | 43.71 | 41.25 |
| No finder: the hump that the calls leave in the average spectrum | 638 | −0.235 (−0.267 to −0.202) | 43.67 | 41.21 |
| Read off pictures by three blind readers, 1 s after the start | | −0.270 (−0.285 to −0.255) | 45.56 | 42.58 |

"Hours" counts those with 3 or more calls, of 638 that could be used. The row of the pictures uses the 380 confirmed calls of both lists. The looser list holds 26,069 calls, the strict one 11,139.

**A few hours of other sounds in our own list flatten our looser line.** Eight hours lie more than 3 Hz from the median hour of their year. Every hour with 3 or more calls counts the same, whether it has 3 or 97. Three hours of 2026 weigh most: 17 September 19 h, 22 September 14 h and 25 October 17 h, with 4, 6 and 5 calls. Without these three the slopes are −0.250 and −0.216. The hour with the most such calls, 13 October 2022 17 h, changes little (0.002). Most of its 97 look like short units of another animal's song. By their pitch, four of the eight hours hold two likely B calls each beside the false ones ([list](outputs/mine_9.txt)). The critics found this after scoring, so the planned numbers stay in the table above. Four ways to limit the effect agree:

| Looser list | Hours | 1 s after the start | Middle of the call |
| --- | ---: | ---: | ---: |
| As planned | 570 | −0.233 | −0.199 |
| Without hours more than 3 Hz from the median hour of their year | 562 | −0.256 (−0.276 to −0.237) | −0.222 (−0.239 to −0.205) |
| Without hours more than 1.5 Hz from it | 554, 552 | −0.262 (−0.283 to −0.241) | −0.230 (−0.248 to −0.211) |
| Only hours with a published call, whatever the pitch | 477 | −0.261 (−0.283 to −0.239) | −0.227 (−0.244 to −0.210) |
| Median hour of each year in place of the mean | 570 | −0.261 (−0.282 to −0.240) | −0.229 (−0.246 to −0.211) |

The same on the strict list gives −0.27 to −0.28 and −0.24.

**A third finder was made by one of the critics before opening our programs.** It searches for straight falling lines of 8 s, with no call shape. The published number was known to the critic. By the critic's own rule, the median of the hour medians, it gives −0.250 (−0.273 to −0.227) at the start of the line and −0.236 (−0.255 to −0.217) about 6 s into it. Other cutoffs give −0.22 to −0.26. By the rule of this page, the mean of the hour means, it gives −0.240 (−0.281 to −0.199) and −0.217 (−0.250 to −0.184), and its loosest cutoff −0.17 to −0.20. [Program](programs/critic_lines.py), [output](outputs/critic_lines.txt).

In the same hours our middle pitch and the published pitch move together: the difference between them changes by +0.009 Hz a year (−0.011 to +0.028) on the looser list and by +0.001 (−0.014 to +0.017) on the strict one.

## What the published "start pitch" may follow

It seems to follow the body of the call more than its first second. All of this was looked at after scoring.

**Year by year.** In 7,382 calls that are on both lists the mean difference between the published pitch and our middle pitch (3 to 8 s into the call) stays between 1.75 and 1.86 Hz in every year. The difference to our pitch 1 s after the start grows from 0.27 Hz in 2015 to 0.63 Hz in 2026.

**An imitation.** A detector that slides one fixed call shape up and down would follow the body, because most of the shape is the body. We imitated one, after an idea and a first version of a critic: the median curve of our loud calls (score 16 or more, every year with the same weight), moved in the same steps of 0.5 Hz along 2,125 shared calls of the strict list (up to 200 a year, seed 1583).

| Compared with the published pitch | Same step | At most one step off |
| --- | ---: | ---: |
| One fixed shape of 8 s | 71% | 98% |
| One fixed shape of 3 s | 32% | 85% |
| Chance: another published call of the same hour | 43% | 84% |

With both shapes the difference to our start pitch grows as it does for the published pitch (0.03 Hz a year), so this growth alone does not tell a long shape from a short one. The single calls speak for the long one.

**Our two pitches, call by call.** After one constant (the median difference, 1.85 Hz) the published pitch agrees with our middle pitch within 0.5 Hz in 91% of calls, and with our start pitch in 71% (median difference 0.52 Hz). With the published calls of the same hour mixed up it is 72% and 58%. This comparison alone settles nothing: our start pitch is three times less exact than our middle pitch, and with the same error added the 91% drops to 70%.

If the published pitch does follow the body, −0.240 describes the fall of the whole call, and the very start falls a little faster: in the shared calls the step from the start to the middle shrinks by 0.030 Hz a year (0.021 to 0.039).

## What could have made a false fall, and what we found

Where a row gives two numbers, the first is the pitch 1 s after the start and the second the middle of the call, both from the looser list.

| Worry | What we found |
| --- | --- |
| The published pitches come in steps of 0.5 Hz | Rounding our own start pitches to such steps changes the slope by 0.001 Hz a year or less and no yearly value by more than 0.010 Hz. |
| Calls beyond the ends of the published pitch list | 58 of 210,331 published calls sit at an end. By our finder 0.3% to 2.7% of the calls of a year lie beyond the ends. |
| Other sounds taken for B calls, published table | Of 220 published detections shown blind, 201 have a B call starting within 4 s. In the other 19 the readers saw a B call, but none starting there. In a second look, not blind, a critic and the agent that did this work placed all 19 inside a B call that began 4 to 17 s before the marked moment (second 0, see Method 7), five of them in the pause between its two parts. The 201 confirmed ones alone give −0.253 (−0.267 to −0.239). |
| Other sounds taken for B calls, our own list | See above: they flatten our looser line. 93 hours have 3 or more of our calls and none in the published table, 51 of them in 2023, 2025 and 2026. |
| Louder or nearer calls in some years | All calls pooled: −0.257 and −0.226. Equal weight to four classes of level: the same. |
| Three hydrophones, one after another | The second one alone, 2017 to 2023: −0.209 (−0.244 to −0.174) and −0.177 (−0.218 to −0.135). With a step allowed at each change, all years: −0.196 (−0.286 to −0.106) and −0.167 (−0.250 to −0.083). |
| Different days in different years | Day of the year held constant: −0.232 and −0.199, unchanged. |
| Calls that one of the lists lacks | Our looser list has 84% of the published calls (65% to 94% by year, lowest in 2025 and 2026). The table has 28% of ours (18% to 34%). Those it lacks are 0.03 to 0.41 Hz lower in the middle. This gap shrinks by 0.02 Hz a year (0.00 to 0.04), too little to make the fall. One reason for the missed calls: our finder asks for a fall of 1.5 Hz or more, and calls have become flatter. The share just above this limit (under 1.8 Hz) grows from 10% in 2015 to 21% to 25% since 2023. |
| A wrong clock or sample rate | A hum at 60 Hz, from mains power or generators, can be seen in the recordings. It wanders a little from hour to hour, so the recorder's own clock does not make it. In the mean spectrum of the hours its peak stands within 0.013 Hz of 60 in each of the 11 years (weakest in 2016). A clock that made this fall would have moved the hum by 0.3 Hz more every year. Plan v2 asked for such a test. Our first, coarser look missed the hum, and a critic found it after scoring. The same look at 30 Hz fails in 2017 and 2020, where no clear line stands there. |
| Gaps where files meet | At 1,287 ten-minute marks inside nine days the sound runs on: 67 look unusual by a rule that flags 5% by chance (64), and one of them (22 August 2022) has a larger jump than any place without a mark. At midnight, where two day files meet, 8 of 36 joins look unusual (2 by chance). Some sound may be missing there. That could move the time of a call, not its pitch. All files used have the length of exactly 86,400 s. The headers of 33 of them, three a year, all say 2,000 samples a second and 24 bits. |
| Our own finder drifts | We added 1,676 calls of known pitch to 22 of the same hours, two a year. The finder lists 72% of them (strict list 53%). Its error changes by +0.003 ± 0.008 Hz a year (start) and −0.001 ± 0.002 (middle). |
| Our finder reports calls that are not there | In the same sound played backwards it lists 7.8% as many as forwards (strict list 4.2%), and 11% and 12% in 2025 and 2026. In 54 hours of April to June, when song is nearly absent, it lists 30, of them 7 on the strict list. We looked at six of the 7, after scoring: all are B calls, one of them listed twice. |
| Not whales at all | A B call has tones at one third, two thirds and four thirds of this pitch. They stand in 86%, 88% and 80% of 1,320 strict calls, against 38%, 8% and 19% at a place 2 Hz beside. |
| The other tones of the call | In the spectrum of the median moment the lowest tone moves from 14.33 to 13.56 Hz, −0.070 Hz a year (−0.075 to −0.064). Three times that is −0.21. Seen after scoring, in 10 years. The wider hump measure of the first table fails there: +0.072 (−0.077 to +0.221) near 15 Hz. Near 29 Hz it gives −0.135 (−0.171 to −0.098), where two thirds of the fall would be −0.16. |

## The 33 sample calls

[calls33.csv](calls33.csv) lists all of them with the published pitch, our measurement, the three readings and a SHA-256 of the bytes we read. Rows are counted from 0, in the order of [sample_calls.csv](../sample_calls.csv).

- **Readers:** in 32 of 33 a B call starts within 4 s of the marked moment (second 0, see Method 7), each time by all three readers. The start they read lies within 1 s of the listed time in 27 calls and within 2.2 s in all 32.
- **The exception is row 30**, 2 September 2026, 08:59:22 UTC. The B call is clear, but the readers do not see it start there. In our picture it begins about 5 s before the listed time. That number was read off by the agent that did this work.
- **Our finder** has a call within 4 s of the listed time for 28 of 33. One of them is row 30: it starts half a second before the listed time, against the readers, so both programs seem to enter this call late. It lacks rows 11, 16, 24, 27 and 28, where the pictures show a B call.
- **Pitch:** in 27 of these 28 the published pitch and our middle pitch agree within 0.5 Hz after one constant (the median difference, 1.74 Hz). Row 30 is the one that does not.

The readers were AI agents (Claude), three for every picture. **A person's look at these calls is still open.**

## Method

1. **Sound.** [MBARI's Pacific Ocean Sound Recordings](../../../SOURCES.md#s470m-monterey-recordings), CC BY 4.0, 2 kHz day files, 24-bit, read by byte ranges. Every whole day of September and October gets one random hour (seed 1574): 652 hours in 11 years. We read 64 s more on either side, cut at the ends of the file. Hours with more than 10% zeros are dropped, 14 of them (zeros count when 100 or more stand in a row). A call counts when it starts inside the hour.
2. **Finding.** Sound at 250 Hz, windows of 2.05 s. In a band of 34 to 54 Hz, the same in all years, the program follows the strongest line for 7.7 s. The line may fall by up to 1.43 Hz a second or rise by up to 0.48. It has to start suddenly, last, and fall by 1.5 to 6 Hz along a smooth curve. The second, lower part of a B call does not count.
3. **Cutoffs.** Mean level of the line in dB above the noise: 12 for the strict list, 9 for the looser one.
4. **Pitch.** A tone with free pitch and free slope is fitted to the first 2 s, read 1 s after the start, and to 3 to 8 s, read at 5.5 s. The first may lie up to 1.5 Hz from the line, the second up to 1.0 Hz.
5. **Yearly value.** Mean of the hour means, hours with 3 or more calls. The published yearly value is a mean of day means.
6. **Comparison.** A pair is one of our calls and one published call with score 2.0 or more, within 4 s after one constant offset in time (0.85 s). With the published cutoff of 3.0 the difference changes by −0.018 Hz a year (−0.039 to +0.003) at the start and +0.011 (−0.006 to +0.029) in the middle.
7. **Blind readers.** 484 moments in mixed order: 20 a year from the published table, 20 a year from ours, 22 with an added call and 22 with nothing on either list. The 33 sample calls stood on six sheets of their own, without empty moments between them. Year, source and score were hidden. The pitch axis of every picture was shifted by a different hidden amount up to 2.5 Hz. "Here" means a B call starting within 4 s of second 0 of the picture. For published detections and sample calls second 0 is the listed time plus 0.85 s, the constant difference between the two programs. The starts read in the 201 confirmed detections lie within 2.7 s of the listed time itself. In two of the other 19 our finder puts the start 3.7 and 3.8 s before it. [What the readers were told](programs/readers.md). They found 21 of the 22 added calls and saw a call starting at 1 of the 22 empty moments. In 8 more of these they saw a B call elsewhere in the picture.

**Constants.** Those of the finder are in [plan v2](plan-v2.md). These were set later, or are missing there:

- **Hump in the average spectrum:** windows of 1,024 samples at 250 Hz, half overlapping. For every hour and frequency the 90th percentile over time minus the median, in dB. Mean over the hours of a year, minus a straight line drawn through 30 to 36 and 52 to 58 Hz. The value is the centre of what stands out between 37 and 50 Hz by at least half of its greatest height. For the other tones: 26 to 33 Hz with the line through 23 to 25 and 34 to 36 Hz, and 12.5 to 17 Hz with 9 to 11.5 and 33 to 36 Hz.
- **Tones at other multiples:** up to 120 strict calls a year (seed 1581), 3 to 8 s into the call. The sound is turned back by one, two or four thirds of the call's own fall. A tone is there when the strength within 0.15 Hz of the right place (0.2 Hz for four thirds) is more than 4 times the median beside it. Set after the comparison was seen.
- **Clock:** 2 s on either side of a mark. "Unusual" means that the error of a linear prediction (24 samples) within 20 ms of the mark is among the top 5% of the piece.
- **Hum:** spectra of 131 s pieces, half overlapping, each divided by the median of 1 Hz around, capped at 20, averaged over the hours of a year. The highest place between 56 and 64 Hz after smoothing over 5 steps (0.04 Hz).
- **Classes of level:** quarters of all calls of a list by the median level of the line.
- **Sample calls:** 10 min of sound on either side, cut at the ends of the file.

**Order of the work**, 25 December 2026, UTC. Plan v1 02:01:15. Pilot on 58 hours of August and November (one is empty; plan v2 says 56). Plan v2 02:29:08 and the finder frozen 02:29:22 (SHA-256 `8a86df81…`), while the sampled hours were still being downloaded, none opened. Our table finished and hashed 02:45:14. The published `calls.parquet` was downloaded at 02:30 and first opened after 02:45:47. Note on the pictures 02:46:25, before the first picture. The published result was known to us all along, so this is a reproduction and not a blind test. All this was on our own computer, and the commits of the plans were made after the scoring. So no outsider can check the order.

**A wrong hash on the way.** The hash of our table saved at 02:45:14, `346f1e75…`, covers 26,018 of its 26,069 rows, because the program read the file before it was fully written. The whole file has `67f39df4d22cdc6fa1ad45be6c658b8a5d2b0fc36a2d88ca26663ce9b034ead0`. Built again from the saved finds it comes out the same. The program is repaired.

## Where the plans and the work differ

- **Plan v1 to v2.** Two critics read v1 before any sampled hour was opened. They asked for a middle pitch, calls of known pitch, a spring control and one fixed order of verdicts. The yearly value changed from all calls pooled to the mean of hour means. Pooled it is −0.257 (−0.278 to −0.236) and −0.226 (−0.243 to −0.209).
- **Thin year.** 2023 has 11 usable hours on the strict list, 15 were asked for, so the looser list became the main one for all years. The rule was written before, but it was applied with both sets of slopes in view, before any picture was drawn ([note](plan-v2-note.md)).
- **Pictures of our calls.** The same note raised them from 10 to 20 a year, because v2 did not say from which list to take them.
- **Added calls.** v2 asked for 100 a year. We made 120 to 163 a year, in two hours of each year.
- **Late, or missed early.** The hum that tests the clock was found after scoring. v1's upper limit of 5% false alarms was met in the pilot by the strict list alone.

The main marks set in advance:

| Mark | Looser list | Strict list |
| --- | --- | --- |
| Readers confirm 85% of our own calls (v2) | **missed**, 80% (range about 74 to 85) | met, 91% |
| 15 usable hours in every year (v2) | met, 37 in the thinnest | **missed**, 11 in 2023; 18 in 2025 |
| Our slope below zero (v1, v2) | met | met |
| Our slope within 0.05 of −0.240 (v2) | met: −0.233 and −0.199 | met: −0.270 and −0.232 |
| Published calls in our hours within 0.05 of −0.240 (v2) | met, −0.238 | the same |
| Our slope minus the published, same hours, range inside ±0.05 (v2: start or middle) | both met: −0.049 to −0.001 and −0.011 to +0.028 | middle met, −0.014 to +0.017; start **missed**, −0.058 to −0.012 |
| Single calls within 0.5 Hz in 90% of pairs (v2) | middle met, 91%; start **missed**, 71% | middle met, 92%; start **missed**, 72% |
| One constant for the whole table at most 0.5 Hz (v2) | **missed**: start 0.52, middle 1.85 | **missed**: start 0.52, middle 1.85 |
| Yearly differences scatter by at most 0.15 Hz (v2) | met: start 0.14, middle 0.09 | start **missed**, 0.16; middle met, 0.07 |
| Every year within 0.25 Hz after one constant (v1) | start **missed** in 2025, −0.33 (with the constant of single calls in 2023 too); middle met | start **missed** in 2025, −0.31 (the same); middle met |
| 80% of the published detections are B calls (v1) | met, 89% start there | the same |
| Added calls: error by year inside ±0.02 Hz a year (v2) | met | met |
| Level, one hydrophone, hump, day of the year: slope moves by less than 0.05, hump 0.08 (v2) | met | met |
| No sign of a wrong clock (v2) | met by the hum, tested after scoring; some joins at midnight look unusual | the same |

The first row decides: v2 says "undecided" when it is missed. Without that row the order of verdicts in v2 gives "reproduced", with a reservation about the joins at midnight and, on the strict list, one about the scatter of the start pitch. By the older v1 it would be "trend reproduced, details not" on the looser list. On the strict list v1's mark for the slope is missed too (−0.058, limit −0.050).

## What we do not know

- **Whether it holds at another place.** All of this is one position. [Rice et al. 2022](../../../SOURCES.md#s1574r-blue-whale-pitch) report −0.27 Hz a year off Southern California for 2006 to 2019, on other recordings and at another point of the call (10 s). No range is given there.
- **The exact rate.** The choice of list and of the point in the call moves it between −0.20 and −0.27, or −0.22 and −0.28 without the hours of other sounds. The median call of each year gives −0.28 (start) and −0.24 (middle). The second hydrophone alone, the fits with steps and the third finder at its loosest cutoff give less, down to −0.17, with wide ranges. The published range (−0.262 to −0.218) covers the scatter of the years around a line, not these choices.
- **How sure a single year is.** By blocks of 7 days most yearly values are uncertain by 0.02 to 0.14 Hz (one standard error), but by 0.20 to 0.28 in 2023 and 2026, and by 0.47 in 2026 on the strict list. The line gives all years the same weight.
- **How many whales called.** A few singers may supply many calls of an hour.
- **Why the pitch falls, and whether whales notice.**

MBARI's own notebook [Blue B Call Index](../../../SOURCES.md#sPRNUMn-blue-b-call-index-notebook) finds −0.222 Hz a year on the same recordings, for the monthly centre of the same tone from July to January. It was public before this check.

## Repeat it

Most numbers of this page, in a few seconds and without a download ([expected output](output.txt)). It needs numpy and pandas.

```sh
python3 experiments/blue-pitch/from-sound/check.py
```

It reads [hours.csv](hours.csv) (one row an hour), [matched.csv](matched.csv), [levels.csv](levels.csv), [spectrum.csv](spectrum.csv), [planted.csv](planted.csv), [readers.csv](readers.csv) and [calls33.csv](calls33.csv). The other numbers are in the [saved outputs](outputs/) of the programs that need the full table of calls or the sound: medians and steps at each change of hydrophone (`mine_9.txt`, `mine_12.txt`), single calls of the strict list and missed calls (`compare_*.txt`), rounding and ends of the list (`grid_*.txt`), tones at other multiples (`harm.txt`, `hump.txt`, `line.txt`), the hum (`mains.txt`), the one fixed shape and chance (`imitate.txt`), the third finder (`critic_lines.txt`), `clock.txt`, `headers.txt` and `spring.txt`.

SHA-256 of every piece of sound we read: [hours.csv](hours.csv), [other_hours.csv](other_hours.csv) for the pilot and spring, [calls33.csv](calls33.csv), [clock.csv](clock.csv), and [headers.txt](outputs/headers.txt) for the headers. `calls.parquet` has `8b7571ddb8307716c62b029416ec18ce5d9c7b6274f1c219b9c8b1c04f939c31`. Our full table of 26,069 calls (3 MB) is not in the repository. The steps below rebuild it.

From the sound: about 17 GB are read and 3 GB kept in `$D`, outside the repository. Python 3.13, numpy 2.5.5, scipy 1.18.1, numba 0.68.1, pandas 3.1.2, pyarrow 27.0.0, matplotlib 3.11.2.

```sh
mkdir -p "$D/data" && cp -R experiments/blue-pitch/from-sound/programs "$D/work" && ln -s "$PWD" "$D/repo" && cd "$D" && mkdir -p work/public
python3 work/list_bucket.py https://pacific-sound-2khz.s3.us-west-2.amazonaws.com "" data/bucket_2khz.csv
python3 work/lists.py                                              # draws the same hours again
for s in sample pilot spring; do python3 work/fetch.py data/$s.csv data/$s 0 1; done
python3 work/scan.py data/sample data/finds 4                      # finder forwards and backwards, spectrum
python3 work/scan.py data/spring data/finds_spring 4
python3 work/table.py                                              # my_calls.csv, SHA-256 67f39df4…
python3 work/mine.py 9 && python3 work/mine.py 12                  # our slopes
# calls.parquet as in "Blue whale pitch by year", saved as data/calls.parquet
python3 work/compare.py 9 2 && python3 work/compare.py 12 2
python3 work/grid.py data/matched_9_2.csv 9 && python3 work/grid.py data/matched_12_2.csv 12
python3 work/hump.py && python3 work/line.py && python3 work/harm.py && python3 work/spring.py && python3 work/clock.py && python3 work/headers.py
python3 work/mains.py && python3 work/mains_fit.py && python3 work/mains_hours.py    # the hum
python3 work/imitate.py start_pitch_hz                             # one fixed call shape
python3 work/critic_lines.py 0 1 && python3 work/critic_lines.py sum
for k in 0 1 2; do python3 work/plant.py data/sample work/plant_s$k.csv 1578 2 $k/3; done    # added calls
python3 work/moments.py 0.85 && python3 work/calls33.py get && python3 work/calls33.py look 0.85    # pictures
```

The readers' work is manual and cannot be repeated by a program. Their answers are in the tables. `collect.py` and `export.py` make the small tables.

## Who checked this

Two critics read plan v1, and two others checked the finished work. All were separate Claude agents that had done none of it. The last two found the hours of other sounds, the hum, what the 19 doubtful detections are, and several sentences that claimed too much. They checked the repairs too.

## Credit

Recordings: MBARI, John Ryan and the Ocean Soundscape team. Result, detector and sample calls: @crimeacs, whose page also asked for this check. The sample calls and the daily table are in the repository because @DenisSergeevitch asked for them at review.
