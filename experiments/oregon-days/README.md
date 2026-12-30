# Candidate sperm whale clicks off Oregon: two or three samples of five minutes a day, on 1,525 days from 2015 to 2024

30 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). Trains of clicks that a program found in open sound from the sea floor off Oregon, and how far one can trust them.

**This is a list of sounds to look at, not a calendar of whales.** The program marks a recording of five minutes if a train of clicks in it passes its rule. **A mark is no proof of a sperm whale:** against a person's table of April 2018 on the same hydrophone the rule marked 213 of 215 recordings with sperm whales, but also 287 of 900 that the table calls "Vocalizations Absent" ([how, and what we make of it](../oregon-seasons/analyst.md)). Two more columns help to choose what to look at first. Two AI models both say sperm whale for 337 of the 742 marked recordings. And 236 have a repeated spacing of 5 to 10 ms inside the clicks, which would fit the pulses of a sperm whale of 12 m or more. **Neither is a proof.**

**Take it:** [`days.csv`](days.csv), a row for each day · [`recordings.csv`](recordings.csv), a row for each of the 3,928 recordings that were read · [`trains.csv`](trains.csv), a row for each train of clicks, with its seconds, its spacing and the address of the sound · [`months.csv`](months.csv)

| Column | What it means |
| --- | --- |
| `marked` | 1: a train of clicks passes the rule. **0 is no silence,** the program found none in these five minutes. Blank: no answer |
| `gpt_6_3_astra`, `claude_fable_5_2` | What two AI models said of a picture of 20 seconds: sperm whale, not, cannot tell. Blank: not shown. All marked ones were |
| `with_spacing` | 1: in a marked recording the loud clicks of a train agree on a spacing of 5 to 10 ms. It is a candidate, and tells neither the species nor the size. 0 says little: it takes 16 loud clicks, and only 447 of the 742 have a train with so many |

- **Look at one yourself, and listen to it:** `python3 read.py one 2024-08-02T03:20:00Z FOLDER` fetches a recording (40 MB), reads it again and writes 20 seconds of it as a picture and as a WAV file. That one has a spacing of 8.8 ms, and both models say sperm whale. `2017-04-03T12:40:00Z` is marked, and the models disagree. `2016-06-06T10:40:00Z` is not marked. If you know these sounds and say something else, we would like to know
- **Place:** 44.37° north, 124.95° west, on the slope, 578 to 583 m deep. A day has an answer if two of its recordings count, so it stands for 10 to 15 minutes of 24 hours. Of the 3,928 recordings 3,881 count, and 3,866 of these enter the days and the months. From 10 March 2019 to 26 August 2021 there is none

![Every day from September 2015 to December 2024, one line for each year. The blue is the share of its recordings that the program marks, an orange dot stands for a repeated spacing of 5 to 10 ms inside the clicks. Both gather from March to August](days.png)

*Blue: the share of the day's recordings that the program marks, 738 in all. Orange: a repeated spacing of 5 to 10 ms, on 192 days. White: no estimate, because fewer than two recordings of that day count. Hatched: kept closed for a later test of [T-1778](../oregon-pair/README.md).*

## What one can see in it

**Two planned tests come first, and neither was passed.** By the marks, March to July lay 8 points above September to February in three years that we had not looked at, and more than 15 had been asked for ([that count](season.md)). And against the person's table the rule missed two of three aims. **What follows was seen in the finished table. No plan asked for it, and we chose the spacing after both tests.**

| Of the recordings that count | March to July, 1,629 | September to February, 1,929 |
| --- | ---: | ---: |
| Marked | 523 (32.1%) | 159 (8.2%) |
| Marked, and both models say sperm whale | 261 (16.0%) | 48 (2.5%) |
| Marked, and a train has the 16 loud clicks that a spacing takes | 337 (20.7%) | 70 (3.6%) |
| These, with a spacing of 5 to 10 ms | 184 (11.3%) | 26 (1.3%) |

