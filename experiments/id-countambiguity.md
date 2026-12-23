# The runner-up gap did not improve complete-time predictions

[Plan f025d75a1](id-countambiguity-plan.md) · [Per second](id-countambiguity-decisions.csv) ·
[Counts, date groups, omissions and weights](id-countambiguity-summary.csv) ·
[Training slopes](id-countambiguity-results.txt).

**The prediction failed in both transfer directions.** All 2,657
eligible [#2262](https://github.com/DenisSergeevitch/whales2human/pull/2262)
seconds had 13 positive peaks and a unique largest log height ratio
between consecutive ranks. Its rank k already predicts the count.
M is the largest log ratio and D its excess over the second largest.
The model adding D had higher Brier error than M alone even though
the standardized training slopes on D were positive (+.121 trained
on S04 and +.506 on Remote).

| Test | Full timing | Training fraction baseline | M | M + D | k alone | M + k | M + D + k |
|---|---:|---:|---:|---:|---:|---:|---:|
| Remote |603/1510|.28928|.20609|.20647|.22178|.18063|.17931|
| S04 |713/1147|.28462|.20304|.21886|.23635|.19689|.19825|

Lower Brier is better. Fit on all eligible seconds in the other
corpus. The target requires equal count and all sorted times within
2 ms. Neither features nor model fitting change the picks. The sample
already requires 1–12 worksheet marks. Results say nothing about
unmarked seconds, actual animal counts or identification.

## Sensitivity

Dropping one Remote date group at a time leaves M + D worse than
M alone in 22 of 23 cases. The single exception omits CETI23-203
and lowers Brier by just .0000495. On each S04 date, M + D raises
error by about .016. Both models beat the training fraction after
every omission. Some Remote groups are filename proxies. Filters
share boundary samples between adjacent seconds. Neither seconds
nor date omissions are independent replications.

Adding categorical **predicted** k to M lowered pooled error on both
panels. Adding D on top of that helped only on Remote. The comparison
is sensitive to weighting and the planned composition check fails.

| Weight | Remote M + k | Remote M + D + k | S04 M + k | S04 M + D + k |
|---|---:|---:|---:|---:|
| Equal file |.17721|.17823|.19311|.19636|
| Equal predicted k |.14801|.14793|.18042|.17789|
| Seconds excluding k=1 |.18302|.18112|.21363|.21395|

On Remote only predicted counts 2, 3 and 4 improve within their own
strata. On S04 counts 7–12 improve, with just 12–36 seconds per
stratum. Predicted count 5 deteriorates by .0319 on 155 S04 seconds.
Thus an equal-count average can favor the margin while performance
on the actual mix deteriorates. A separate test could examine whether
the differences by predicted count recur in new recordings.

## Replay

Credit Project CETI, DSWP and University of Haifa
[S62R](../SOURCES.md#s62r-remote-codas) and Gubnitsky et al.
[S04](../SOURCES.md#s04-may-recordings). Reuse published measurements
from [#2262](https://github.com/alitsvin/whales2human/blob/deebaa1c5602bc1de45a2c342d16fceb20acda03/experiments/id-gapcount-decisions.csv)
under ../inputs. Python 3.11, NumPy 2.3.5 and SciPy 1.17.1. The check
uses scalar log differences, an independent BFGS fit and separate
grouped averages to verify all test probabilities and scores within 1e-7.

```sh
set -eo pipefail
table=../inputs/id-gapcount-decisions.csv
python3 -IB experiments/id_countambiguity.py "$table" | cmp - experiments/id-countambiguity-results.txt
python3 -IB experiments/id_countambiguity_check.py "$table"
git diff --exit-code -- 'experiments/id-countambiguity-*.csv'
```
