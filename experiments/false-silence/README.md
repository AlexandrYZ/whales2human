# Zeros that may not be silence, in open tables of clicks off Hawaii and in the Gulf of Mexico

28 December 2026, @lemonleks, [#4540](https://github.com/DenisSergeevitch/whales2human/pull/4540). A note on data. The sound and the years were counted once by a [public plan](plan.md).

**In three open tables of the clicks of whales and dolphins there are weeks that look like silence, while other records of the same recorders disagree with that. [The list](silences.csv) has eleven such stretches.** Seven are documented: a figure of the author, the notes of the archive or a second table says that there was no effort or no good data. Four are candidates that we found from the tables alone. Off Hawaii Island they are 7% of all rows. Whoever counts hours, months or years with these tables should do it with and without them.

For Hawaii Island, with the rows in the order of the file:

```python
import pandas as pd

table = pd.read_csv("Hawaii_allCounts.csv")  # hours are days since year 0, in Hawaiian time
table["utc"] = (pd.Timestamp("1970-01-01") + pd.to_timedelta((table.hours - 719529).round(5), unit="D")).dt.round("h") + pd.Timedelta("10h")
bad = pd.read_csv("silences.csv", parse_dates=["first_utc", "last_utc"])
for b in bad[(bad.source == "S2808H") & (bad.site == "Hawaii")].itertuples():
    out = table.utc.between(b.first_utc, b.last_utc)
    if b.deployment == "16":  # from 25 March 2014 hours stand twice, and the second row is good
        out &= table.duplicated("utc", keep="last") | (table.utc < "2014-03-25")
    table = table[~out]
```

## Hawaii: seven stretches, 202 days

The table is [S2808H](../../SOURCES.md#s2808h-hawaiian-clicks-by-the-hour) by Morgan Ziegenhorn: for each hour how often eight kinds were marked. [hawaii.py](hawaii.py) looks for ten whole days or more in a row with at most 4 marked hours, in deployments whose middle day has 7 or more. It finds seven. The exact cuts are ours.

| Recorder | Days, universal time | Marked hours in them | What speaks against silence |
| --- | --- | ---: | --- |
| Hawaii 13 | 28 June to 17 July 2012 | 4 | Candidate. The deployment is left out in the paper of 2023 (Table S1.1) |
| Hawaii 14 | 29 November to 20 December 2012 | 5 | Candidate, the same |
| Hawaii 18 | 9 September to 11 October 2014 | 14 | Shaded as "no effort" in the paper of 2023 |
| Hawaii 20 | 6 July to 17 August 2015 | 1 | Shaded |
| Hawaii 22 | 24 February to 18 March 2016 | 5 | Shaded. NOAA's archive calls the data unusable from 26 February: "surfaced prematurely", "recovered by fishing boat" |
| Hawaii 28 | 4 October to 18 November 2018 | 17 | Shaded. NOAA's archive calls the sound good |
| Kauai 5 | 7 to 20 August 2016 | 0 | Candidate, the table alone |

- **The shading** is in Figures S3.1 and S3.7 of the supplement of [Ziegenhorn and others 2023](https://doi.org/10.1002/ece3.9688), read off to within some days. The table and its readme do not mention it
- **Other days are not like that.** Of 2,503 other whole days off Hawaii Island 19 are empty, and never three in a row. In the stretches it is 160 of 188 ([changes.txt](changes.txt))
- **232 hours stand twice,** from 25 March to 3 April 2014. The first row of each pair is of recorder 16. The archive ends its good data on 23 March. The second is of recorder 17
- **What a count means is not clear.** By the readme it goes up to 12 pieces of five minutes, by the page at Dryad up to 60 minutes. 1,440 rows are above 12, up to 22 (1,419 Hawaii, 18 Kauai, 3 Manawai), and the paper describes a correction for the pauses of the recorders. We use only whether a kind was heard in an hour

### What leaving them out changes

Share of hours off Hawaii Island in which any kind is marked, in %, by Hawaiian time:

| | Mar | Jul | Oct | 2012 | 2014 | 2015 | 2016 | 2018 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Table as it stands | 41.6 | 33.5 | 32.9 | 29.3 | 38.3 | 41.3 | 48.4 | 41.1 |
| Without the seven Hawaii Island rows of the list | 49.2 | 39.1 | 41.8 | 50.1 | 44.7 | 50.5 | 57.5 | 47.0 |

As the table stands October is the emptiest month. Without the listed hours five months are emptier.

### The years in the paper

The paper finds four of eight groups quietest in 2014 and 2018 and calls the dip of 2018 "particularly interesting as there was continuous effort throughout that year". 33 and 46 of the 202 days lie in these two years.

- **The bars of Figure 9 appear to include weeks that the other figure shades.** They show how many hours each year has, and they are consistent with keeping these weeks: 0.99 to 1.03 of what is expected in all ten years, once the last 262 hours of recorder 16 are out. Without the empty weeks the bars of 2014, 2015, 2016 and 2018 would be 13 to 23% too high ([bars.txt](bars.txt)). Which hours went into the fit we cannot tell
- **On the open table our own model does not show the pattern clearly enough to test it.** Our plan names ten cases of a kind and a year, and it gives each year a value of its own where the paper has a smooth curve. As the table stands three of the ten are clearly quieter than 2016, and our rule asked for eight. Without the empty weeks it is five, and none turns round. The range of the change takes zero in for all ten ([years.txt](years.txt))

### The sound

We counted short sounds between 20 and 85 kHz in 2,488 pieces of ten seconds from [NOAA's archive](https://doi.org/10.25921/69ge-bc95), in five deployments.

- **Our control failed, so by the plan nothing follows from this count.** Recorder 22, out of its place, should have had fewer such sounds. It had them in 96% of the pieces, against 84% on its other days ([sound.txt](sound.txt))
- **Looked at afterwards, not planned:** in hours without a mark the sounds are more frequent inside the stretches of recorders 13 and 14 than on other days, 2.6 (1.5 to 5.5) and 4.6 (2.6 to 8.5) times. On 28 they are as frequent, on Kauai 5 the range takes one in ([after.txt](after.txt)). Such sounds need not be clicks that a marker would accept. So we cannot say whether marks are missing

## Gulf of Mexico: 26 days at Green Canyon

The sperm whale table [S397G](../../SOURCES.md#s397g-gulf-click-classes) by John A. Hildebrand gives for each five minutes the clicks and the seconds of effort. [gulf.py](gulf.py) sets it against [S2808G](../../SOURCES.md#s2808g-gulf-dolphins), other whales and dolphins on the same recorders, by John A. Hildebrand, Kaitlin E. Frasier and Sean M. Wiggins, whose files say when the recorder was on ([output](gulf.txt)).

- **6 May 2015, 08:55, to 30 May, 04:25:** S397G has 6,858 pieces, 6,849 of them with the full 300 seconds of effort, and clicks in 12
- **Against it:** the effort of S2808G ends on 6 May at 08:51. So does the calendar in the [code](https://github.com/MarineBioAcousticsRC/2010-2021_timeseries_analysis/blob/26a0571303a9dd200a26f085c4fc8efdf6efe0c5/gofmx_dates4.m) of [Frasier and others 2024](https://doi.org/10.1038/s43247-024-01920-8). A [report of the laboratory](https://www.cetus.ucsd.edu/docs/reports/MPLTM662-2022.pdf#page=10) gives 198 days of recording for a deployment of 234. [Solsona-Berga and others 2024](https://doi.org/10.3354/meps14693) shade the time in Figure S3. In S397G itself ships take out some seconds at least every eighth day at this place, and here for 23 days not one
- **For it:** the lists of deployments in both archives still give 10 June as the end
- **27 March 2014, 02:30, to 29 March, 06:05,** 620 pieces, clicks in one. The calendar has a gap there, and the 27th and the 28th are two of only three days in 258 from which no second was taken out for ships. The files of S2808G cover most of this time
- **What leaving them out changes:** in May 2015 there are clicks in 5.5% of the pieces with 299 seconds of effort or more as the table stands and in 31.3% without the stretch and the piece in which it begins. That May goes from the quietest of seven to the busiest, though it then rests on five days. All years together go from 15.5 to 15.7%
- **The two papers of 2024 keep a record of effort of their own.** We did not test their trends
- **The other way round:** the head of the S2808G files says that the recorder at Mississippi Canyon ran through in April 2011. From the 14th to the 26th none of the six kinds is marked, and S397G lists a gap there. A candidate: do not fill these days with zeros
- The deployment that S397G calls GC08 is `_GC_09` in the files of S2808G. Join the two by place and time

**Five analyses of this project count the silence of S397G.** We ran their programs with and without both stretches: [gulf-males](../gulf-males/README.md), [gulf-visits](../gulf-visits/README.md), [T-397](../../theories/failed/gulf-presence.md), [gulf-calendar](../gulf-calendar/README.md) and the first count of [before sunrise](../../discoveries/before-sunrise.md). Some estimates move a little and no conclusion changes. We did not run those that need more data than this table.

## What we do not know

- Why these weeks are empty. For the four candidates no record outside the tables says that anything was wrong
- Whether there are more. The rule finds long stretches in busy places only
- What the authors would say. Nobody outside has been told yet

The same question for the table of eleven recorders off the US east coast ([S2760C](../../SOURCES.md#s2760c-toothed-whales-of-the-western-north-atlantic)) is in [#4485](https://github.com/DenisSergeevitch/whales2human/pull/4485).

## Run it

The Hawaiian table is on [Zenodo](https://zenodo.org/records/7450093), the two of the Gulf at GRIIDC, [S397G](https://data.griidc.org/download/dataset/2324) and [S2808G](https://data.griidc.org/download/dataset/3662), all without a login. Python 3.12, NumPy, pandas, SciPy, and ffmpeg for the sound.

```sh
python3 hawaii.py FOLDER                    # hawaii.txt, with "changes" behind it changes.txt
python3 gulf.py SPERM.zip DOLPHINS.zip      # gulf.txt
python3 years.py bars FOLDER                # bars.txt, then made and score: made.txt, years.txt
python3 sound.py score sound FOLDER         # sound.txt, then after: after.txt. sound holds what was counted in each piece
```
