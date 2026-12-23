# A fixed total tag budget leaves no balanced four-mark sets

[Plan](id-tagfour-plan.md) · [Frozen choices](id-tagfour-budget.csv) · [Per second](id-tagfour-decisions.csv) · [All omissions](id-tagfour-summary.csv)

Exploratory extension of [wholebudget](https://github.com/alitsvin/whales2human/blob/1a94bf6e02b63c2cd1ed1381f9bef03b6682891e/experiments/id-wholebudget-plan.md).
In 139 selected seconds on a single stereo tag deployment, the
pooled search matched 139/139 peak times on channel one but never
recovered two marks of each worksheet role in the same second.
This stringent budget makes it a poor screen for two series.

## Where the opportunities disappeared

Uniform takes the first peak per second. Raw pools ranks 1–13 by
absolute height across the deployment. Gated restricts the pool to
ranks through k, the first largest adjacent log height drop. Each
uses 139 picks total. Raw and gated chose identical lists, including
after each cluster omission. Nearest same-second marks within
2 ms receive credit split on exact ties. Matches can be ambiguous.

|Channel and rule|Hits|Focal 0 /188|Focal 1 /226|Both ≥1 /66|Both ≥2 /52|No slots|Below four|Four or more|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|1 uniform|138|5|61|0|0|0|139|0|
|1 pooled|139|6|93|1|0|90|124|15|
|2 uniform|138|6|60|0|0|0|139|0|
|2 pooled|138|7|89|2|0|92|123|16|

Role credits are restricted to the 66 mixed seconds of #2284.
Of the 52 with two or more marks of each flag, 44 received fewer
than four slots on each pooled channel. The remaining eight on
each channel had four distinct first-four matches with unbalanced
flags. Another six offers per channel came from nonmixed seconds,
and one and two respectively from mixed seconds without sufficient
support. So the strict first-four 2+2 count was 0/15 and 0/16.
In eight and nine mixed offers respectively the first four missed
one flag entirely. A longer issued prefix never restored balance.

Reallocating after each cluster omission produced no balanced
seconds on channel one. Channel two yielded one when omitting
cluster 0 and one when omitting cluster 2, both second 572 in
clip 1266. This is the same episode. Uniform cannot issue four.

These are reused, crop-selected 1–12 mark seconds of sw061b,
March 2, 2015. The channels are dependent, and Focal labels can
reflect level and annotation choices. Neither peak matches nor
row labels establish physical sources or successful classification.

## Replay

Paradise et al. and DSWP [S07](../SOURCES.md#s07-wham-clips) and
Assayag et al. [S19A](../SOURCES.md#s19a-retagged-deployment)
via [#2280](https://github.com/alitsvin/whales2human/blob/fd398f0de678397e7e5a0d1396afbf8f959751a3/experiments/id-taggrid.md)
and [#2284](https://github.com/alitsvin/whales2human/blob/f5e91bbf8ac8297d3a14f0607bf53df89bdab2da/experiments/id-rolecoverage.md).
Python 3.11.6 with NumPy 2.3.5. Inputs and frozen choices are
SHA-256 checked. The scalar check reallocated all 36 budgets by
repeated best-next selection and verified the matches and balance.

```sh
set -eu
d=$(mktemp -d)
base=https://raw.githubusercontent.com/alitsvin/whales2human
a="$d/id-taggrid-decisions.csv"
b="$d/id-rolecoverage-decisions.csv"
curl -fsSL "$base/fd398f0de678397e7e5a0d1396afbf8f959751a3/experiments/id-taggrid-decisions.csv" -o "$a"
curl -fsSL "$base/f5e91bbf8ac8297d3a14f0607bf53df89bdab2da/experiments/id-rolecoverage-decisions.csv" -o "$b"
python -IB experiments/id_tagfour_freeze.py "$a"
python -IB experiments/id_tagfour.py "$a" "$b"
python -IB experiments/id_tagfour_check.py "$a" "$b"
git diff --exit-code -- experiments/id-tagfour-*.csv
```
