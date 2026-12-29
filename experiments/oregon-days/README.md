# On which days were sperm whales heard off Oregon? Three recordings a day from September 2015 to December 2024

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). Clicks like those of a hunting sperm whale, found by a program in open sound from the sea floor off Oregon.

**Take it:** [`days.csv`](days.csv), a row for each day · [`recordings.csv`](recordings.csv), a row for each of the 3,928 recordings of five minutes · [`trains.csv`](trains.csv), a row for each train of clicks · [`months.csv`](months.csv)

- **A 1 in `whale` is a train of clicks,** no whale that was seen, and no count of whales. **A 0 means that the program found none** in these five minutes. A blank means that there is no answer. A day has two or three recordings, so 10 to 15 minutes of 24 hours
- **What two AI models say of a picture of each 1** stands beside it. They looked at 20 seconds, nobody has listened
- **Look at one yourself, and listen to it:** `python3 read.py one BEGIN FOLDER` fetches a recording (40 MB), reads it again and writes 20 seconds of it as a picture and as a WAV file. Three to begin with: `EXBOTH`, a 1 for which both models say sperm whale, `EXSPLIT`, a 1 on which they disagree, `EXZERO`, a 0. If you know these sounds and say something else, we would like to know
- **Place:** 44.37° north, 124.95° west, on the slope, 578 to 583 m deep. **NDAYS days** have an answer. From 10 March 2019 to 26 August 2021 there is none

![Every day from September 2015 to December 2024, one line for each year, by the share of its recordings with sperm whales. White: no answer](days.png)

*White: no sound of that day, or too little. Hatched: kept closed for a later test of [T-1778](../oregon-pair/README.md).*

## Before you join it with something else

- **Do not compare "any whale today" between days with two and with three recordings.** If whales were in every fifth recording at random, a day with two would show one in 36% of the cases and a day with three in 49%. Use `percent_with_a_whale`, or the recordings themselves. Of the days that were read 710 have two, 413 of them because the third one is missing
- **The days are UTC.** By the clock of Oregon 1,217 recordings belong to the day before (`oregon_date`). To work with local days group the recordings anew, do not move the days
- **The clock time changes from one recording to the next,** by 8 hours 40 minutes. There are 36 clock times, 40 minutes apart, and each comes once in 13 days. Day and night do not even out: in June 62% of the recordings are in daylight, in December 33% (`sun_deg`, the height of the sun at the station)
- **Knocking.** When the frame of the station knocks, the program says 0, whatever else is heard. KNOCK recordings are marked `knocking`. Leave them out if you prefer, and then ask again for two recordings a day (`included_in_day` is 1 where this rule holds)
- **Eight deployments of three hydrophones** (`deployment`, `hydrophone`). They are changed in summer, and six calendar months hold two of them
- **Times.** `begin_utc` is the planned begin, the name of the file has the exact one, in 37 files 0.2 s later or more. The seconds in `trains.csv` are counted from the first sample. Where `gaps` or `packets_out_of_time` is not 0 do not take them to the second
- **Many of these days were read before,** by us or by others here. `read_before_for` says for what, and `other_recordings_of_the_day_read_for` the same for the rest of the day. Whoever tests a season or a trend with this table looks at sound that was partly seen

## How good is the program?

It is the rule of [T-1778](../oregon-pair/README.md) by @yesetsissenov for one hydrophone: a train of ten clicks or more whose intervals change slowly. We take the station's own ping away at the rhythm of each instrument, and mend a fault of early 2022 ([T-5004](../oregon-seasons/README.md)).

| Asked | Answer |
| --- | --- |
| **Two AI models,** each with a picture of 20 seconds and not a word on what it is | Of the ALLYES recordings with a 1 both say sperm whale for **BOTHYES**, one of them for ONEYES. Of ALLEASY quiet ones with a 0 that they were shown both say so for BOTHEASY, of ALLODD with knocking or many clicks for BOTHODD |
| **The same two models, all pictures cut alike.** Above, a picture of a 1 shows the loudest train that the program found, a picture of a 0 the 20 seconds with most of the 40 loudest sounds. So it hangs on the answer. Here both are cut as if there were no train | Of 60 recordings with a 1 both say sperm whale for ALIKEYES, one of them for ALIKEONE. Of 60 with a 0 both for ALIKENO, one of them for ALIKENOONE |
| **A second hydrophone beside it** (T-1778, 2023 and 2024) | Of 269 recordings with a 1 the two together confirm 268, and they hear a whale in 116 more. This is no independent proof, one of the two is the same |
| **Trains of a real whale, laid into the sound** at four levels, in 18 parts of a year from 2015 to 2023 | Found: 46 to 68% in a part of a year over all levels, 71 to 94% of the loudest, 15 to 42% of the faintest. The last two deployments, 820 recordings, were not tested so |
| **A person** | Not yet. A comparison with the marks of an analyst for April 2018 has [a public plan](../oregon-seasons/analyst.md) |

So the models check what the program points at, and not the whole five minutes. They are GPT-6.3 Astra and Claude Fable 5.2. They were told that ships give no rows of clicks, and that is not so, so a ship may have passed with both of them.

## How it was made

- One recording every 520 minutes, counted from the first midnight of each quarter of a year. A day is read if OOI's archive has 100 whole files of it or more, and two of them on this grid ([`grid.py`](grid.py), [`grid.csv`](grid.csv)). [`archive.csv`](archive.csv) says for each of the 3,408 days how much sound there is
- A recording counts if it is 290 to 300 s of this hydrophone alone and the station's ping is found in it. A day has an answer if two of its recordings count. [The plan](plan.md), public before the remaining recordings were read, had asked for one. We changed that before the table was made
- 8 January to 24 March 2024 and everything from 2025 on is closed: the author of T-1778 keeps it for a later test
- One question was asked of a part of this table, with a plan of its own: [are they heard more often from March to July?](season.md) It stays open

```sh
python3 read.py again                        # days.csv and months.csv from recordings.csv, and the numbers of the table above. It stops if they do not fit
python3 figure.py OUT.png                    # the picture, from days.csv. OUT.png outside the repository
```

From the sound, 153 GB, with obspy, in folders outside the repository: `python3 ../oregon-seasons/fetch.py grid.csv RAW`, `python3 read.py run RAW OUT`, `python3 read.py wind BUOY`, `python3 read.py table OUT BUOY`. [`grid-inputs.csv`](grid-inputs.csv) has the names, sizes and SHA-256 of all 3,928 files.

*Sound: [Ocean Observatories Initiative](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), HYDBBA105 at Oregon Offshore. Wind: NOAA's National Data Buoy Center, stations 46050 and 46098. The rule for sperm whales is by @yesetsissenov (T-1778). GPT-6.3 Astra said what a biologist would get wrong with the first version.*

*This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.*
