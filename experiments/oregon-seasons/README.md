# Off Oregon and off Monterey sperm whales are heard in opposite seasons, on the same days of three years

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). [The plan](plan.md) was public before the count, and is a second version: the first one failed its own test of hearing. So this is no blind confirmation. Counted once.

**On the same days of three years our program finds sperm whales off Oregon more often in April to June (31 to 47% of the recordings) than in the October to December before (7 to 19%). Off Monterey, 880 km further south, it is the other way round: 55 to 60% of the days in autumn, 20 to 47% in spring.** This fits whales that go north for the summer. It does not show that the same whales do so.

**The rule of our plan held, but only just.** Two AI judges who knew nothing of dates and seasons confirmed about half of the recordings with whales that we showed them. With the confirmed part alone 15.5 points of difference are left off Oregon, and the plan asked for more than 15.

![Three pairs of seasons. Off Monterey the share of days with sperm whales falls from autumn to spring, from 60 to 39%, 55 to 20% and 56 to 47%. Off Oregon the share of recordings with sperm whales rises, from 7 to 31%, 7 to 47% and 19 to 33%](seasons.png)

## What came out

| The same days | Oregon, autumn | Oregon, spring | Difference | Monterey, autumn | Monterey, spring | Difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2016 and 2017 | 7% | 31% | **+24** | 60% | 39% | −20 |
| 2021 and 2022 | 7% | 47% | **+40** | 55% | 20% | −35 |
| 2022 and 2023 | 19% | 33% | **+13** | 56% | 47% | −9 |
| Mean | | | **+26** | | | **−22** |

*Oregon: the share of a day's five-minute recordings in which a sperm whale is heard, then the mean over the days. 859 recordings of 333 days. Monterey: the share of these days with sperm whales, by the detector and the rule of [Oestreich and others 2024](https://doi.org/10.1186/s40462-024-00500-x). Differences in points, from unrounded numbers.*

- **The rule held.** It asked for more in spring in all three years, and for more than 15 points in the mean, as counted, with the ears of autumn (below: 24), and with these after two judges (15.5)
- **The last step hangs on single pictures.** From each season the judges saw ten recordings with a whale, or all nine. In four of the six seasons one picture judged otherwise would have brought the mean below 15
- **Monterey is no second proof.** Most of its half was known before, from the published table
- **Seen after the count:** the year with the largest difference off Oregon also has the largest off Monterey, and the smallest goes with the smallest. With three years that is a hint and no more

## How we counted

