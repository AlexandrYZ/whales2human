# We had predicted more sperm whales off Oregon in July to September than in January to March, and did not find it

29 December 2026, @lemonleks. The second question of [T-5004](README.md). [The plan](plan-winter.md) was public before the count. Counted once, on 1,046 recordings of 2016 to 2017 and 2021 to 2023 that the first count had not used.

**By the plan the question stays open.** If the whales went north for the summer and south for the winter, we would hear more off Oregon in summer. The plan asked for more than 15 points. In the winter of 2022 our test of hearing failed, because for two weeks [the archive's files are damaged](plan-winter.md#what-the-test-of-hearing-said-and-what-we-add-before-the-count).

**With the damaged files mended, which we chose before the count was read, the summers are not above the winters:** whales in 21% of the recordings of summer and in 25% of winter, −3 points. With only the recordings that both AI reviewers confirm it is +2 points, and by other days it could be anything from −5 to 9.

**The months may show why. In all three years the detections rise from February to March, and in the mean they are much higher from March to July (39%) than from September to February (11%).** Our two quarters cut through that: March is the best month of all three winters, and the summers hold September. We saw this after the count, so it is a lead and no result. The next step is [the same question to three years that we have not looked at](https://github.com/lemonleks/whales2human/blob/research/oregon-days/experiments/oregon-days/plan-season.md), its plan is public.

![Month by month from August to July in three years. Off Oregon the share of recordings with sperm whales is under 20% from September to February in nearly all months, and mostly between 21 and 67% from March to July. With only those that both AI reviewers confirm it is 0 to 16% and 5 to 40%. Off Monterey the share of days with sperm whales mostly goes the other way](months.png)

*Off Monterey the same days as off Oregon. Months with fewer than five days at a place are left out.*

## What came out

| Shares off Oregon | Winter | Summer | of it before the winter | after it | Difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2017, and parts of 2016 and 2017 | 14.3% | 15.9% | 0.6% | 42.4% | **+1.6** |
| 2022, and parts of 2021 and 2022 | 30.2% | 32.5% | 3.5% | 50.9% | **+2.3** |
| 2023, and parts of 2022 and 2023 | 29.2% | 15.6% | 12.7% | 18.6% | **−13.6** |
| Mean | 24.6% | 21.3% | | | **−3.2** |

*The share of a day's recordings of five minutes in which the rule hears a sperm whale, two or three a day, then the mean over the days, as in [the first count](README.md#what-came-out). The summers with the ears of the winter: taken times 0.94, 1.00 and 0.86, by how often trains that we laid into the recordings are found again. 35 recordings of 27 January to 10 February 2022 are mended.*

- **As the plan has it, nothing mended:** winter 2022 has 27.7%, and no difference can be given for this year, because only 48% of the loudest trains were found there and half were asked ([all numbers](winter-told.txt))
- **As counted, without the correction for hearing:** +2.6, +2.3 and −11.1 points, in the mean −2.1

## Month by month

Both counts together, 742 days ([`months.csv`](months.csv), [`months.py`](months.py)):

| Recordings with a whale | September to February | March to July |
| --- | ---: | ---: |
| July 2016 to August 2017 | 6% on 122 days | 35% on 112 days |
| August 2021 to August 2022 | 7% on 113 | 49% on 89 |
| August 2022 to August 2023 | 19% on 133 | 34% on 104 |

From February to March the share goes from 8 to 28%, from 13 to 67% and from 22 to 44%. August changes from year to year: 1% in 2016, 0% in 2017, 7% in 2021, 49% in 2022 and 18% in 2023.

**The two places go against each other month by month.** Over 33 months, without the Decembers and with all days that Monterey has, the shares off Oregon and off Monterey have r = −0.49. That is more than two opposite seasons: if we put other years of Monterey beside our three, in all 336 ways, r is −0.08 in the middle, and only 3 of the 336 are as low as the right one, itself among them ([`mirror.py`](mirror.py), [output](mirror.txt)). But the most of it comes from 2016 to 2017 (r = −0.77). Without this year −0.28 is left. We looked for this after we had seen the picture, so it is a lead as well.

## Can we trust it?

**Are they sperm whales?** GPT-6.3 Astra and Claude Fable 5.2 looked at pictures of all 245 recordings with a whale by our rule, mixed with 93 without, and knew neither date nor season ([the brief](brief.md), answers in [`winter-judged.csv`](winter-judged.csv), [`winter-judged-rest.csv`](winter-judged-rest.csv) and [`winter-judged-mended.csv`](winter-judged-mended.csv)). No person has listened yet. Both confirm 123: 51 of 122 in winter, 72 of 123 in summer, and 2 of the 93 others.

| Only what both confirm, with the ears of the winter | Winter | Summer | Difference |
| --- | ---: | ---: | ---: |
| 2017, and parts of 2016 and 2017 | 8.0% | 11.1% | +3.1 |
| 2022, and parts of 2021 and 2022 | 14.8% | 16.1% | +1.3 |
| 2023, and parts of 2022 and 2023 | 8.0% | 9.5% | +1.5 |
| Mean, and 95% of 20,000 draws of the days | 10.3% | 12.2% | **+2.0** (−5.1 to 9.5) |

The season by months stays: both confirm a whale in 19% of the recordings from March to July and in 4% from September to February.

**One round of answers was thrown away.** GPT-6.3 Astra had asked for its pictures six at a time, and they came in mixed order. It called 17 of 40 recordings without a whale sperm whales. We saw that by these 40, and gave it all pictures again in order. Then it called 3 of the 40 so. The verdict is open with both rounds ([`winter-judged.txt`](winter-judged.txt)).

**The wind.** Storms make winter louder. At the same winds the summers are +31.3, +6.2 and −17.6 points above the winters, and without that +34.6, +8.1 and −10.9, on the days for which the buoy has wind. In the first line these are only days after the winter, because the buoy began in October 2016.

**A rhythm like a machine's** is in 4 of the 241 recordings with a whale before the mending, all from July to September 2022 ([`winter-strict.csv`](winter-strict.csv)). Three have the rhythms that we know from the spring, 2.007 and 2.250 s.

**Off Monterey the same days** were as in the published years: whales on 50, 36 and 48% of the days of winter and on 36, 35 and 27% of summer. By the rule of the plan this has no verdict.

**The other checks of the plan** are in [the output](winter-told.txt). The difference stays small or negative in each: with each month at the same weight +2.8, +5.8 and −9.7, among recordings with the same noise +3.0, −3.6 and −19.3 points.

## What it does not tell

- **Where the whales are from September to February.** They may have left, or click less, or be heard less far
- **That March to July is the season in other years.** T-1778 found 10% in the autumn of 2023, 40% in the spring and 48% in the summer of 2024 with the same station, but we knew these numbers before
- One hydrophone, three years

## Run it

From the tables here, without any sound, in this folder:

```sh
work=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR="$work/numba"
python3 winter.py count                   # winter-told.txt
python3 winter.py judged                  # the plan's last step
python3 winter.py seen                    # winter-seen.txt, all recordings looked at
python3 months.py table                   # months.csv, it says where it lies
python3 months.py "$work/months.png"
python3 winter.py monterey winter-monterey.csv winter-hours.csv
```

`python3 mirror.py PRESENCE.csv YEAR2016.csv` needs the two tables that [`monterey.py`](monterey.py) names, and `python3 weather.py FOLDER winter` the wind. From the sound it goes as in [the first count](README.md#run-it), with `winter.csv` in the place of `slots.csv`.

*Sources, credit and licences as on [the page of the first question](README.md#run-it). This one adds HYDBBA105 from July 2016 to August 2017, August 2021 to August 2022 and January to August 2023.*
