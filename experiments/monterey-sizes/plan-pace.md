# Plan: do sperm whales off Monterey click faster in winter, in years that we have not looked at?

29 December 2026, @lemonleks. Public before the clicks of these years were found.

In the open tables of 2015 to 2022, without 2016, the whales clicked faster in winter than in summer: 0.74 s from click to click against 0.83 s, 0.900 times (95% limits 0.830 to 0.975). We saw this while we checked [a study](README.md), and tried several ways to count. So it is a lead and no result. The sound after 2022 is open, and we know of nobody who has looked at the pace in it.

## The test

- **The days:** 1 January 2023 to 6 August 2024 and 10 April 2025 to 1 December 2026, 1,159 days with a file, 530 in winter and 629 in summer
- **The finds:** made from [the sound](https://registry.opendata.aws/pacific-sound/) by our copy of the authors' detector ([T-4598](https://github.com/DenisSergeevitch/whales2human/pull/4598)) with the settings of their Table S3, written as Raven writes them. They are being made for [another plan](https://github.com/lemonleks/whales2human/blob/research/monterey-days/experiments/monterey-days/plan.md), too
- **The pace:** `python3 pace.py TABLES OUT.csv`, as it stands here. Trains of 20 even clicks or more, the pace of a day is the geometric mean of its trains, days at most two apart are one visit, the pace of a visit is the mean of its days. Winter is November to April, summer May to October. Each visit has one vote
- **We count once,** when all days are there

## The rule

One number decides: the pace of the winter visits over that of the summer visits.

- **Held:** it is below 1, and so are 95% of 10,000 drawings of the visits
- **Not held:** it is 1 or more
- **Open** otherwise

If the new years are like the old ones, we expect about 128 visits. Drawn from the old visits, the rule says "held" in 58%, "open" in 39% and "not held" in 3% of the cases. If the season did nothing, it would say "held" in 4%. So "open" would be no surprise.

## Told beside it, not decisive

- The two instruments apart, the one until August 2024 and the one from April 2025
- Old and new years together
- The pace of the days that winter has more, as on the page, with the limits of both together

## What the answers mean

- **Held:** sperm whales off Monterey click faster in winter. The mix of whales or what they do changes with the season. Which of the two, the pace does not tell
- **Not held:** the lead was a play of chance or belongs to the old years
- In no case does this say how many females there are

## What we have seen of these days

The noise of every day, and how well whales laid into the sound are found, from [T-2734](../../theories/failed/killer-whales-monterey.md). Its minutes with sperm whales, found by another detector, have not been looked at by month, and they hold no pace.