- **Where.** The hydrophone 105 of the NSF Ocean Observatories Initiative at Oregon Offshore, 44.37° north, on the slope, 581 m deep. It is replaced every summer. Each autumn and the spring after it were heard by the same instrument
- **What.** One recording of five minutes every 520 minutes, on all days of October to December and April to June with enough sound at both places ([how the days were chosen](plan.md#the-question))
- **The rule.** That of [T-1778](../oregon-pair/README.md) by @yesetsissenov for this hydrophone: a train of ten clicks or more that sounds like a sperm whale, while the station itself does not knock. We changed one thing. The station sends a ping every 1.4 to 2.2 seconds, and its rhythm was another in each of these years. We take the pings away at the rhythm of the year

## Can we trust it?

**Are they sperm whales?** GPT-6.3 Astra (at low effort) and Claude Fable 5.2 (at medium effort) looked at 99 pictures of 20 seconds each, mixed, without date, season or our answer ([their answers](judged.csv), [the brief](brief.md)):

| | Pictures | Both say sperm whale |
| --- | ---: | ---: |
| With a whale by our rule, October to December | 29 | 10 |
| With a whale by our rule, April to June | 30 | 17 |
| Without any train of clicks | 20 | 0 |
| Rejected by our rule although there is knocking or many clicks | 20 | 0 |

The trains that both confirm are mostly loud and long. The rest are faint, 7 dB less in the middle, and there the judges often say "cannot tell". So of what our rule calls a whale in autumn a smaller part is sure than in spring. With the confirmed part alone it is 1 to 10% in autumn and 16 to 28% in spring. No person has listened yet.

**Does the hydrophone hear as well in autumn as in spring?** We laid loud trains of clicks, taken from the spring of 2024, into other recordings of each season in which the rule hears no whale:

| Trains found of 192 | Autumn | Spring |
| --- | ---: | ---: |
| 2016 and 2017 | 105 | 100 |
| 2021 and 2022 | 94 | 91 |
| 2022 and 2023 | 89 | 97 |

In the last pair autumn hears a little worse. If we make all springs as deaf as their autumns, by 3 to 8%, the differences are 22, 39 and 11 points, 24 in the mean.

**The first version of this test failed.** In spring 2022 it found only 25% of the loudest trains. The reason was partly our own test, which laid trains into recordings that were already full of whales, and partly the station's ping. We mended both before the count, and told it in [the plan](plan.md#what-the-first-version-gave-and-why-there-is-a-second). But by then we had seen that the springs have more sounds. So the plan is honest, but it was not blind.

**Other ways to count give the same:**

| Difference, spring less autumn, points | 2016 and 2017 | 2021 and 2022 | 2022 and 2023 |
| --- | ---: | ---: | ---: |
| As counted | +24 | +40 | +13 |
| Each month with the same weight | +29 | +40 | +16 |
| Among recordings with the same noise | +22 | +37 | +14 |
| Without the longest stay of each season | +23 | +40 | +11 |
| Without the days of the first test | +22 | +46 | +10 |
| Days with a whale in any recording, autumn and spring | 17 to 52% | 15 to 78% | 35 to 53% |

October 2022 is an exception: whales in 34% of the recordings, more than in June 2023 (21%).

## What it does not tell

- **That whales swim from one place to the other,** or how many there are. A place can be busier because more whales come, because they stay longer, because they click more, or because they are heard from farther away. Our test of hearing lays in trains of a fixed loudness. It would not notice if sound carried farther in spring
- **Who they are.** Off Oregon we measured [large males of 15 to 17 m](https://github.com/DenisSergeevitch/whales2human/pull/4927) in summer and autumn. Groups of females cannot be measured this way
- **Winter and summer.** January to March against July to September has [its own plan](plan-winter.md) and is not counted yet
- One hydrophone at each place, three years of ten. The months do not have the same number of days

## Take the data

- [`slots-files.csv`](slots-files.csv): a row for each of the 870 recordings, whale or not, knocking, number and loudness of the trains, noise. [`slots-inputs.csv`](slots-inputs.csv): their names, sizes and SHA-256
- [`monterey.csv`](monterey.csv): yes or no off Monterey for the same days, and by whom
- [`pilot2-plants.csv`](pilot2-plants.csv), [`pilot2-inputs.csv`](pilot2-inputs.csv): each train that we laid in, and each recording that we tried for it
- [`told.txt`](told.txt), [`judged.txt`](judged.txt), [`pilot2.txt`](pilot2.txt), [`pilot.txt`](pilot.txt): what the programs printed, the failed test too

## Run it

```sh
python3 tell.py oregon               # the rule for Oregon, from the tables here
python3 tell.py judged               # the same after the two judges
python3 tell.py both monterey.csv    # the same days off Monterey
python3 figure.py OUT.png            # the picture

python3 fetch.py slots.csv RAW                                                     # 34 GB, 870 files
python3 measure.py run slots.csv RAW OUT && python3 measure.py table slots.csv OUT # four hours of one processor. The table goes beside the other temporary files, it says where
```

Run it in this folder. RAW and OUT lie outside the repository. numpy, scipy, pandas, numba, obspy, matplotlib. How the days, the test of hearing, the pictures and the half of Monterey are made stands at the head of `days.py`, `pilot.py`, `judges.py` and `monterey.py`.

*Sound off Oregon: the [Ocean Observatories Initiative](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), hydrophone HYDBBA105, read in December 2026. The rule and the first count of this station: [T-1778](../oregon-pair/README.md) by @yesetsissenov. Off Monterey: the table of [Oestreich and others 2024](https://github.com/woestreich/cachalot_seasonal) (MIT), our repeat of 2016 ([#4915](https://github.com/DenisSergeevitch/whales2human/pull/4915)), and for spring 2023 our copy of their detector on the [Pacific Ocean Sound Recordings](https://registry.opendata.aws/pacific-sound/) of the Monterey Bay Aquarium Research Institute (CC BY 4.0).*

*This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.*
