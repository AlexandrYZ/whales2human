# Are sperm whales heard off Oregon mostly from March to July? Three other years do not show it

29 December 2026, @lemonleks. The request follows with [the table of all days](README.md). [The plan](plan-season.md) was public before the count, and it said what would stand here for each way it could end. Counted once.

**In three years we had seen sperm whales much more often from March to July than from September to February, by 29 points. By our rule three other years do not show it.** There the differences are +11.9, +14.3 and −2.1 points, 8 in the mean, and we had asked for more than 15. That does not prove that there is no season: the rule misses one as strong as that of the first three years in one of four cases, and a weaker one mostly.

![Six years, each with two shares of recordings with sperm whales. September to February: 6, 6, 4, 6, 7 and 19%. March to July: 18, 36, 20, 5, 49 and 34%. What both reviewers confirm lies at about half of it](season.png)

*The left end of each line is September to February, the right end March to July. One hydrophone, 581 m deep on the slope off Oregon.*

## What came out

| Year | September to February | March to July | Difference, points | With the same ears | Only what both reviewers call sperm whale |
| --- | ---: | ---: | ---: | ---: | ---: |
| August 2015 to July 2016 | 5.9% on 37 days | 17.7% on 79 | +11.9 | +11.9 | +7.5 |
| August 2017 to June 2018 | 4.1% on 41 | 19.9% on 73 | +15.8 | +14.3 | +5.8 |
| June 2018 to March 2019 | 5.7% on 119 | 5.1% on 26 | −0.6 | −2.1 | +1.9 |
| Mean, and what we asked for | | | +9.0 | **+8.0,** more than 15 | **+5.1,** more than 5 |

"With the same ears": the shares of March to July are made smaller by how much better the station finds clicks then that we lay into its recordings.

1. **From year to year: not enough.** All three years had to be above 0, one is not, and the mean is 8.0
2. **Within a calendar year: not enough.** March to July is above January and February by 3.3 points in 2016, 14.6 in 2018 and −0.2 in 2019, 5.9 in the mean. We asked for more than 12.5
3. **With two reviewers: yes, but only just.** GPT-6.3 Astra and Claude Fable 5.2 together confirm 59 of the 132 recordings with a whale. With these alone March to July is higher in all three years. Without the week of 3 March 2019 the mean falls to 4.3

All three had to hold. No single week decides it: the rule stays open whichever seven days we take away.

## What a biologist can take from it

*Seen after the count, in six years together. It has no rule of its own.*

- **The years differ more than the seasons.** From March to July whales are in 5 to 49% of the recordings of a year. From September to February it is 4 to 7% in five years and 19% in one. The three years that gave us the idea were the three with the most whales from March to July
- **One year of recordings tells little about the season of this place.** If you plan a survey or a permit with it, take several years
- **September to February was poor in five of six years.** Whether fewer whales are there then, or they click less, or are heard less far, one hydrophone cannot tell
- **Oregon and Monterey do not go against each other as a rule.** In the first three years the months with more whales here had fewer off Monterey (r = −0.49 over 33 months, [`mirror.py`](../oregon-seasons/mirror.py)). In these three it is the other way round, r = +0.37 over 22 months. So we take back the thought that whales may move between the two

## Can we trust it?

- **How sure is the size?** If the days are drawn again in weeks, the mean of the three new years lies between 3.9 and 12.2 points, with the same ears. That of the first three lies between 22 and 36. So there may well be somewhat more from March to July in these years too, but not as much as we had seen (added after the count, `python3 season.py ranges`)
- **Does the station hear as well in both parts of the year?** We laid eight trains of clicks at four levels into 24 other recordings of each season. Of 192 it found 102 and 100 in the first year, 127 and 128 in the second, 114 and 131 in the third ([`season-pilot.txt`](season-pilot.txt)). The plan takes the least favourable level, so the shares of March to July were taken times 1.00, 0.92 and 0.72
- **The reviewers** looked at all 132 recordings with a whale and at 48 without, blind and mixed. Each called two of the 48 sperm whale. They had been told that ships give no rows of clicks, and that is not so: a propeller can. We left it as it was, because the first three years were judged with the same words. No person has listened
- **Other recordings of the same days** say the same: of 72 each, whatever they hold, the rule hears a whale in 7 from March to July and in 3 from September to February. In the first three years it was 26 from April to June and 6 from October to December
- **Wind, noise, hour.** At the same winds the differences are +7.8, +15.4 and −1.5, at the same noise +10.4, +15.5 and −1.3, from 03:00 to 12:59 UTC +17.0, +13.2 and −1.9
- **The age of the instrument.** At the same winds the sea is 3.9 dB quieter to 2.6 dB louder in March to July. We had set 3 dB louder as the line
- **The third year is thin.** Its 26 days of March to July are 18 of June and July 2018, before the winter, and eight of March 2019. After them the archive has a gap
- **With the 46 days that we had looked at before** (five summers, April 2018) the mean is 9.7 points, and 7.5 within a calendar year. So they do not change it
- **Something we should not have seen.** At 19:16 UTC, before the count, we saw by accident that 26 recordings had been tried to find 24 without a whale in March to July of 2015 to 2016. So one could guess that whales were rare in it. After it we changed no part of the rule. What was added to [the plan](plan-season.md) at 20:30 UTC is how the result is told
- **A machine's rhythm** is in three of the 132 recordings, all of spring 2018 ([`season-strict.csv`](season-strict.csv))

Every month, each part of the hour, and all that the plan promised beside it: [`season-told.txt`](season-told.txt).

## What it cannot tell

- That the same whales come and go, or where they are from September to February
- Whether there are fewer then, or they click less, or are heard less far
- One hydrophone on one slope

## Repeat it

```sh
python3 season.py count                      # the table and the rule, from season-files.csv, season-judged.csv and season-pilot-plants.csv
python3 season.py ranges                     # the days drawn again
python3 season_figure.py OUT.png             # the picture. OUT.png outside the repository
```

From the sound, 45 GB, and with what is told beside it: the commands at the end of [the plan](plan-season.md#the-commands).
