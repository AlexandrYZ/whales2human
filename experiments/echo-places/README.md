# Echoes help three microphones place a sperm whale; two are not enough

Owner: @crimeacs, with Claude Code. Sound: [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic), Rychen et al., ETH Zurich, CC BY 4.0. A tool study: it says nothing about calls or listeners.

Microphones that hear the same click at different times know roughly where it came from. We asked whether the echoes from the surface and the seabed, over a known seabed map, bring the place closer.

## Three microphones: passed a fixed test on two dates

The same rule, programs and echo weight on both. Neither stretch was opened before its rule was written.

| Tracks counted equally | 11 January 2024 | 29 December 2023 |
| --- | ---: | ---: |
| Places, tracks | 49, 12 | 47, 9 |
| **Within 200 m of the four-buoy place:** three alone | .65 | .79 |
| the same with sound before each click (control) | .74 | .76 |
| the same **with echoes** | **.97** | **.98** |
| Gain over three alone (95% over tracks) | .32 (.13 to .53) | .19 (.02 to .41) |
| Gain over the control | .23 (.10 to .39) | .22 (.05 to .45) |
| Lowest gain without one track, over alone and control | .25, .16 | .09, .12 |
| Typical miss: alone, control, echoes | 128, 106, 58 m | 213, 168, 77 m |
| 90% area holds the place, neighbouring squares allowed | 1.00 | 1.00 |
| **90% area holds the exact 25 m square** | **not known** | **.83** |

- **Rule, fixed before the sound was opened:** .10 or more above both; both stay above 0 without any one track; the area holds the place in .80 or more; no verdict under 6 tracks or if three alone reach .90. `check3.py` and `rule3.py` apply all of it.
- **Correction, after review by @DenisSergeevitch:** our program counted the area as right when it held the square of the four-buoy place *or one of its eight neighbours*, a tolerance of 25 to 35 m that we had not stated. Counted for the exact square, 29 December gives .83 and still passes. With the sound before the clicks it is .80 and with three alone .81, so the area is a little too small in all three. For 11 January the exact count needs the sound again, which we had deleted. **Until then the third condition is not shown for that date.**
- **29 December leans on one track.** Track 11 has two places and goes from 0 to 1. Without it the gain over three alone is .09. On 5 of the 9 tracks three microphones were already right each time.
- 11 January: seconds 9000 to 10500, chosen by the clock. 29 December: seconds 300 to 1800, chosen from the archive's overview text (four buoys about 600 m apart, deep water, many sperm whales, before orca calls begin). Another place in the same fjord system, about 2 km east of Haukøya.
- **The three microphones sort the clicks by themselves** (`whale3.py`): the likeliest pair of arrival differences on a 50 m grid, then 12 or more clicks heard at all three within 2 ms. For each pick we took the share of its clicks that the four buoys also gave to that whale. The median over picks is .83 on 11 January and .85 on 29 December. The fourth buoy serves only to check: both differences within 3 ms and 8 clicks the same.
- Echo weight .3, chosen on seconds 3600 to 5100 of 11 January. There: .74 alone, .72 control, .97 with echoes (88 places). The rule was shaped on it, so it is no evidence.
- **Before the real echoes were opened,** on each date: made-up untidy echoes passed 10 of 10, echoes of another whale 0 of 10, the control did not pass.

**What it cannot show.** Two dates, one fjord system, the same four buoys. 11 January is the day and place on which the rule was shaped, perhaps with some of the same whales. 113 of 162 picks and 66 of 113 had no four-buoy place and could not be checked. Five of the 12 tracks and two of the 9 have one or two places. The four-buoy place uses the arrival times of the three microphones too, but no echoes, so it flatters "three alone" and not the echoes. The rules were written on our computer, not in public.

### Check it

| What | How |
| --- | --- |
| Count again | `python3 -I experiments/echo-places/check3.py`, standard library, from [three_cases.csv](three_cases.csv) |
| **29 December from the sound, without the 28 GB file** | `python3 experiments/echo-places/recheck3.py`, numpy, scipy and h5py, seconds. It computes every place and area again from [excerpt_dec29.hdf5](excerpt_dec29.hdf5) (3.8 MB: averaged sound after and before the clicks, buoy tracks, seabed map patch) and the click times |
| Each pick: file, seconds, microphones, track, four-buoy place | [picks.csv](picks.csv), both dates |
| Click times of each pick, by three and by four buoys | [pick_clicks.csv](pick_clicks.csv), both dates, in seconds of the file |
| The original sound of 29 December | [sound_dec29.csv](sound_dec29.csv): byte range and SHA-256 for each buoy, channel and 100 s. The sum is over the compressed pieces in order of time (`pin.py`) |

The excerpt is adapted from WhaleSonic, Rychen et al., CC BY 4.0. Its SHA-256 is `923b5763565265ad948a712bff57dee78e79063df27feab8210206be0c3fb2f5`. The averaging itself (`stack` in `whale_echo.py`) can be checked only with the original sound.

## Two microphones: passed one evening, not the next

**Do not place whales with two microphones this way.** It passed on 1 January 2024 and did not pass on 11 January.

| Tracks counted equally | 1 January | 11 January |
| --- | ---: | ---: |
| 90% area with echoes, against without | .28 | **.52** (.50 or less needed) |
| 90% area holds the four-buoy place or a neighbouring square | .99 | .89 |
| Change of the log probability of that place | +1.89 | +0.72 |
| Typical miss, two microphones alone | 940 m | 1,478 m |
| Typical miss, with echoes | 109 m | 465 m |
| **Control: typical miss with the sound just before each click** | 713 m | **521 m** |
| Tracks, cases | 7, 198 | 13, 108 |
| Fixed test | passed | **not passed** |

