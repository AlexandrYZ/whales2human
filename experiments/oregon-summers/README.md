# In three of five summers clicks off Oregon fit large male sperm whales. In the two others hardly a whale was heard

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). [The plan](plan.md) was public before any click of these summers was measured. Counted once.

**Do large males use the slope off Oregon every summer?** In July and August 2024 we had measured [clicks that fit whales of 15 to 17 m](../oregon-lengths/README.md) there on 25 days. Females reach at most 12 m, so these were males. We asked the same of five other summers, in four weeks of each.

**In 2017, 2022 and 2023 it was so again, on seven to nine days each. In 2016 and 2018 sperm whales were heard on one and on two days only.** The plan asked for four of the five summers. **So by the plan the answer stays open.**

![The days of five summers, 5 to 18 July and 2 to 15 August. In 2017 sperm whales on every day of July that has sound, large ones on nine, and none in August. In 2022 whales on 18 days, large ones on seven. In 2023 whales on ten days, large ones on seven. In 2016 one day with whales, a large one. In 2018 two days with whales, none measured as large](summers.png)

## What came out

| Summer | Days with sound | Days with sperm whales | Days with a train clear enough to measure | Days with clicks that fit a large male | Their length, one train a day, middle and range |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2016 | 21 | 1 | 1 | **1** | 15.6 m |
| 2017 | 20 | 13 | 12 | **9** | 16.5 m (15.1 to 17.0) |
| 2018 | 24 | 2 | 1 | **0** | |
| 2022 | 22 | 18 | 18 | **7** | 16.2 m (14.8 to 16.6) |
| 2023 | 22 | 10 | 9 | **7** | 16.2 m (14.9 to 17.0) |

*A day has sperm whales if [the rule of T-1778](../oregon-pair/README.md) hears them in one of the recordings that we read on it. "Large" means a time of 7 to 10 ms from pulse to pulse, that is 14.5 to 18.3 m. So the range of the lengths is partly our own choice. An estimate can be a metre off.*

- **A summer counts** if large whales are measured on four days or more, and if two days three days apart are left, whichever 0.16 ms we leave out for each instrument. That guards against an echo of the station, which would always give the same time. 2017, 2022 and 2023 pass, 2016 and 2018 do not
- **With the recordings of the fixed grid alone** the same three summers count. (On days with a whale and no large one yet we had read up to three more recordings for each on the grid, as planned. 474 recordings in all, 273 of them on the grid)
- **Without the times near 8.28 ms,** three times a distance in the station's own ping, the same three count too

## What a biologist can take from it

- **Large males are no single event of 2024 here.** Their clicks were measured in each summer in which whales were heard on more than two days: 2017, 2022, 2023 and 2024. We saw it in this form after the count
- **They are not there on every day of a summer.** Whales come in runs of days: on all 13 days with sound from 6 to 18 July 2017, and on none of seven days in August of that year. Whoever goes out for them should listen first
- **Small whales may well be among them.** This rule finds large ones only, and misses more than half of these

## What it does not tell

- **That large males were missing in 2016 and 2018.** We looked at 45 days of these two summers, on most of them at two or three recordings of five minutes
- **Whether the same males come back,** or how many there were. Two males can have the same length, and days beside each other can be one visit
- **What they do there**
- One hydrophone, 581 m deep. A large whale is heard from farther away than a small one

## Can we trust it?

**The rule was fixed before.** It takes a train of clicks as large only if all its clicks, every other one, the rest, the first half and the second half give the same time from pulse to pulse, within 0.08 ms. In 2023 and 2024, with a second hydrophone beside it, 58 of the 62 trains that it calls large were large with both. It called none of 30 whales of 10 m or less large, and none of 32 others of 8 to 14 m, all laid into sound of this station. 20 and 21 of these had a train clear enough to be measured ([all of it](plan.md#what-is-a-large-whale-here)).

**The trains are the program's.** No person has listened to them, and no reviewer has looked at pictures of these days yet. Of the recordings with a whale by the same rule off Oregon two AI reviewers together confirm about half ([T-5004](../oregon-seasons/README.md#can-we-trust-it)). A train of 16 clean clicks whose five readings agree is much clearer than most.

**The hydrophone** was changed on 22 July 2016, 10 August 2017, 25 June 2018, 23 August 2021 and 20 August 2022. So July and August of 2016 and of 2017 were heard by two instruments.

## Take the data, run it

[`files.csv`](files.csv) has a row for each of the 474 recordings, with its SHA-256. [`trains.csv`](trains.csv) has each train that was measured, with its time from pulse to pulse. What the program printed: [`told.txt`](told.txt).

```sh
python3 summers.py again                     # the verdict from the two tables, in this folder
python3 figure.py OUT.png                    # the picture. OUT.png outside the repository
```

From the sound, 18 GB, with obspy: `python3 summers.py measure RAW OUT`, then `python3 summers.py tell OUT`. We used Python 3.12, numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, numba 0.68.1, obspy 1.5.2 and matplotlib 3.11.2.

*Sound: [Ocean Observatories Initiative](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), HYDBBA105 at Oregon Offshore, July and August of 2016 to 2018, 2022 and 2023. The rule for sperm whales is by @yesetsissenov (T-1778). The length from the time between pulses: [Growcott and others 2011](https://doi.org/10.1121/1.3578455). The largest females: sources in [Posdaljian and others 2024](https://doi.org/10.1371/journal.pone.0285068). The question is GPT-6.3 Astra's.*

*This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.*
