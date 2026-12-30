# At the entrance of the Gulf of Maine the pulse spacings of large sperm whales are shorter from August to October, in three seasons

30 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). Counted once by [a plan](plan.md) that was public before anybody of us looked at 2023 and 2024 by month.

**In 2023 and 2024 the pulses inside a click lay 0.5 ms closer together from August to October than in the other months with whales,** as they had in 2022, the season that gave the question. The longer the head of a sperm whale, the longer this spacing. By the formula of [Growcott and others 2011](https://doi.org/10.1121/1.3578455) 0.5 ms are 0.6 m of whale. Nobody saw these whales, so we speak of spacings, and only of those from 4.3 ms on, some 11 m and longer.

**What changes is the mix.** The share of spacings over 6.5 ms, some 14 m and longer, is highest in April and May, lowest in October, and up again in November and December:

| Spacings over 6.5 ms, mean share of the days | April, May | June, July | August, September | October | November, December |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2022 | **86%** (20 days, 120 tracks) | 48% (52, 605) | 34% (54, 876) | **32%** (19, 151) | 56% (20, 194) |
| 2023 | **78%** (18, 72) | 38% (33, 355) | 38% (56, 1,250) | **33%** (18, 80) | 50% (18, 63) |
| 2024 | **60%** (3, 9) | 40% (50, 563) | 39% (42, 561) | **30%** (10, 32) | 63% (13, 62) |

*A track is a row of steady clicks that a program follows from one direction. One whale can give many, so each day counts once here. We made this table after the count ([output](after.txt)), the plan does not have it.*

![The middle spacing of each week in three seasons, one panel for each. In all three it is near 7 ms in April and May, lower from August on, lowest in October, and higher again in November](weeks.png)

*One dot for each week with three tracks or more, the line holds the middle half of them. Orange: August to October. Right: the length of the whale by the formula.*

**It does not say that the long ones leave.** On 48 of 54, 52 of 56 and 34 of 42 days of August and September a spacing over 6.5 ms was heard too. Their part in what is heard gets smaller.

## The count

The recorder of [AEON](https://eos.unh.edu/aeon/data/aeon-data-portal) in the Northeast Channel, 244 m deep, University of New Hampshire and JASCO, the tracks of [T-2986](../../tools/whale-minutes.md) and the [peaks](../whale-minutes/spacings.md) that belong to them. The mean of the weeks of August to October less that of the other weeks, most of them from May to December. Chance: the three months are moved over the calendar, week by week ([output](count.txt)).

| | 2023 | 2024 | Mean | As little by chance |
| --- | ---: | ---: | ---: | ---: |
| The tallest good peak from 4.3 ms on, 3,057 tracks | −0.29 ms | −0.70 ms | **−0.49 ms** | 1.3% |
| The rule of [T-2310](../../discoveries/own-pace.md) by @abarsegov, 1,428 tracks | −0.39 ms | −0.62 ms | **−0.50 ms** | 1.8% |

The plan asked for 5% or less in both, and for shorter spacings in both seasons. In 2022 the same two readings gave −0.76 and −0.97 ms. @abarsegov had already written that in 2022 whales with 7.0 ms were common in July and those with 4.9 ms from August on.

## What it hangs on

Looked at after the count ([output](after.txt)):

- **October and November carry the proof.** Without October the difference is −0.29 ms, and 10% of the turns give as little. Without November it is −0.42 and −0.46 ms, and 16 to 18% do. So this is no even low from August to October
- **The long spacings carry it.** Without all over 6.5 ms nothing is left (−0.03 and −0.14 ms), without all under 5 ms it stays (−0.47 and −0.49)
- **It is weaker when the sea is loud.** In the quieter half of the recordings it is −0.60 ms in 2023 and −0.28 in 2024, in the louder half of the same weeks +0.19 and −0.17. How far away the whales were we do not know. If large whales are heard from farther in one season than in another, that could make a part of it
- **Not one visit, and not a few crowded recordings.** Without the longest visit of each season it is −0.61 ms, with one value for each recording −0.47

An error of the reading that comes with the season, such as an echo that is taken for a pulse, would look the same. The two readings use the same clicks and cannot exclude it.

## Elsewhere

- **Two other recorders of AEON do not show it.** Jordan Basin (2022 and 2023) and the Eastern Coastal Shelf (2022), by [a second plan](plan-inside.md): +0.23 and +0.16 ms, "not shown" ([output](count-inside.txt)). The test was weak, with few weeks in autumn. In Jordan Basin the middle spacing is long in September and October of both years, 7.8 to 7.9 ms. So long ones were not gone from the region
- **Whales that were measured do not show it either.** From 1966 to 1972 a station at Blandford, Nova Scotia, took 102 male sperm whales. In the years that can be compared, those of August to October were 0.5 feet longer than the others, and with 35 feet and more only 0.5 feet shorter ([what we said before](plan-catches.md), [output](count-catches.txt)). There are only 14 groups of days, and the ship was at other places in the two halves, so this cannot decide anything. The whales are in [catches.csv](catches.csv), copied by two readers from [the scan of Sutcliffe and Brodie 1977](https://waves-vagues.dfo-mpo.gc.ca/Library/18300.pdf): date, place, length, sex

[Mitchell and Kozicki 1984](https://storage.googleapis.com/nmfs_odp_swfsc/Publications/Files/CR/1984/1984XG.pdf#page=257) supposed that large males pass Nova Scotia on their way north in late May and June, and could not say whether they do so each year. High shares of long spacings in April and May and again in November and December would fit males that pass twice a year. That is an idea, and nothing here tests it.

## What it is good for

- **Compare the same months.** Who compares the sizes of whales between places or years by their pulses should know that at one recorder the season alone can make 0.5 ms
- **For those with photographs, drones or tags there:** are the males of April and May longer than those of October? In our three seasons the middle spacing of October is 1.5 ms or more under that of April and May ([output](after.txt)), nearly two metres by the formula, so a few dozen lengths could tell
- **The next season exists.** The owners recorded from April 2025 to April 2026 and then gave the place up. When these recordings are open, [`sizes.py`](sizes.py) can count them by the same rule

## Do it again

In this folder, Python with numpy, pandas and matplotlib. Nothing is fetched and no sound is needed.

```
python3 -B sizes.py seen | cmp - seen.txt
python3 -B sizes.py count | cmp - count.txt
python3 -B after.py | cmp - after.txt
python3 -B inside.py count | cmp - count-inside.txt
python3 -B catches.py count | cmp - count-catches.txt
```

Each takes a few seconds. `sizes.py power` and `inside.py power` take a minute each, `catches.py seen` and `power` less, `figure.py OUT.png` draws the picture.