The count for the exact square is not known for these two evenings, so read "passed" on 1 January with that tolerance.

**The control matters most.** Sound before a click cannot hold that click's echoes. On 1 January it did not help much. On 11 January it brought the place almost as close as the real echoes. So the better place is not shown there. The smaller area is (.52 against .81 for the control).

## Method for two microphones

1. Four drifting buoys about 500 to 700 m apart, places and clocks from the archive. All four give the place we check against, from arrival times (`whale_place.py`): 8 clicks or more, spread under 100 m.
2. For each pair of buoys and each 30 s: probability on a 25 m grid and 15 depths = arrival difference (2 ms, heavy tails) times echo terms (weight 6 for four seabed bounces, 1 for the surface echo) over the seabed map (`post.py`). Weights were set on seconds 0 to 600 of 1 January and never changed.
3. 1 January: seconds 600 to 1539, clicks sorted into whales with all four buoys. 11 January: seconds 3600 to 5100, chosen by the clock, and **clicks sorted by the two microphones alone**: peaks of the arrival difference, 15 or more click pairs within 2 ms (`whale2.py`).
4. A whale found by two microphones is checked if a four-buoy place has the same arrival difference within 3 ms and 8 clicks the same.
5. **Pass,** tracks equal and also without any one track: area half or less, holds the place in .80 or more, log probability rises.

The rules were written on our computer before each score. They were not public, so take our word for the order or treat both evenings as exploratory.

## What changed before the second score

Made-up, untidy echoes should usually pass. With the first count only 5 of 20 made-up studies did, because one whale at several depths was counted as up to four tracks. We joined tracks within 60 s and 200 m of each other: 16 of 20 passed, and sound before the clicks still did not. The joining was written down before any control was run. That it decides was chosen after the made-up studies and before the real echoes were opened. With the first count the result is the same: .51, not passed.

## Limits

- **1 January was not fresh.** We had already used it to ask one buoy for a distance, which failed (48 of 95 right, .44 with tracks equal, .60 needed).
- The repeat is weak. About one real effect in five would also fail it.
- Two microphones picked out a whale 378 times, 108 could be checked.
- A track is not a whale. Two evenings, one region.
- The four-buoy place shares the arrival times with the pair. It does not share the echoes.

## Looked at afterwards, on the same sound: the likely reason

These are ideas for a new test, no confirmation.

**The mirror.** Two microphones cannot tell the two sides of their line apart, unless the seabed slopes. Within 1.5 km the seabed (5 to 95%) ran from 81 to 399 m on 1 January and from 237 to 343 m on 11 January, nearly flat under the buoys. Where the mirror place was over 400 m away, the right side was chosen in 30 of 63 cases.

| 11 January, place within 200 m, tracks equal | Echoes | Sound before the clicks |
| --- | ---: | ---: |
| Of the whale | .37 | .24 |
| Of the whale or its mirror place | .67 | .39 |
| The same, only clicks that four buoys confirm | .81 | .31 |
| Three microphones, clicks sorted by four | .94 | .72 |

- Whale or mirror, echoes minus control: +.28 (95% over tracks .05 to .52), and +.50 (.24 to .74) with confirmed clicks.
- Three microphones without echoes: .80, typical miss 109 m, against 73 m with echoes (59 places, 17 tracks). The four-buoy place shares arrival times with them. Their 90% area held it only 75% of the time, so the echo weight is too high there.
- Two microphones picked 45% surely right clicks. A straight line in time and loudness raised that to 57% at most.

Programs: `ladder.py`, then `mirror.py two|confirmed|four`, `mirror_sum.py`, `three.py`, `sorter.py`.

## Count two microphones again

```sh
python3 -I experiments/echo-places/check.py
```

Standard library, no download. It uses its own code on [cases.csv](cases.csv), one row per whale, pair and half minute. `area` in km², `off` in metres, `logp` the log probability of the four-buoy place.

From the sound, with numpy, scipy and h5py, in `experiments/echo-places` and with the files in `$ECHO_DATA`:

```sh
python3 whale2_fetch.py 70239762752   # 3.2 GB of the 70 GB recording of 11 January, plus situation.hdf5 by hand
export NORWAY_FILE=$ECHO_DATA/part.hdf5 NORWAY_MID=4350
python3 whale2.py truth 3600 5100 jan11
python3 whale2.py score jan11 plant back   # made-up echoes, sound before the clicks
python3 whale2.py score jan11 fwd
python3 whale2_merge.py jan11 fwd fwd
```

From the sound, three microphones: `whale3_fetch.py 70239762752`, then with `NORWAY_FILE=$ECHO_DATA/part3.hdf5 NORWAY_MID=9750`:

```sh
python3 whale2.py truth 9000 10500 jan11b
python3 whale3.py sort jan11b
python3 whale3.py score jan11b .3 back
SEED=1 python3 whale3.py score jan11b .3 plant   # seeds 1 to 10
python3 rule3.py jan11b five
python3 whale3.py score jan11b .3 fwd
python3 rule3.py jan11b score
```

From the sound, 29 December: `whale4_fetch.py 28211313439`, then the same steps with `NORWAY_FILE=$ECHO_DATA/dec29.hdf5 NORWAY_MID=1050`, `truth 300 1800 dec29` and the name `dec29`. `strict3.py dec29` counts the exact square.

## Next

The exact count for 11 January, and three microphones in another region. Anyone may take the second.