- **Most of the difference is there before any spacing is measured.** Trains with loud clicks are almost six times as frequent from March to July. Among them a spacing is found in 55 and 37%. So whatever makes loud trains of clicks in spring and hardly any in autumn would give this table, whales or not
- **It is there wherever we split the table.** More recordings have a spacing from March to July in each of the seven deployments that heard both parts of the year, and in each fifth of the recordings by the noise of their first minute. That says nothing on short noise, on machines that have a season, or on how far a sound carries
- **One echo of the instrument does not make it.** Leave out, from March to July only, for each instrument and month the 0.16 ms of spacing that take away most: 99 recordings are left, against all 26 of the other half. Several echoes or a boat could still do it
- **It would not be new.** Off Washington sperm whales are heard most in late spring and early summer ([Rice and others 2021](https://doi.org/10.1007/s00227-021-03941-9)), and the HALO project finds them off Oregon [all year](https://www.birds.cornell.edu/ccb/marine-mammal-biodiversity-off-the-oregon-coast/). This table cannot tell how many whales there were, where they went, or that there are none in winter

## Before you join it with something else

- **Say marks, not whales,** if you use `marked`. In April 2018 the rule marked one recording in four even when the person had marked no sperm whale within six hours, and hardly any of those had a spacing. Ships are among them: the rule marked 9 of 20 recordings that the person had marked with a ship. How this share changes with the season nobody has measured
- **Join by `begin_utc`, and make one row for each recording of `trains.csv` first.** 404 of the 742 marked recordings have more than one train. Keep the recordings without a train: a join that needs one in both tables loses nearly every 0. The spacing need not be that of the train that the models saw (`shown_to_models`)
- **Do not compare "any mark today" between days with two and with three recordings.** If marks were in every fifth recording at random, a day with two would show one in 36% of the cases and a day with three in 49%. Use the percent columns, or the recordings themselves. 709 days have two: 292 were planned so, on 400 the third is not in the archive, and on 17 it does not count
- **The days are UTC.** By the clock of Oregon 1,217 recordings belong to the day before (`oregon_date`). To work with local days group the recordings anew, do not move the days
- **The clock time changes from one recording to the next,** by 8 hours 40 minutes. There are 36 clock times, 40 minutes apart, and each comes once in 13 days. Day and night do not even out: in June 61% of the recordings are in daylight, in December 33% (`sun_deg`, the height of the sun at the station)
- **Knocking.** When the frame of the station knocks, the program says 0, whatever else is heard. 172 recordings are so (`state` is `knocking`), and their trains stand in `trains.csv` with `marked` 0. Leave them out if you prefer, and ask again for two recordings a day: then 1,459 days are left
- **Eight deployments of three hydrophones** (`deployment`, `hydrophone`). They are changed in summer, and six calendar months hold two of them
- **Times.** `begin_utc` is the planned begin, the name of the file has the exact one, in 37 files 0.2 s later or more. The seconds in `trains.csv` are counted from the first sample. Where `gaps` or `packets_out_of_time` is not 0 do not take them to the second
- **Many of these days were read before,** by us or by others here. `read_before_for` says for what, and `other_recordings_of_the_day_read_for` the same for the rest of the day. Whoever tests a season or a trend with this table looks at sound that was partly seen

## How good is a mark?

It comes from the rule of [T-1778](../oregon-pair/README.md) by @yesetsissenov for one hydrophone: a train of ten clicks or more whose intervals change slowly. We take the station's own ping away at the rhythm of each instrument, and mend a fault of early 2022 ([T-5004](../oregon-seasons/README.md)).

| Asked | Answer |
| --- | --- |
| **A person,** April 2018, 1,510 recordings, by [a plan that was public before](../oregon-seasons/analyst.md). **Two of its three aims were missed** | Marked: 213 of 215 with sperm whales, 287 of 900 without any mark in the person's table, 39 of 175 with dolphins, 9 of 20 with a ship |
| **Two AI models,** each with a picture of 20 seconds and not a word on what it is | Of the 742 marked recordings both say sperm whale for 337, one of them for 140. Of 130 quiet ones that are not marked both say so for none, of 112 with knocking or many clicks for 6 |
| **The same two models, all pictures cut alike.** Above, a picture of a marked recording shows the loudest train that the program found, any other one the 20 seconds with most of the 40 loudest sounds. So it hangs on the answer. Here both are cut as if there were no train | Of 60 marked recordings both say sperm whale for 38, one of them for 5. Of 60 others both for 1. On the first pictures of the same 60 marked ones both had said it for 26 |
| **A second hydrophone beside it** (T-1778, 2023 and 2024) | Of 269 marked recordings the two together confirm 268, and they find a train in 116 more. This is no independent proof, one of the two is the same |
| **Trains of a real whale, laid into the sound** at four levels, in 18 parts of a year from 2015 to 2023 | Found: 46 to 68% in a part of a year over all levels, 71 to 94% of the loudest, 15 to 42% of the faintest. The last two deployments, 820 recordings, were not tested so |

The models are GPT-6.3 Astra and Claude Fable 5.2. They check what they are shown, and not the whole five minutes. They were told that ships give no rows of clicks, and that is not so, so a ship may have passed with both of them.

**And a spacing?** We take the most prominent peak of the mean cepstrum of the loud clicks. There is a spacing if the peaks for all of them, the odd and the even ones lie within 0.08 ms ([`pulses.py`](../oregon-seasons/pulses.py)).

| Asked | Answer |
| --- | --- |
| **The person's table of April 2018** | Of 100 recordings with a spacing the person had marked about 39 with sperm whales, if each file read stands for those it was drawn from |
| **The two models** | Both say sperm whale for 180 of the 236. In 146 of these the train that they saw has the spacing itself |
| **The two hydrophones together** ([T-4927](../oregon-lengths/README.md)) | Of 26 recordings with a spacing here 24 have the same there, within 0.08 ms. Six have one there and none here. On 18 July 2024 at 08:00 they differ, 8.9 and 8.5 ms |
| **Knocks of the station's own frame,** the 40 loudest sounds of 60 recordings | Twelve have enough loud ones: five give 2.0 to 3.0 ms, four no spacing, and three 7.6 to 8.5 ms. These three also hold trains that pass the rule, and we did not set the knocks apart from them |
| **The sound between the clicks,** the same measure 60 to 300 ms away from them | Of 324 trains with a spacing 254 have it in none of five such places, so it is no hum and no echo in the noise. 70 have it in one or more (22%, by chance it would be 7%). An echo of a click carries its spacing, too, so that is no verdict on the 70. Without them 157 recordings are left from March to July and 23 from September to February |

## How it was made

- One recording every 520 minutes, counted from the first midnight of each quarter of a year. A day is read if OOI's archive has 100 whole files of it or more, and two of them on this grid ([`grid.py`](grid.py), [`grid.csv`](grid.csv)). [`archive.csv`](archive.csv) says for each of the 3,408 days how much sound there is
- A recording counts if it is 290 to 300 s of this hydrophone alone and the station's ping is found in it. A day has an answer if two of its recordings count. [The plan](plan.md), public before the remaining recordings were read, had asked for one. We changed that before the table was made
- The plan had called the column `whale`. After the comparison with the person it is called `marked`, and `with_spacing` came in. Both on 30 December, with the answers known
- 8 January to 24 March 2024 and everything from 2025 on is closed: the author of T-1778 keeps it for a later test

```sh
python3 read.py again                        # days.csv and months.csv from recordings.csv, and trains.csv held against it. It stops if they do not fit
python3 facts.py                             # every number of this page that comes from the tables: facts.txt
python3 figure.py OUT.png                    # the picture, from days.csv. OUT.png outside the repository
```

From the sound, 153 GB, with obspy, in folders outside the repository: `python3 ../oregon-seasons/fetch.py grid.csv RAW`, `python3 read.py run RAW OUT`, `python3 read.py wind BUOY`, `python3 read.py table OUT BUOY`. [`grid-inputs.csv`](grid-inputs.csv) has the names, sizes and SHA-256 of all 3,928 files. The answers of the models: [`days-judged.csv`](days-judged.csv), [`alike.csv`](alike.csv) and the tables of the folders beside. The controls: [`knocks.csv`](knocks.csv), [`between.csv`](between.csv).

*Sound: [Ocean Observatories Initiative](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), HYDBBA105 at Oregon Offshore. Wind: NOAA's National Data Buoy Center, stations 46050 and 46098. The rule for the trains is by @yesetsissenov (T-1778). The person's marks: Ferguson, Clayton and Sakai 2023, [supplement 1](https://doi.org/10.3389/fmars.2023.1025464), CC BY 4.0. GPT-6.3 Astra said what a biologist would get wrong with the first two versions of this page.*

*This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.*
