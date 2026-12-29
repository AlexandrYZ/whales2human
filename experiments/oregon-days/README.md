# On which days were sperm whales heard off Oregon? A table of NDAYS days from September 2015 to December 2024

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). [The plan](plan.md) was public before the recordings were read. A table for others to use. It answers no question of its own.

**A hydrophone on the slope off Oregon (44.37° north, 124.95° west, 580 m deep) has recorded since 2015, and its sound is open. Whoever wants to know when sperm whales are heard there had to go through thousands of hours first. This table saves that:** for each day two or three recordings of five minutes, and in each whether a program heard sperm whales.

![Every day from September 2015 to December 2024, one line for each year, by the share of its recordings with sperm whales. White: no answer](days.png)

*White: the archive has no sound or too little of that day. Hatched: kept closed for a later test of [T-1778](../oregon-pair/README.md).*

## Take it

| File | One row for | What is in it |
| --- | --- | --- |
| [`days.csv`](days.csv) | each day, UTC | how many recordings were read, how many count, how many have sperm whales, and why a day has no answer |
| [`recordings.csv`](recordings.csv) | each of the 3,928 recordings | its begin in UTC, the date in Oregon and the height of the sun, whale or not, number, length and loudness of the trains of clicks, noise, wind, what is wrong with it, its name and SHA-256 |
| [`months.csv`](months.csv) | each month | the same by month, with three shares that are not the same: of all recordings, of a day's recordings and then the mean of the days, and of the days with a whale in any recording |

**Before you join it with something else:**
- **A "yes" is a row of clicks like those of a hunting sperm whale,** found by a program. Nobody saw the whale, and it is no count of whales
- **A "no" is no silence and no absence.** Five minutes two or three times a day miss most of a day. Faint whales are missed too, and so are whales that do not click
- **The days are UTC.** 1,217 of the recordings fall on the day before by the clock in Oregon. `oregon_date` has it
- **The hour changes from day to day.** One recording every 520 minutes, counted from the first midnight of each quarter of a year. So the hours of the day even out within two weeks, and all begin at a full hour or 20 or 40 minutes after it. Day and night do not even out: in June 62% of the recordings are in daylight, in December 33%. `sun_deg` is the height of the sun above the horizon at the station, below 0 it is down
- **Knocking.** When the frame of the station knocks, the program says "no whale", whatever else is heard. These recordings are marked `knocking`, KNOCK of them. Leave them out if you prefer
- **Eight deployments, three hydrophones.** They are changed in summer, `deployment` says which one it was. The laid-in clicks are found about as often in all that we tested ([test](../oregon-seasons/README.md#can-we-trust-it))
- **Times inside a recording.** In some files, all from SPAN, every packet carries the time of the first one (`packets_out_of_time`). The sound runs on, but do not take the times inside such a file to the second without a check of your own
- **We have looked at many of these days before.** `read_before_for` and `other_recordings_of_the_day_read_for` say for what. Whoever tests a season or a trend with this table looks at data that were partly seen

## How good is the program?

HOWGOOD

## How it was made

HOWMADE

*This material is based upon work supported by the Ocean Observatories Initiative (OOI), a major facility fully funded by the US National Science Foundation under Cooperative Agreement No. 2244833, and the Woods Hole Oceanographic Institution OOI Program Office.*
