# Do echoes help two microphones place a sperm whale? One evening yes, the next no

Owner: @crimeacs, with Claude Code. Sound: [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic), Rychen et al., ETH Zurich, CC BY 4.0. A tool study: it says nothing about calls or listeners.

**Do not use this method to place whales yet.** It passed a fixed test on 1 January 2024 and did not pass its repeat on 11 January 2024.

Two microphones know only which of them heard a click first, and by how much. That leaves a long streak of possible places. We asked whether the echoes from the surface and the seabed, over a known seabed map, narrow it down.

| Tracks counted equally | 1 January | 11 January |
| --- | ---: | ---: |
| 90% area with echoes, against without | .28 | **.52** (.50 or less needed) |
| 90% area holds the four-buoy place | .99 | .89 |
| Change of the log probability of that place | +1.89 | +0.72 |
| Typical miss, two microphones alone | 940 m | 1,478 m |
| Typical miss, with echoes | 109 m | 465 m |
| **Control: typical miss with the sound just before each click** | 713 m | **521 m** |
| Tracks, cases | 7, 198 | 13, 108 |
| Fixed test | passed | **not passed** |

**The control matters most.** Sound before a click cannot hold that click's echoes. On 1 January it did not help much. On 11 January it brought the place almost as close as the real echoes. So the better place is not shown there. The smaller area is (.52 against .81 for the control).

## Method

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

## Count it again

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

## Next

Three microphones with a lower echo weight, set on this sound, then one locked test on sound not opened yet, against three microphones without echoes and against the sound before the clicks. A better click sorter for two microphones is open to anyone.
