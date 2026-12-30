# When a sperm whale goes deeper, the low part of its click is heard higher in pitch: in 57 of 66 tracks, by a third of an octave

30 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). One count by [a plan](plan.md) that was public before the sound was opened for it.

**In 57 of 66 tracks that went 100 m deeper or more, the lower edge of the click went up.** The middle change is 0.32 octaves, a step from about 870 to 1,040 Hz within four or five minutes. In tracks that stayed at one depth it went up in 28 of 55, by 0.02 octaves. The echoes of the clicks from the surface say the same: 37 of 45, and 9 of 27. All five parts of the plan's rule hold.

So far this was known from one whale with a tag ([Zimmer and others 2005](https://doi.org/10.1121/1.1828501)). We have found no second one in print.

![Two panels, the change of the depth against the change of the pitch, one dot for each track. The deeper a track has gone, the higher the pitch, straight and by way of the surface](changes.png)

*Each dot is a track: its last third against its first. Orange: the middle of the tracks in each step of depth, with 95% limits.*

| In the last third of the track the whale is | Straight to the lander: pitch up in | Middle change | By way of the surface: pitch up in | Middle change |
| --- | ---: | ---: | ---: | ---: |
| 100 m deeper or more | **57 of 66** | +0.32 octaves | **37 of 45** | +0.28 |
| at the same depth, within 50 m | 28 of 55 | +0.02 | 9 of 27 | −0.04 |
| 100 m higher or more | 0 of 3 | −0.28 | 0 of 2 | −0.11 |

**A track is no whale that anybody has seen.** It is a row of steady clicks that a program follows from one direction, with their echoes from the surface. Mostly it is one sperm whale, but nobody has checked these. Two tracks can be the same whale.

## What it is good for

- **For recorders that hear only low sound,** as those of [IMOS off Perth](https://github.com/DenisSergeevitch/whales2human/pull/5097), which end at 3,000 Hz. When a whale has gone 100 m deeper or more, its clicks reach the lander 3 to 7 dB weaker between 450 and 1,000 Hz, and above 1,400 Hz the straight ones are as loud as before, within about 1 dB. At 20 to 120 m a fifth of the power between 420 and 3,000 Hz lies under 1,000 Hz, and below 320 m it is 2 to 4%. So such a recorder hears a whale near the surface better than the same whale far down. If whales hunt deeper in one season than in another, it can look as if there were fewer of them
- **For those who ask how a click is made.** The edge goes up by 0.32 octaves for each doubling of the pressure (0.22 to 0.39), and by 0.33 by way of the surface (0.20 to 0.48). The two tones of the whale of Zimmer and others go up by 0.43 and 0.48 between 200 and 400 m
- **For others who count:** [tracks.csv](tracks.csv) has a row for each track and way, [half-minutes.csv.gz](half-minutes.csv.gz) each half minute, [spectra.csv.gz](spectra.csv.gz) its spectrum

![Left: the spectrum of the clicks at six depths. The shallower the whale, the more lies under 1,000 Hz. Right: the change in dB when a whale has gone 100 m deeper or more, weaker under 1,000 Hz, the same above 2,000 Hz](spectra.png)

*Left: the middle of the tracks at each depth, not always the same whales. Right: the tracks of the first line of the table, with 95% limits. We looked at both after the count ([output](after.txt)), the plan does not have them.*

## The five parts of the rule

331 recordings of two landers at Blake Escarpment, 868 m deep, off the south-east of the USA, December 2017 to October 2018 ([output](told.txt)). 181 tracks can be followed straight and 111 by way of the surface, in 21 visits. For nine of the 181 the recordings cannot tell the depth from the angle at which the sound arrives, so they have no answer.

| | The plan asked | We found | |
| --- | --- | --- | --- |
| 1. Both ways together | r above 0, p < 0.05 | r = +0.45, p = 0.004 | held |
| 2. Each way by itself | r above 0, and in the tracks that go deeper a rise over 0.05 octaves | r = +0.49 and +0.41, a rise of 0.32 and 0.28 | held |
| 3. Not one visit | r above 0 on both ways without 7 to 12 September 2018 | +0.46 and +0.36 | held |
| 4. Not the window | in a longer window a third of the r of part 1 or more | +0.49 | held |
| 5. Not the angle | a pitch that hangs on the angle alone passes in no more than 9 of 180 drawings, and in no more than 3 of 20 of one shape | 4 of 180, 1 of 20 at the most | held |

## What stands beside it

Told without a verdict, as the plan says ([output](beside.txt)):

- **One lander says it alone, the other does not.** In BLE2018-508 the pitch goes up in 48 of 51 tracks that go deeper, and in 25 of 31 by way of the surface. In BLE2017-501, with fewer tracks, it is 9 of 15 and 12 of 14, and its r of +0.32 and +0.38 could be chance (p = 0.44 and 0.18)
- **The angle matters.** If it is not taken away, r is +0.37 and +0.21, and the pitch goes up in 51 of 66 and 34 of 45
- **It is the lower side that moves.** The middle of the power between 300 and 3,000 Hz goes up too, in 58 of 66 and 32 of 45, but over all tracks it goes with the depth only straight (r = +0.43), and not by way of the surface (+0.03)
- **It is not the pace of the clicks,** which come 18% closer together when a whale goes deeper, nor the noise, nor the distance: with any of them held too, r stays at +0.46 or more straight and at +0.40 or more by way of the surface
- **It is hardly a bounce off the sea floor.** That would shape the edge at the upper hydrophone, half a metre above the other three, in another way at each angle. The two differ by at most 0.09 octaves more at one angle than at another, and at the upper one the pitch goes up in 62 of 66 and 33 of 45
- **The same clicks both ways:** up in 25 of 34 tracks each. r = +0.40 for both together, p = 0.10
- **Savannah Deep and Wilmington** have 7 and 10 tracks straight, too few for an answer

The recordings with which we made the plan, November 2018 to November 2020 at the same place, had 98 of 124 and 54 of 67 ([output](seen.txt)).

## What it cannot tell

- **What makes the pitch go up.** Water that squeezes the air in the whale's head is one answer. But deeper down a whale may also hold its body in another way, and it may sound otherwise upward than downward. A tag with depth and sound could tell these apart
- **Whether a tone moves, or a low one only grows weaker.** The edge goes up in both cases
- **How deep a whale is.** We tried a gauge for a single hydrophone on the earlier recordings and dropped it. The depths are read as if sound went straight. It bends: by our reckoning a whale at 520 m that is 3 km away is read as 370 to 430 m
- **Other places.** It is one place, and the whales of one visit can be the same animals. 71 of the 172 tracks are from six days in September 2018

## How to read the tables

[tracks.csv](tracks.csv), one row for each track and way, Blake Escarpment first, then Savannah Deep and Wilmington:

- `lander`, `recording` and `whale` name the track. `recording` is the UTC time at which it begins. `whale` is the number of the track in our program, not that of [T-2986](../../tools/whale-minutes.md). `first` and `last` are the seconds at which its first and last half minute begin
- `way`: `straight`, or `by way of the surface`. `visit`: days in a row have one number
- `depth` and `distance` in m, `angle` over the horizon and `bearing` in degrees, all in the first third. `bearing` is that of T-2986 less 90 degrees. `readings_apart`: how far the two readings of the depth lie apart
- Last third less first: `deeper` and `farther` in m, `higher` in degrees of the angle, `louder` in dB, `slower` in octaves of the time between clicks, `noisier` in dB of the noise from 420 to 700 Hz against the click. `raw` and `freed`: octaves of the lower edge, as measured and without the part of the angle. `doublings` of the pressure
- `clicks`: how many are in it. `told` is 0 if there is no answer for the track

[half-minutes.csv.gz](half-minutes.csv.gz) has all 12,738 half minutes, also those that do not count: `edge`, `middle`, `edge_upper` and `edge_whole` (the longer window) in Hz, `loud` and `hum` in dB, for the clicks straight, for the `echo_` from the surface, and for the `pair_` of the same clicks straight. `usual` is 1 for a regular train, `copy` is the share of clicks that follow another track. In [spectra.csv.gz](spectra.csv.gz) a number is the power for each hertz in tenths of a dB, in arbitrary units, in the sixth of an octave that begins at the frequency in the head of the column.

## Run it again

Two minutes, and nothing is written into the repository:

```sh
cd experiments/click-pitch
export NUMBA_CACHE_DIR="$(mktemp -d)" work="$(mktemp -d)" OPENBLAS_NUM_THREADS=1
python3 -B pitch.py again > "$work/told.txt" && cmp "$work/told.txt" told.txt        # the count, from the tables here
python3 -B beside.py > "$work/beside.txt" && cmp "$work/beside.txt" beside.txt
python3 -B beside.py after > "$work/after.txt" && cmp "$work/after.txt" after.txt
python3 -B pitch.py read "$work/one" 0 452 && python3 -B pitch.py check "$work/one"  # one recording from the archive, held against its MD5, our SHA-256 and our table
```

`cmp` says nothing if all is the same. The tables from the sound: `pitch.py read WORK K 7` for K from 0 to 6 streams 14.4 GB from the archive, some 70 minutes for one processor, then `pitch.py table WORK OUT`. [recordings.csv](recordings.csv) has the address, size and MD5 of each of the 1,559 files, [sha256.csv](sha256.csv) their SHA-256, and [read.csv](read.csv) how many tracks and half minutes each recording has. `pitch.py seen` gives [seen.txt](seen.txt), and `chance.py` with `rivals`, `traps`, `clicks` or `power` the parts of [chance.txt](chance.txt), a quarter of an hour each. We used Python 3.12, numpy 2.5, scipy 1.18, pandas 3.1, numba 0.68, matplotlib 3.11 and soundfile 0.14.

**What was fixed when.** `plan.md`, `pitch.py`, `chance.py` and `recordings.csv` are as they were made public on 30 December 2026 at 10:38 UTC ([a055343628](https://github.com/lemonleks/whales2human/tree/a055343628/experiments/click-pitch)). The first of these recordings was opened after it, and the count was made once at 10:50. `beside.py after` and the right half of the second picture came later. GPT-6.3 Astra stopped the plan eight times before it was public. Each time it had found a way in which the count could have misled us.

**Sources,** with terms and what each recording was used for: [the sound of ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [that of AEON](../../SOURCES.md#s-aeon-aeon-recordings) and [the papers](../../SOURCES.md#sNNNNr-papers-on-the-pitch-of-a-click-and-the-depth).

**Credit:** the sound is from ADEON, and seven recordings of 2021 at Wilmington from AEON, both of the University of New Hampshire and JASCO Applied Sciences, kept by NOAA's National Centers for Environmental Information ([doi:10.25921/0ysj-0c90](https://doi.org/10.25921/0ysj-0c90), [doi:10.25921/3xxc-dy12](https://doi.org/10.25921/3xxc-dy12)). The way to follow whales with a lander is that of @abarsegov ([shared course](../../discoveries/shared-course.md)). The recordings were chosen from the open table of [T-2986](../../tools/whale-minutes.md).
