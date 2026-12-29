# On which days were sperm whales heard off Oregon? A table of NDAYS days from September 2015 to December 2024

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). [The plan](plan.md) was public before the recordings were read. A table for others to use. One question was asked of a part of it, with a plan of its own: [are they heard more often from March to July?](season.md) By that plan it stays open.

**A hydrophone on the slope off Oregon (44.37° north, 124.95° west, 581 m deep) has recorded since 2015, and its sound is open. But whoever wants to know on which days sperm whales are heard there had to go through tens of thousands of files first. This table saves that:** for each day two or three recordings of five minutes, whether a program hears sperm whales in each, and what two AI models say of a picture of it.

![Every day from September 2015 to December 2024, one line for each year, by the share of its recordings with sperm whales. White: no answer](days.png)

*White: the archive has no sound or too little of that day. Hatched: kept closed for a later test of [T-1778](../oregon-pair/README.md).*

## Take it

| File | One row for | What is in it |
| --- | --- | --- |
| [`days.csv`](days.csv) | each day, UTC | how many recordings were read, how many count, how many have sperm whales, in how many both AI models agree, and why a day has no answer |
| [`recordings.csv`](recordings.csv) | each of the 3,928 recordings | its begin in UTC, the date in Oregon and the height of the sun, whale or not, what each of the two models says, number, length and loudness of the trains of clicks, noise, wind at two buoys, what is wrong with it, its name and SHA-256 |
| [`months.csv`](months.csv) | each month | the same by month, with three shares that are not the same: of all recordings, of a day's recordings and then the mean of the days, and of the days with a whale in any recording |

**Before you join it with something else:**
- **A "yes" is a row of clicks like those of a hunting sperm whale,** found by a program. Nobody saw the whale, and it is no count of whales
- **A "no" is no silence and no absence.** Five minutes two or three times a day miss most of a day. Faint whales are missed too, and so are whales that do not click
- **The days are UTC.** 1,217 of the recordings fall on the day before by the clock in Oregon. `oregon_date` has it
- **The hour changes from day to day.** One recording every 520 minutes, counted from the first midnight of each quarter of a year. So the hours of the day even out within two weeks, and all begin at a full hour or 20 or 40 minutes after it. Day and night do not even out: in June 62% of the recordings are in daylight, in December 33%. `sun_deg` is the height of the sun above the horizon at the station, below 0 it is down
- **Knocking.** When the frame of the station knocks, the program says "no whale", whatever else is heard. These recordings are marked `knocking`, KNOCK of them. Leave them out if you prefer
- **Eight deployments, three hydrophones.** They are changed in summer, `deployment` says which one it was. The clicks that we laid in are found about as often in all that we tested ([test](../oregon-seasons/README.md#can-we-trust-it), [three more years](season.md#what-came-out))
- **Times inside a recording.** In some files, all from SPAN, every packet carries the time of the first one (`packets_out_of_time`). The sound runs on, but do not take the times inside such a file to the second without a check of your own
- **We have looked at many of these days before.** `read_before_for` and `other_recordings_of_the_day_read_for` say for what. Whoever tests a season or a trend with this table looks at data that were partly seen. For a new test there are the closed days and all other minutes of the open ones

## How good is the program?

It is the rule of [T-1778](../oregon-pair/README.md) by @yesetsissenov for one hydrophone: a train of ten clicks or more whose intervals change slowly, as those of a hunting whale do. We take the station's own ping away at the rhythm of each instrument, and mend a fault of early 2022 ([T-5004](../oregon-seasons/README.md)).

| Asked | Answer |
| --- | --- |
| **A second hydrophone beside it** (T-1778, 2023 and 2024) | Of 269 recordings in which this one alone hears a whale, both together hear it in 268. It finds 58 to 59% of the whale-minutes that were laid in, both together 92 to 93% |
| **Two AI models, a picture of 20 seconds, without a word on what it is** | "Yes" of the program: both say sperm whale in BOTHYES of ALLYES, one of them in ONEYES. "No" of the program: both in BOTHNO of ALLNO, one in ONENO |
| **Eight trains of a whale laid into other recordings at four levels** (18 seasons from 2015 to 2023) | 46 to 68% found in a season over all levels, 71 to 94% of the loudest |
| **A person** | Nobody has listened for this table. A comparison with [the marks that an analyst made for April 2018](../oregon-seasons/analyst.md) has a public plan |

**So take `whale` for every row of clicks that may be one, and the two columns of the models if you want the clear ones only.** The two models are GPT-6.3 Astra and Claude Fable 5.2. They were told that ships give no rows of clicks, and that is not so, so a ship may stand among the clear ones too.

## How it was made

- One recording of five minutes every 520 minutes, on each day for which OOI's archive has 100 whole files or more and two of them on this grid ([`grid.py`](grid.py), [`grid.csv`](grid.csv)). [`archive.csv`](archive.csv) says for each of the 3,408 days how much sound there is
- 8 January to 24 March 2024 and everything from 2025 on is closed: the author of T-1778 keeps it for a later test
- A recording counts if it is 290 to 300 s of this hydrophone alone and the station's ping is found in it. A day has an answer if two of its recordings count. The plan had asked for one. We changed that before the table was made, to go with the counts of the seasons

```sh
python3 figure.py OUT.png                    # the picture, from days.csv. OUT.png outside the repository
```

From the sound, 153 GB, with obspy: `python3 ../oregon-seasons/fetch.py grid.csv RAW`, `python3 read.py run RAW OUT`, `python3 read.py table OUT BUOY`. [`grid-inputs.csv`](grid-inputs.csv) has the names, sizes and SHA-256 of all 3,928 files.

*Sound: [Ocean Observatories Initiative](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), HYDBBA105 at Oregon Offshore. Wind: NOAA's National Data Buoy Center, stations 46050 and 46098. The rule for sperm whales is by @yesetsissenov (T-1778).*

*This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.*
