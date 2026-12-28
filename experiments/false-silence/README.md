# The open table of clicks off Hawaii: five columns partly at the wrong hours, and 202 days without a trace of a search

28 December 2026, @lemonleks, [#4540](https://github.com/DenisSergeevitch/whales2human/pull/4540). A note on data. A smaller one on the [Gulf of Mexico](gulf.md) goes with it.

The table is [S2808H](../../SOURCES.md#s2808h-hawaiian-clicks-by-the-hour) by Morgan Ziegenhorn: for each hour at three places how often eight kinds of dolphins and whales were marked, 2008 to 2019. The labels from which it was made are open too ([Dryad 10.5061/dryad.8pk0p2npb](https://doi.org/10.5061/dryad.8pk0p2npb), CC0), so that one can be laid on the other.

1. **Five of the eight columns for Hawaii Island stand partly at the wrong hours.** 1,229 of their 4,638 marked hours have no label. The marks belong 54 days to almost four years away, in the middle 72 days. [The right hours](right-hours.csv)
2. **Seven stretches of two to seven weeks, 202 days in all, were most likely never searched.** The table gives zeros. In the labels 198 of these days have nothing of any class, not even the noise of ships that is there on nearly every other day. [The list](silences.csv), and [a calendar](searched.csv) for all deployments
3. **The paper of the same author does not rest on this table.** Its numbers of hours are those of the labels

## Use the table like this

For Hawaii Island, with the rows in the order of the file:

```python
import pandas as pd

table = pd.read_csv("Hawaii_allCounts.csv")  # hours are days since year 0, in Hawaiian time
table["utc"] = (pd.Timestamp("1970-01-01") + pd.to_timedelta((table.hours - 719529).round(5), unit="D")).dt.round("h") + pd.Timedelta("10h")
right = pd.read_csv("right-hours.csv", parse_dates=["utc"])
right = right[(right.site == "Hawaii") & ~((right.deployment == 16) & (right.utc >= "2014-03-23 18:00"))]
for kind, hours in right.groupby("kind"):
    table[kind + "_counts"] = table.utc.map(hours.set_index("utc").labels).fillna(0)
bad = pd.read_csv("silences.csv", parse_dates=["first_utc", "last_utc"])
for b in bad[(bad.source == "S2808H") & (bad.site == "Hawaii")].itertuples():
    out = table.utc.between(b.first_utc, b.last_utc)
    if b.deployment == "16":  # from 25 March 2014 hours stand twice, and the second row is good
        out &= table.duplicated("utc", keep="last") | (table.utc < "2014-03-25")
    table = table[~out]
```

For Manawai the same without the parts on recorder 16. In `right-hours.csv` stands the number of labels in the hour, in the table that number times a factor. Heard or not heard is what both tell.

## Five columns have slipped

Of 24 columns, eight kinds at three places, 15 have their marks at exactly the hours with a label: all 21,308 hours of the stenellids off Hawaii Island, all 4,038 of the rough-toothed dolphins off Kauai, all 5,826 of Blainville's beaked whales at Manawai. Two more lack one and eight hours. Seven are out of step ([columns.txt](columns.txt)):

| Kind | Marked hours | Without a label | Deployments without a file | Hours that differ once the slip is rebuilt |
| --- | ---: | ---: | --- | ---: |
| **Hawaii Island** | | | | |
| False killer whale | 160 | 110 | 13, 18, 20, 23, 25, 26, 27 | 0 |
| Rough-toothed dolphin | 1,395 | 329 | 25 | 0 |
| Bottlenose dolphin and melon-headed whale | 796 | 205 | 25 | 0 |
| Goose-beaked whale | 244 | 154 | 3, 25 | 0 |
| Kogia | 2,043 | 431 | 25 | 0 |
| **Manawai** | | | | |
| False killer whale | 108 | 54 | 8 | 0 |
| Kogia | 165 | 3 | 11 | 0 |

**How it came about.** The labels lie in one file for each deployment and kind. Where a kind was never found, there is no file. The columns look as if they were joined file by file in the order of the names, and a deployment without a file was passed over instead of being filled with zeros. All that came after it moved up by the hours of that deployment, 1,701 for Hawaii 25, which is 70 days and 21 hours. If we do the same ([columns.py](columns.py)), we get all seven columns back to the last hour. We have not seen the author's program.

**The sound says that the labels are right and the table is not** ([clicks.py](clicks.py), [clicks.txt](clicks.txt)). The files of the labels hold the time of every click. For each of the five kinds we took the five moved hours with the most clicks and looked for these clicks in [NOAA's recordings](https://doi.org/10.25921/69ge-bc95), once at the time of the label and once at the time of the table. By chance one in twenty is found.

| Kind | Clicks found at the time of the label | At the time of the table |
| --- | ---: | ---: |
| False killer whale | 695 of 807, 86% | 33 of 671, 5% |
| Rough-toothed dolphin | 826 of 899, 92% | 48 of 971, 5% |
| Bottlenose dolphin and melon-headed whale | 1,755 of 2,850, 62% | 156 of 2,805, 6% |
| Goose-beaked whale | 125 of 301, 42% | 23 of 330, 7% |
| Kogia | 560 of 966, 58% | 40 of 896, 4% |

Of the 25 hours one, of goose-beaked whales on 23 September 2017, is found at neither time.

The sun says so too. [T-2808](../../theories/current/table-clocks.md) read the clock of this table from the kinds that click at night, two of them slipped ones. Its answer stands and comes closer to the ten hours of Hawaiian time: 9.97 hours behind universal time with the right hours, 9.80 as published.

**What the slip does** ([effect.txt](effect.txt)):

- **The hour of the day.** From July 2017 on the class of bottlenose dolphins and melon-headed whales is marked at night (18 to 6) in 69% of its hours in the table, and in 94% by the labels. Rough-toothed dolphins 75 and 89%
- **The years.** The table has no false killer whale in 2019 and most of them in 2016. By the labels 2019 is their best year. Goose-beaked whales have one of their best years in 2018 in the table, and one of their poorest by the labels

**The paper** ([Ziegenhorn and others 2023](https://doi.org/10.1002/ece3.9688)) gives in its Table 3 how many hours with a kind went into the models, 22 numbers and twice "<100". All 24 fit the labels. The table does not fit in six places, for instance 1,508 hours of Kogia off Hawaii Island where paper and labels have 1,612. So the models were not made from the table as it was released. That every mark had its right time there does not follow from such counts.

**A count** in the table is the number of labels in the hour, times a factor of the deployment between 1 and 1.67 that is larger where the recorder rested longer. A few pieces carry two labels of one kind. So 1,440 rows are above the 12 that the readme gives as the most.

## 202 days without a trace of a search

[hawaii.py](hawaii.py) looks in the table for ten whole days or more in a row with at most 4 marked hours, in deployments whose middle day has 7 or more. It finds seven stretches. [labels.py](labels.py) then asks, by a rule that was [public](plan.md#addendum-were-the-empty-weeks-searched-at-all) before these labels were opened, on how many days class 11 is there: noise of ships and echo sounders, and sperm whales ([labels.txt](labels.txt)).

| Recorder | Days, universal time | Days with class 11 | On its other days | What else is known |
| --- | --- | ---: | ---: | --- |
| Hawaii 13 | 28 June to 17 July 2012 | 1 of 20 | 100% | Not in the paper (Table S1.1) |
| Hawaii 14 | 29 November to 20 December 2012 | 2 of 22 | 100% | Not in the paper |
| Hawaii 18 | 9 September to 11 October 2014 | 0 of 33 | 98% | "No effort" in Figures S3.1 and S3.7 of the paper |
| Hawaii 20 | 6 July to 17 August 2015 | 0 of 43 | 100% | "No effort" |
| Hawaii 22 | 24 February to 18 March 2016 | 0 of 24 | 100% | "No effort". NOAA's archive: unusable from 26 February, "surfaced prematurely", "recovered by fishing boat" |
| Hawaii 28 | 4 October to 18 November 2018 | 0 of 46 | 100% | "No effort" |
| Kauai 5 | 7 to 20 August 2016 | 0 of 14 | 96% | In the paper, not shaded |

- **By the rule there is no trace of a search in any of the seven.** Off Hawaii Island these stretches, and the last eleven days of recorder 16, are also the only runs of three days or more without class 11 in 25 deployments ([searched.txt](searched.txt))
- The four days with a label are the first or the last of their stretch
- **Recorder 16** went on after its good data had ended on 23 March 2014 by the notes of the archive. From 25 March to 3 April 232 hours stand twice, first from this recorder and then from 17. The numbers of the paper come out if the first row is kept
- At Manawai class 11 is rare, so its absence tells nothing there

**What leaving these days out changes,** with the five columns put right first: October off Hawaii Island is the emptiest month as it stands, with a kind in 30% of the hours, and an ordinary one without them, 41% ([again.txt](again.txt), deployments of the paper).

In the [list](silences.csv) "documented" means that the author, the archive or a second table says so, "labels" that no label of any class is there but at the edges, "candidate" that we have the tables alone.

## The two counts of the plan

**The quiet years.** The paper finds four of eight groups quietest in 2014 and 2018 and calls the dip of 2018 "particularly interesting as there was continuous effort throughout that year". 33 and 46 of the 202 days lie in these years. Do they make the dip?

- By the plan we compared ten cases of a kind and a year with 2016. **On the table as it stands three are clearly quieter, and our rule asked for eight** ([years.txt](years.txt)). So by the plan we do not have the pattern of the paper
- We did not know then that five columns had slipped. **With the right hours and without the 202 days it is seven of the ten** ([again.txt](again.txt), not planned). Among them are goose-beaked whales in both years. None is louder than 2016 with its whole range
- So nothing here speaks for the empty weeks as the cause of the dips. The bars of Figure 9, which show the hours of each year, are consistent with keeping these weeks ([bars.txt](bars.txt)). Which hours went into the fit we cannot tell

**The sound.** We counted short sounds between 20 and 85 kHz in 2,488 pieces of ten seconds from [NOAA's archive](https://doi.org/10.25921/69ge-bc95). **Our control failed, so by the plan nothing follows from this count** ([sound.txt](sound.txt)). Looked at afterwards, such sounds are more frequent in the unmarked hours of the stretches of 13 and 14 than in those of other days, 2.6 and 4.6 times ([after.txt](after.txt)). That fits weeks that nobody searched, and it is no proof: such sounds need not be clicks that a marker would accept.

## What we do not know

- Whether the author has a corrected table. Nobody outside has been told yet
- Why the seven stretches were not searched. The sound of 13, 14, 28 and Kauai 5 is in the open archive and rated good
- Whether the labels themselves are right. We take them as the author released them

## Run it

The table is on [Zenodo](https://zenodo.org/records/7450093), the labels [there too](https://zenodo.org/records/6462487). Python 3.12, NumPy, pandas, h5py, SciPy, and ffmpeg for the sound.

```sh
python3 labels.py get LABELS                # only the times in the 328 files, some 200 MB of traffic. Zenodo makes one wait
python3 columns.py check LABELS TABLES      # columns.txt, then effect: effect.txt, and right: right-hours.csv
python3 clicks.py LABELS TABLES             # clicks.txt
python3 labels.py score LABELS              # labels.txt, then days LABELS TABLES: searched.txt and searched.csv
python3 hawaii.py TABLES                    # hawaii.txt, with "changes" behind it changes.txt
python3 years.py score TABLES               # years.txt, then bars, made and again
python3 sound.py score sound TABLES         # sound.txt, then after. sound holds what was counted in each piece
```
