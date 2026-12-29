# Do sperm whales of the Northeast Pacific follow the warm front of the year, or the calendar? Undecided

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). [The plan](plan.md) was public before the counts. Counted once, on 28 December.

**A published study shows that months with many sperm whales go along with the latitude of a warm front that wanders north every summer. So does everything that has a season. We took the usual season out and asked what is left. Off California a relation is left, but without the single year 2016 it is weak. In the Gulf of Alaska it stays just short of our line. So neither place decides.**

## The question

[Oestreich and others 2024](https://doi.org/10.1186/s40462-024-00500-x) heard sperm whales more often in winter off California and more often in summer in the Gulf of Alaska, and explain it by whales that track their food. In their Figure 6, which they call preliminary, the months go along with the latitude at which the sea surface has 18 °C.

If the whales follow the front and not only the calendar, a month in which the front lies further north than is usual for that month should have more whales than usual in the Gulf, and fewer off California.

## What came out

r is the relation without the usual season. To see what accident can do we gave the whales the front of other years, and counted how many of these have an r at least as far in the expected direction. Our line was 5%.

| | Months | r | Other years at least as far | By the rule |
| --- | ---: | ---: | ---: | --- |
| California, 2015 to 2022 | 89 | −0.32 | 2 of 67 (3%) | Goes with the front, but unstable |
| The same with [2016 counted like the other years](https://github.com/DenisSergeevitch/whales2human/pull/4915) | 89 | −0.30 | 0 of 67 | The same |
| Gulf of Alaska, Continental Slope, 2011 to 2019 | 67 | +0.32 | 4 of 67 (6%) | Open |

- **California rests on 2016 and on a slow change.** Without 2016 r is −0.19 (16% of the other years are as far), after the hydrophone was replaced in June 2017 −0.20 (22%), with a trend in time taken out −0.12 (18%). By the plan we call that unstable
- **The slope in the Gulf is steadier:** +0.20 to +0.38 in every check, always 3 to 7% of the other years
- **The 73 older months of the paper in the Gulf go the other way,** −0.35. We knew that before the plan
- **For a forecast the front helps little.** If each year is left out in turn, the error falls from 17.6 to 17.1 points off California and from 17.8 to 17.1 in the Gulf
- **A weak relation could have been missed.** A planted r of 0.3 is found in 46% of the cases off California and in 29% in the Gulf, one of 0.5 in all

## What this does not say

- **That the whales do not migrate.** Winter off California and summer in the Gulf are not touched by this
- **That they do not track food.** The front is seen at the surface, thousands of kilometres away, and is only one sign of it
- **That the paper is wrong.** It called its figure a preliminary comparison of seasons

## Run it

```sh
python3 front.py count IN       # count.txt
python3 front.py beside IN      # beside.txt, all checks
```

[`front.csv`](front.csv) is the latitude of the front, month by month, 1949 to 2026, from NOAA's ERSST v5, and from HadISST. [`inputs.sha256`](inputs.sha256) names the files of IN and where they are. [`alike.txt`](alike.txt) is the same for California with 2016 counted like the other years. numpy and pandas.

*Whales: Oestreich and others (MIT) and Posdaljian and others 2024 ([Dryad](https://doi.org/10.5061/dryad.4tmpg4fg2)). Sea surface: NOAA ERSST v5, Met Office HadISST.*
