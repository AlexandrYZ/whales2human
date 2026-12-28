# The open table of clicks off Hawaii: five columns partly at the wrong hours, and zeros where the labels stop

28 December 2026, @lemonleks, [#4540](https://github.com/DenisSergeevitch/whales2human/pull/4540). A note on data, with what is needed to mend a copy. A smaller note on the [Gulf of Mexico](gulf.md) goes with it.

The table is [S2808H](../../SOURCES.md#s2808h-hawaiian-clicks-by-the-hour) by Morgan Ziegenhorn: in which recorded hours of 2008 to 2019 eight classes of dolphins and whales were heard at three places. The labels it was made from are open too ([Dryad 10.5061/dryad.8pk0p2npb](https://doi.org/10.5061/dryad.8pk0p2npb), CC0). We laid one on the other.

1. **Five of eight columns for Hawaii Island stand partly at the wrong hours.** Of their 4,638 marks, one class in one hour each, 1,229 have no label of that class. They belong 54 days to almost four years away, in the middle 72 days. [The same counts at their right hours](right-hours.csv)
2. **In eight intervals, 5,172 hours, there is no label of any class, not even of noise.** In six of them the labels stop and the table goes on with zeros until the recording ends. Do not take these hours for silence. [The list](silences.csv)
3. **The numbers of hours in the author's paper fit the labels and not the table**

## Use the table like this

```python
import pandas as pd

site = "Hawaii"  # or Kauai, Manawai
table = pd.read_csv(f"{site}_allCounts.csv")  # hours are days since year 0, in Hawaiian time
table["utc"] = (pd.Timestamp("1970-01-01") + pd.to_timedelta((table.hours - 719529).round(5), unit="D")).dt.round("h") + pd.Timedelta("10h")
silent = pd.read_csv("silences.csv", parse_dates=["first_utc", "last_utc"])
for s in silent[(silent.source == "S2808H") & (silent.site == site)].itertuples():
    out = table.utc.between(s.first_utc, s.last_utc)
    if s.deployment == "16":  # from 25 March 2014 on hours stand twice, and the second row is good
        out &= table.duplicated("utc", keep="last") | (table.utc < "2014-03-25")
    table = table[~out]
right = pd.read_csv("right-hours.csv", parse_dates=["utc"])
right = right[(right.site == site) & ~((right.site == "Hawaii") & (right.deployment == 16) & (right.utc >= "2014-03-23 18:00"))]
for kind, r in right.groupby("kind"):
    table[f"{kind}_counts"] = table.utc.map(r.set_index("utc")["count"]).fillna(0)
```

The counts stay in the unit of the table. We would use them only as heard or not heard, see [below](#other-things-to-know).

## Five columns have slipped

Of 24 columns 15 have marks at exactly the hours with a label, among them all 21,308 hours of the stenellids off Hawaii Island and all 5,826 of Blainville's beaked whales at Manawai. Two more lack one and eight hours. Seven are out of step ([columns.txt](columns.txt)):

| Class | Marks | Without a label | Deployments without a file | Hours that differ after moving back |
| --- | ---: | ---: | --- | ---: |
| **Hawaii Island** | | | | |
| False killer whale (Pc) | 160 | 110 | 13, 18, 20, 23, 25, 26, 27 | 0 |
| Rough-toothed dolphin (Sb) | 1,395 | 329 | 25 | 0 |
| Bottlenose dolphin and melon-headed whale (Tt_Pe) | 796 | 205 | 25 | 0 |
| Goose-beaked or Cuvier's beaked whale (Zc) | 244 | 154 | 3, 25 | 0 |
| *Kogia* (Ko) | 2,043 | 431 | 25 | 0 |
| **Manawai** | | | | |
| False killer whale | 108 | 54 | 8 | 0 |
| *Kogia* | 165 | 3 | 11 | 0 |

**What happened, as far as the numbers tell.** The labels lie in one file for each deployment and class, and some deployments have no file for a class. The columns look as if joined in the order of the file names, with such a deployment passed over instead of filled with zeros. Then everything after it moves up by the hours of that deployment, 1,701 for Hawaii 25. If the counts are moved back by these hours, each lands on an hour with a label, and no labelled hour stays empty. We have not seen the author's program.

**An example to look up.** `Hawaii_allCounts.csv` has 6 for rough-toothed dolphins in line 50,725, which is 24 June 2017, 07:00 universal time, and 0 in line 52,426, 4 September, 07:00. The six labels in `Hawaii_K_26_cbins_class4.mat` lie in the second hour. The lines are 1,701 apart, and there is no `Hawaii_K_25_cbins_class4.mat`.

**The sound agrees with the labels** ([clicks.py](clicks.py), [clicks.txt](clicks.txt)). The files of the labels give the time of every click. For ten moved hours of each class, drawn at random, we looked for the same clicks in [NOAA's recordings](https://doi.org/10.25921/69ge-bc95) at the time of the label and at the time of the table. Of 3,183 clicks 77% are there at the time of the label and 6% at the time of the table, by class 68 to 90% against 5 to 8%, and in 49 of the 50 hours more at the time of the label. This tests the clock and not which animal clicked.

**What the slip does** ([effect.txt](effect.txt)):

- **The hour of the day.** From July 2017 on 69% of the marks of bottlenose dolphins and melon-headed whales lie between 18:00 and 6:00 Hawaiian time in the table, and 94% once they are moved back. Rough-toothed dolphins 75 and 89%
- **The years.** In the table false killer whales have their highest share of hours in 2016 and no mark in 2019. Moved back, 2019 has the highest share. Goose-beaked whales are marked in 0.6% of the hours of 2018 in the table, and in 0.2% moved back

**The paper** of the same author ([Ziegenhorn and others 2023](https://doi.org/10.1002/ece3.9688)) gives in Table 3 how many hours with a class went into the models. For its deployments, and with the first row of each hour that stands twice, the labels give all 22 numbers exactly and fit both "<100". The table differs in six places, for instance 1,508 hours of *Kogia* off Hawaii Island against 1,612. So the models were not made from this part of the table as it was released. Whether they had each mark at its right time does not follow from such numbers.

## The labels stop, the table goes on

Class 11 of the labels is noise of ships and echo sounders, and sperm whales. With it, hardly a day off Hawaii Island and Kauai goes by without a label. The longest runs of hours without any ([runs.txt](runs.txt), from `labels.py runs`):

| Recorder | Universal time | Hours | |
| --- | --- | ---: | --- |
| Hawaii 28 | 4 October 2018, 07 h, to 19 November, 18 h | 1,116 | To the end. "No effort" in the paper's Figures S3.1 and S3.7 |
| Hawaii 20 | 5 July 2015, 22 h, to 18 August, 00 h | 1,035 | To the end. "No effort" |
| Hawaii 18 | 8 September 2014, 11 h, to 12 October, 16 h | 822 | To the end. "No effort" |
| Hawaii 22 | 23 February 2016, 12 h, to 19 March, 00 h | 589 | To the end. "No effort". NOAA's archive: from 26 February unusable, "surfaced prematurely", "recovered by fishing boat" |
| Hawaii 14 | 29 November 2012, 06 h, to 20 December, 16 h | 515 | A gap. The deployment is not in the paper |
| Hawaii 13 | 28 June 2012, 07 h, to 18 July, 02 h | 476 | To the end. Not in the paper |
| Kauai 5 | 6 August 2016, 16 h, to 21 August, 12 h | 357 | A gap. In the paper, not shaded |
| Hawaii 16 | 23 March 2014, 19 h, to 3 April, 15 h | 261 | To the end. NOAA's archive: good data end on the 23rd at 18:00 |
| The next longest off Hawaii Island and Kauai | | 79 | |

**Why there are no labels we do not know:** no usable sound, no search, or labels that were taken out. NOAA's archive rates the sound of 13, 14, 28 and Kauai 5 as good in these weeks. The paper says that the classifier ran on all data. At Manawai labels are sparser, up to 140 hours apart, and we name nothing there.

**What it changes** ([changes.txt](changes.txt)): 7.4% of the rows for Hawaii Island go. With both faults mended October has a class in 42% of the hours, not in 33%, and the year 2012 in 50%, not in 29%.

## Other things to know

- **Hours that stand twice.** From 25 March to 3 April 2014 there are 232, first from Hawaii 16 after its good data had ended, then from Hawaii 17. Keep the second row. The numbers of the paper come out with the first
- **A table that ends early.** At Kauai 2 it stops on 20 August 2010. The archive has good sound until 30 August, and there are 320 later labels, 69 of them of the eight classes
- **What a count is.** The number of labels in the hour times a factor that depends on the deployment, 1 to about 1.7. The readme speaks of pieces of five minutes and at most 12, the page at Dryad of minutes and at most 60. 1,440 rows are above 12
- **Hawaiian time.** [T-2808](../../theories/current/table-clocks.md) by @NikitaZhidkov found by the sun that the table runs 9.80 hours behind universal time and called it Hawaiian time, 10 hours behind. Two of its columns had slipped. Mended, its program says 9.97 ([sun.txt](sun.txt))
- **Not every table of this laboratory has the slip.** That of the US east coast, [S2760C](../../SOURCES.md#s2760c-toothed-whales-of-the-western-north-atlantic), has 99.4 to 100% of its marks at a label in all eleven classes ([atlantic.txt](atlantic.txt))

## The two counts we had planned

[The plan](plan.md) was public before both. It knew the empty weeks and not yet the slip.

**The quiet years.** The paper finds four of eight groups quietest in 2014 and 2018, and says that for two of them this falls together in part with seasons of no effort. Do weeks without labels make these dips? We compared ten cases of a class and a year with 2016. **On the table as it stands three are clearly quieter, where our rule asked for eight** ([years.txt](years.txt)). So by the plan we do not have the paper's pattern and cannot say. Not planned, with the columns mended: four, and seven once four empty stretches are left out as well ([again.txt](again.txt)). The comparison hangs on the stretch in 2016, its reference. Nothing here says that empty weeks make the dips.

**The sound of the empty weeks.** Do short high sounds go on there? **Our control failed, so nothing follows from this count** ([sound.txt](sound.txt), [after.txt](after.txt)).

## What we do not know

- What the author would say, and whether there is a corrected table. Nobody outside has been told yet
- Whether each label is right. We take them as released

## Run it

The table is on [Zenodo](https://zenodo.org/records/7450093), the labels [there too](https://zenodo.org/records/6462487). Python 3.12, NumPy, pandas, h5py, SciPy, and ffmpeg for the sound. Each program prints, the files named above hold what it printed.

```sh
python3 labels.py get LABELS            # makes the folder LABELS with the times of the 328 files, some 200 MB of traffic
python3 columns.py check LABELS TABLES
python3 columns.py right LABELS TABLES  # writes right-hours.csv
python3 columns.py effect LABELS TABLES
python3 columns.py copy LABELS TABLES MENDED
python3 sun.py TABLES MENDED
python3 clicks.py LABELS TABLES
python3 labels.py runs LABELS TABLES
python3 hawaii.py TABLES changes
python3 atlantic.py EASTCOAST DAILY
```

For the plan: `hawaii.py TABLES`, `years.py bars|made|score|again TABLES`, `sound.py fit|score|after sound TABLES`, `labels.py score LABELS TABLES`.
