# Sperm whales of the Gulf of Alaska and the climate: a published lag runs the other way

28 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). A correction to one table of a paper, no new finding about whales. The [plan](plan.md) was public before the count.

[Posdaljian and others 2024](https://doi.org/10.1371/journal.pone.0285068) heard sperm whales at seven places in the Gulf of Alaska and the Bering Sea, 2010 to 2019. Their main finding is that females live there, and nothing on this page touches it. They also laid the monthly presence beside three climate indices, and report a lag: eight months after a high Pacific Decadal Oscillation (PDO) there are fewer whales, in 9 of 12 models. The authors gave their hourly data to everybody, so this table can be worked out again:

1. **The climate was taken from later months than the whales, not from earlier ones.** The paper prints 62 relations with a lag. 60 of them come out if the whales of a month stand beside the climate 8 to 12 rows further down the table, and one if the climate comes first
2. **With the climate before the whales most of these relations are gone.** 9 of the 62 keep a p below 0.05, one of these with the other sign. On average they shrink from 0.37 to 0.14. 16 cells that the paper does not print get below 0.05 instead
3. **The relation within the same month stands.** It has no lag: fewer whales while the PDO is high

![Two pictures of the Gulf of Alaska. As printed, with the climate 8 to 26 months after the whales, r is −0.55. With the climate eight months before the whales it is −0.18](lag.svg)

## What to cite

| PDO and all sperm whales, r | Same month | Lags of 8 to 12 as the paper took them | PDO 8 to 12 months before the whales |
| --- | ---: | ---: | ---: |
| Site CB | −0.33 | −0.33 to −0.01 | −0.20 to −0.32 |
| Gulf of Alaska | −0.34 | −0.55 to −0.26 | −0.18 to −0.07 |
| All sites | −0.46 | −0.57 to −0.42 | −0.31 to −0.18 |

[table-s3-by-calendar.csv](table-s3-by-calendar.csv) has all 216 cells of the paper's Table S3, for each place, class of whales, index and lag: as printed, as we get them with the climate later, and with the climate before the whales. For five sentences of the paper this means:

- **"The PDO index with an eight-month lag was significant for all models except […]"** The PDO of these numbers comes 8 to 26 months after the whales. With the PDO eight months before them it is 2 models of 12, not 9
- **"[…] implying that the effects of the PDO on sperm whale presence span larger time scales."** The printed lags cannot carry this. The table above has what is left
- **"[…] opposite to what was seen in the southeast GOA, higher monthly sperm whale presence was associated with La Niña conditions."** For the Gulf this rests on four cells of the El Niño index (ONI) with lags of 9 and 10. With ONI first these are between −0.12 and 0.07. For all sites together ONI first gives more such cells than printed, 11 of 20 and not 6, but there the sites come and go with the years. So the contrast with the earlier study is open
- **"There was no significant correlation between Mid-Size presence and the NPGO index or ONI, implying that juvenile male sperm whales are less linked to ENSO conditions […]."** With ONI first the Mid-Size whales of all sites together have the strongest of these relations, −0.27 to −0.45 from 9 to 12 months after. We have not tested whether it is more than chance
- **"[…] complete absence of Social Groups in the GOA"** in the heatwave of 2014 to 2016. This has nothing to do with the lag. In the authors' own table Social Groups, their class for females and young, were heard at the seamounts PT and QN in 215 hours of 2014 and 2015, on 5 June 2015 in 207 of the 288 pieces of five minutes. At site CB there are none in 2014 ([groups.txt](groups.txt))

## See it in a minute

In [Figure S7](https://doi.org/10.1371/journal.pone.0285068.s007) the PDO begins with six values from −1.86 to −1.34, July 2011 to January 2012. In the PDO panels of [Figure S10](https://doi.org/10.1371/journal.pone.0285068.s010), "eight-month lag", no point stands there. The first eight values of the climate were dropped, so the whales of July 2011 stand beside the PDO of June 2012. If the climate came first, the last eight would be missing.

## How we know

- **The nine cells without a lag come out,** r and p to the last printed digit. This fixed the method before we looked at a lag. The paper's presence is the number of hours with whales over the hours recorded, without 31 December 2012. The seasons were taken out of its logarithm (0.001 added), with `stl` in R. Seven to ten months with recordings, by place, are missing in the figures and were lost after that step. We took the indices as they stood between 2022 and 2024, and they agree with the bars of Figures S6 to S8
- **With the climate later the 62 cells with a lag come out too.** By the rule of the plan, r within 0.02, it is 60 of 62. With the climate earlier it is 1, by months of the calendar 2 ([pairs.txt](pairs.txt)). And 59 have r and p to the last printed digit. Two more do if the seasons are left in, and the last has p = 0.0016 in Table S3 and 0.016 in Figure S9, as we get it. No cell gets a p below 0.05 that the paper does not print
- **The points say the same.** We read the 53 points of the panel "Inclusive, PDO" of Figure S10 off the picture. All 53 lie on a pair with the climate later, each on one of its own, and 5 on a pair with the climate earlier ([points.txt](points.txt))
- **A second agent** that had not seen our program rebuilt the table with one of its own and tried to save the paper: other orders of the rows, other calendars. It came to the same answer. The exact way to count the recorded hours is its find
- **Rows are not months.** The recordings have gaps, and the rows were counted as if there were none. Eight rows are eight months in 16 of the 53 pairs, in the others 10 to 26
- **Other ways to treat the lost months and the seasons** do not change it. The PDO of the same month gives −0.30 to −0.47, the PDO eight months before gives less in each case ([ways.txt](ways.txt))

**Is the relation within the month more than chance?** Both series move slowly, and the plain p takes each month for itself. So we gave the whales the PDO of other years. By the rule in the plan at most 5% as good speaks for the PDO, 20% or more does not ([years.txt](years.txt)):

| Other years that do as well | PDO of the same month | PDO eight months before |
| --- | ---: | ---: |
| Site CB | 2 of 64, speaks for it | 9 of 63, open |
| Gulf of Alaska | 8 of 64, open | 25 of 63, does not |
| All sites | 3 of 63, at the border \* | 10 of 62, open |

\* 5%. In our first count, with the recorded hours counted less exactly, it was 4 of 63, and open.

## For your own lag

- **Print the first pairs with both dates.** In R `lag(x, 8)` of a time series moves it back in time, so each month gets the value of eight months later. `lag()` of the package dplyr does the opposite. Which one the authors used we do not know
- **Join by the date, not by the row,** or gaps in the recording stretch the lag
- **Do not trust a plain p for two slow series.** Here a climate that came after the whales, and so cannot be a cause, reached p = 0.00002

## Cite

The data: Posdaljian and others (2024), [10.5061/dryad.4tmpg4fg2](https://doi.org/10.5061/dryad.4tmpg4fg2), CC0. The paper is CC BY 4.0. The indices: PDO of [NOAA PSL](https://psl.noaa.gov/data/correlation/pdo.data), ONI from the [sea surface temperatures of NOAA CPC](https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/ensostuff/detrend.nino34.ascii.txt), NPGO of [E. Di Lorenzo](https://www.o3d.org/npgo/). For the table by the calendar this page at the commit that you used. It is ours and not the authors': they have not been told yet, a letter is written. If you find a mistake, please open an issue or write to @lemonleks here.

## Run it

```sh
# IN: AllSites_HourlyBinaryData.csv from Dryad and pdo.txt, nino34.txt, npgo.txt. inputs.sha256 says where our versions come from
for what in pairs points right years ways groups; do Rscript lag.R IN $what > $what.txt; done
Rscript lag.R IN picture
```

R 4.6, nothing but base R, some seconds.
