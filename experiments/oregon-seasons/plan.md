# Plan: do sperm whales have opposite seasons off Oregon and off Monterey, in the same years?

29 December 2026, @lemonleks. Written before any whale was looked for in these files of Oregon.

**Why.** Off Monterey, California, sperm whales are heard on more days in winter than in summer. [Oestreich and others 2024](https://doi.org/10.1186/s40462-024-00500-x) take this as a sign that they follow their food north in summer. For the north they had only the Gulf of Alaska, 50° north, with sound of 1999 to 2001 and 2007 to 2012, long before their own of 2015 to 2022. What lies between, in the same years, is missing.

The open hydrophone of the NSF Ocean Observatories Initiative off Oregon lies between: 44.4° north, 880 km from Monterey, 581 m deep. [T-1778](../oregon-pair/README.md) by @yesetsissenov heard sperm whales there in 10% of the files in October to December 2023 and in 40% in April to June 2024. That is one year, and it gave us the idea, so it proves nothing here. Off Washington, a bit further north, they were heard most in spring too, [in 2004 to 2013](https://doi.org/10.1007/s00227-021-03941-9).

## The question

**On the same days, in three other years: are the whales heard more in spring than in autumn off Oregon, and less off Monterey?**

| Autumn, October to December | Spring, April to June | Days at both places | Files off Oregon |
| --- | --- | --- | --- |
| 2016 | 2017 | 52 and 61 | 129 and 162 |
| 2021 | 2022 | 60 and 45 | 154 and 118 |
| 2022 | 2023 | 62 and 57 | 161 and 146 |

- **The hydrophone off Oregon is replaced every summer,** by one of three instruments. Each of these pairs lies between two replacements, so autumn and spring were heard by the same one ([OOI's list](https://github.com/oceanobservatories/asset-management/blob/master/deployment/CE04OSBP_Deploy.csv))
- **The days** ([`days.py`](days.py)): OOI has 100 files or more of full size, two or more of them on our grid, and MBARI has 23 recorded hours or more. For the spring of 2023 we have only the size of MBARI's files, and a gap can be filled with zeros. So the hours are counted again from the noise when the sound is heard (`days.py hours`; on 460 days of other years this gives the authors' hours within 0.22). A day that has fewer than 23 falls out at both places
- **The files** ([`slots.csv`](slots.csv)): one of five minutes every 520 minutes, counted from the first midnight of the season. T-1778's own files tell the same share within a few points if only so many are read, because whales come in stays of days
- The dates that T-1778 keeps closed are not touched

## First: can the station hear as well in autumn as in spring?

A station that misses more whales in autumn would make a season where there is none (see the table below).

T-1778's own files give a reason to ask: of the files in which its pair of hydrophones found a whale, the first one alone kept 57 of 92 in the autumn of 2023 and 58 of 72 in the spring of 2024. The pair is no truth, but the two shares differ.

So before the count we lay trains of clicks into other files: 24 of each season, each of another day and an hour or more beside the grid, 12 that begin from 03:00 to 12:59 UTC and 12 at other hours ([`pilot.csv`](pilot.csv)). The trains are eight loud ones of the spring of 2024 ([`plants.csv`](plants.csv)), with their whole band of sound. Two of them go into each file, one at a time, at the same four levels and at the same places in every season, before anything else is done with the file ([`pilot.py`](pilot.py)). Then the rule of T-1778 looks for them.

**A pair of seasons is used only if**
- 22 of the 24 files or more are whole in both, 290 seconds or longer, and
- at the loudest level half of the trains or more are found in both, and
- the trains are found in autumn at least 0.8 times as often as in spring, over all four levels. A train in a file that is dropped for knocking is not found

If a pair falls out, the rule stays open. To pass does not prove that the station hears alike, it only rules out a loss as large as that. The pilot shows nothing of the whales that are in the files themselves.

## The rule

- A file has a whale if hydrophone 105 alone finds one by the rule of T-1778 ([`pair.py`](../oregon-pair/pair.py), unchanged) and the station does not knock
- A file under 290 seconds is no silence. It is left out, and with it a day that keeps fewer than two, here and off Monterey
- The share of a day's files with a whale, then the mean over the days of a season
- **It holds if spring is above autumn in all three pairs, and by more than 15 points in the mean.** If not, it is open, not proved wrong
- **Then two judges.** The rule finds trains that sound like a whale's, and a machine can sound so too. From each season we draw ten files with a whale, and 20 files without any train go among them. Two AI judges of different makers see 20 seconds of each and the clicks one below the other, without date, season or our answer, and say "sperm whale", "not" or "cannot tell" ([`judges.py`](judges.py)). Each share is multiplied by the part of its ten that both call a sperm whale. **The rule must hold after that too**
- The count is done once: `python3 tell.py oregon`, then `python3 tell.py judged`

How often would it hold (`python3 tell.py power`, runs of 5, 10 or 20 days drawn from T-1778's autumn of 2023 and spring of 2024):

| If in truth | It holds in |
| --- | --- |
| there is no season | 0 to 3% |
| there is none, but a quarter of the files with a whale are missed in autumn | 6 to 11% |
| there is none, but half of them are missed | 28 to 31% |
| the difference is half of that of 2023 to 2024 | 43% |
| it is as large, 29 points | 99% |

**Monterey on exactly these days,** by the yes or no of Oestreich and others, all days with the same settings of the detector (for 2016 and 2023 from [our own copy](https://github.com/lemonleks/whales2human/tree/research/monterey-2016/experiments/monterey-2016)). We call the seasons opposite if the rule for Oregon holds, and off Monterey spring is below autumn in the mean and in two of the three pairs.

**Most of the Monterey half we know already.** On these days the published tables have whales on 69% in the autumn of 2016 (with the other settings, now counted again) and 39% in the next spring, on 55 and 20% in 2021 and 2022, and on 56% in the autumn of 2022. Only the spring of 2023 is new, and it can hardly change the answer: with whales on all of its 57 days the mean would still fall, if at least 25 of the 52 days in the autumn of 2016 keep theirs. **So Monterey is told as it is and is no second proof. The open half of this plan is Oregon.**

**Told beside it, without a verdict:** every month by itself and with the same weight; the share of days with a whale in any file; without the longest stay of each season; only trains at or above a level from which on 90% or more of those laid in are found in every season; the difference within classes of the same noise, and in files from 03:00 to 12:59 UTC and at other hours; Monterey without June 2017, when its hydrophone was replaced; files that are missing, cut off or dropped for knocking; and the other months of the same three years as a curve.

## The whole method

**The files off Oregon.** Those of hydrophone HYDBBA105 that [OOI's archive](https://rawdata.oceanobservatories.org/files/CE04OSBP/LJ01C/HYDBBA105/) lists on 29 December 2026 with 30 MB or more and a start on a five-minute mark. If it lists two for a mark, we take the last. The grid begins at 00:00 UTC on 1 October or 1 April. Name, size and SHA-256 of each file: [`slots-inputs.csv`](slots-inputs.csv) and [`pilot-inputs.csv`](pilot-inputs.csv), and the programs stop at another file.

A file within 10 ms of 300 seconds is cut or filled with silence to 300, any other one loses less than a second at its end. *(Amended at 09:51 UTC. Many files are one millisecond short, and at such a length the Fourier transform takes eight times as long. Seven of the 144 files of the pilot had been run. Nobody had looked at them, and they are run again.)*

**Is there a whale?** The [rule of T-1778 for hydrophone 105 alone](../oregon-pair/README.md#method), its steps 1 to 3 and 6 to 9:
- A click is a peak at 3 to 8 kHz of at least 3.3 times the median level around it, the largest within 5 ms. Clicks beside the pings of the station are left out, and so are clicks that keep a strict period
- A train is the most likely chain of clicks by rhythm and level: ten or more, 0.28 to 1.7 s apart, with at most two missed in a row and a score of 25 or more. Only the five best trains of a file are asked
- It is a whale's if the interval changes by more than 0.2% and less than 5% from one to the next (median), and if the clicks stand out by at least 3 dB more at 4 to 10 kHz than at 18 to 26, and at 6 to 8 kHz by at most 4 dB less than at 4 to 6
- The station knocks if more than 2.5 clicks a second are left, the median click stands out by at least 5 dB more at 2 to 6 kHz than at 8 to 14, and no train has a score of 200 with a change below 5%. Such a file counts as one without a whale

**The trains that we lay in.** From the files of April to June 2024 the loudest train over the noise of each day, the first 60 seconds of it, and of these the eight loudest with 20 clicks or more ([`plants.csv`](plants.csv), with the number of each sample). We cut out each click from 2 ms before to 20 ms after it, with soft ends, and add it to the sound. Its level is the loudest 0.27 ms at 3 to 8 kHz, and the median click of a train gets 50, 54, 58 or 62 dB, counted from one count of the recorder. The noise of a file lies mostly at 40 to 55 dB in the same measure. In three files of 2024 without whales half of the trains or more were found at 58 dB, and nearly all at 62. The i-th file of each season (0 to 23) gets the trains i and i + 3 (after 8 it begins again) at the same second, so each train comes three times in each season and band of hours. It is found if a train that passes as a whale has ten clicks or more in the pieces that we laid in, and these are 70% of it or more.

**Off Monterey** a day has whales by the rule of Oestreich and others: six distances or more in a row between the finds of their detector are the same, rounded to a quarter of a second, and lie between 0.5 and 2 seconds. The yes or no of 2017, 2021 and 2022 is that of their table, [commit 3b83f194c4](https://github.com/woestreich/cachalot_seasonal/tree/3b83f194c4).

## What it cannot tell

- **That whales move from one place to the other.** Nobody is recognized. Opposite seasons fit a move, but also two groups with habits of their own
- **How many whales there are,** and why. We do not compare the percentages of the two places, the detectors are different
- **How far the station hears.** The trains that we lay in test the noise, not the way of the sound through the water, nor whether whales click less or turn away more in one season
- **That each train is a whale.** No person listens. T-1778's two AI judges took all ten pieces for sperm whales that were drawn from files in which the pair and hydrophone 105 both found a train, and ours are AI too
- **A special year.** The two halves of 2016 were heard by two instruments

*Added at 11:38 UTC, before the pilot or anything else was looked at:*
- *The program now does what stands above: the rule must hold before the judges and after them. Until then `tell.py judged` had looked only at the shares after them. It also stops if a season has not ten judged files, or all of its files with a whale if there are fewer*
- *Beside the count, without a verdict: would it hold if spring had been heard with the ears of autumn? Spring's shares are taken times the smallest ratio of trains found, autumn to spring, over all levels together and at each level at which spring finds half or more*
- *The other months of the three years are no longer a mere curve. They have [a plan of their own](plan-winter.md), January to March against July to September. And [a third plan](analyst.md) compares the rule with a person's marks of April 2018*

*GPT-6.3 Astra turned our first idea, all months of all years, into these three pairs, and asked for the test of hearing. A second one stopped the first version of this plan: a test that failed would not have stopped the count, missing files would have gone unseen, and nobody would have looked whether the trains are whales.*
