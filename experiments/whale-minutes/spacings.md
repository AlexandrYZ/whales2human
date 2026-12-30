# At the entrance of the Gulf of Maine the short pulse spacings in the whale tables are nearly all misread

30 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). A fault in our own tables ([T-2986](../../tools/whale-minutes.md)), what hangs on it, and a table to do better.

**Known before:** @abarsegov wrote on 23 December in [the program](../who/who.py) of [T-2310](../../discoveries/own-pace.md) that below 4.3 ms "single peaks do not repeat from one recording to the next", and left them out. We did not carry this over to the tables.

The column `pulses` is the time between the pulses inside a click. It grows with the length of a whale, 3.3 ms is a whale of some 9.6 m. At the recorders `2022`, `2023` and `2024` 571 of 3,647 spacings are under 3.3 ms. **They come back no more often than chance:**

| Entrance of the Gulf of Maine | Under 3.3 ms | 4.3 ms or more |
| --- | ---: | ---: |
| Of the whales in other recordings within 3 hours, so many have the same spacing | 2.3% (0.9 to 3.5) | 20.4% (17.5 to 25.2) |
| 5 and 7 days earlier and later, that is chance | 2.1% (1.5 to 3.3) | 8.1% (7.0 to 9.4) |
| A track goes on alone in the same direction in the next recording, and has the same spacing there | 4 of 94, by chance 2 | 242 of 522, by chance 31 |

*The same: within 0.1 ms, as in T-2310. In brackets 95% limits, from drawing whole visits again, days in a row with whales. Both tracks of a pair are asked in turn ([output](spacings.txt)).*

- **The next track is a large whale.** After a spacing under 3.3 ms the next one is 4.3 ms or more in 65 of the 94, and 5.9 ms in the middle
- **The right spacing is often there, as a second peak.** The program takes the tallest peak from 1.9 ms on. If for these 94 the tallest from 4.3 ms on is taken, 87 have one, and 23 agree with the next recording, 4 by chance. On 20 July 2023 a track has 7.57 ms at 00:21 UTC, 2.11 at 00:41 and 7.54 at 01:01. Its second peak at 00:41 lies at 7.52
- **Some short ones may be right.** A small whale that passes by does not come back either. But then the next track in its direction would rarely be a large one
- **Why there are such peaks we do not know.** A second way of the sound, off the surface or the sea floor, is one answer

## What hangs on it

- **Most fast whales at the entrance are large after all.** Whales that click every 0.6 s or faster are often taken for females and young. For [T-4256](../../theories/current/pace-of-males.md) we had drawn one whale a day by lot. 14 of the 24 fast ones were 12 m or longer, 58%, too few to tell. But eight of the ten others have a spacing under 4.3 ms. **Without these eight it is 14 of 16, 88% (69 to 100).** This was counted after the fact. Each of the eight has a peak at 5.7 to 7.9 ms, which would be 12.9 m or more. That alone proves nothing, as nearly every curve has a tallest peak somewhere there
- **[#5128](https://github.com/DenisSergeevitch/whales2human/pull/5128) stays a failed forecast.** @khakhulin picks other whales by their spacing, and in the Gulf this makes the forecast worse, by 9.0 in his measure. We ran his program with five other choices there: spacings under 3.3 ms left out, those under 4.3 ms left out, `by_2310` alone, `by_2310` or else the table from 4.3 ms on, and the tallest peak from 4.3 ms on. It gets worse by 9.2 to 17.1, and all 95% limits stay below zero
- **[T-4429](../own-other-adeon/plan.md) had to leave out a check,** whether one whale shows the spacing of the other, because the tables had one peak only. Now all peaks are there
- **The marks of the days:** 16 of 417 days marked `sperm` at the entrance have this mark only with the short spacings. We did not change `days.csv`

## What to do

1. **At `2022`, `2023` and `2024` leave out spacings under 4.3 ms.** From 3.3 to 4.3 ms 12.5% come back (4.3 to 16.8), so some of these are right
2. **To know a large whale again take `by_2310`** in [peaks.csv.gz](peaks.csv.gz). It is the rule of T-2310: the tallest peak from 4.3 to 9 ms, 12 times the scatter or more and at least twice the next one. 2,411 whales at the entrance have it. When both tracks of a pair have it, their tallest peaks agree in 115 of 183, when one has it in 89 of 243, when none has it in 50 of 202
3. **Elsewhere keep the short ones.** At Blake Escarpment they are the rule. A single hydrophone at 512 kHz ([T-2222](../../theories/current/adeon-wideband-ipi.md), @rskvazh) heard one before and after 12 recordings, and in 8 of these the tables have a whale with it
4. **At Blake Escarpment look twice at spacings of 5 ms or more.** 73 of 180 do not come back within 3 hours. These whales click every 0.56 s in the middle, as the small ones there do, and not every 0.82 s as those that come back

```python
import pandas as pd
peaks = pd.read_csv("experiments/whale-minutes/peaks.csv.gz", dtype={"recorder": str, "recording": str})
whales = whales.merge(peaks[["recorder", "recording", "whale", "by_2310", "peaks"]], how="left", on=["recorder", "recording", "whale"], validate="one_to_one")
whales.loc[whales.recorder.isin(["2022", "2023", "2024"]) & (whales.pulses < 4.3), "pulses"] = None   # `whales` as in "Use it" of tools/whale-minutes.md
```

## The table

[peaks.csv.gz](peaks.csv.gz) has a row for each of 12,574 whales at the 19 recorders with 16,000 samples a second, also for those without a spacing in `whales`. The other 373 have fewer than 60 clicks, or not nearly those that we had followed while we listened. `clicks` is how many the whale has, and 44 whales have no peak. `peaks` holds all peaks of its mean cepstrum from 1.9 to 9.3 ms, the tallest first, as `7.522/18.3/4/2`: the spacing in ms, the height over the scatter, at how many of the four hydrophones it is there within 0.12 ms, and in how many of the two halves of the clicks within 0.08 ms. Peaks under three times the scatter are left out. The spacing in `whales` is one of them for all 7,452 whales that have one.

**What it does not say:** which peak is the length of the head. Two whales of one size have the same spacing, so it is no name. [entrance-lot.csv](entrance-lot.csv) has the 150 whales of the draw of T-4256.

## Run it again

In this folder, with numpy and pandas, in five seconds:

```sh
python3 -B spacings.py tell | cmp - spacings.txt && echo "the same as here"
```

`spacings.py peaks` makes the table from what [listen.py](listen.py) kept, 2 GB that are not here. GPT-6.3 Astra found that the fault was known, stopped a first version that promised a corrected size for each whale, and counted the 94 tracks and the table above with a program of its own. No person has checked it.

**Credit:** the sound is from [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and [AEON](../../SOURCES.md#s-aeon-aeon-recordings), both of the University of New Hampshire and JASCO Applied Sciences, kept by NOAA NCEI. The way to read the spacing and the rule are those of @abarsegov.
