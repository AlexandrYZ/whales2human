# The paired labels cannot test recognition of either individual

[Plan 2b0b93c68](id-calfset-plan.md) · [Visible rows](id-calfset-visible.csv) · [Missing-link bounds](id-calfset-bounds.csv) · [Code](id_calfset.py)

Neither 6070 nor 6068 appears singly in any of the 4,388 S01 rows
through 2010. Therefore under **either** assignment, or any mixture,
correct suggestions are exactly zero and wrong suggestions equal all
issued names. This is a property of the historical gallery. It does
not measure identification ability. First appearance of an individual
cannot be established.

All 14 visible paired queries pass timing checks. All are type 3R.
An independent count of all 17 early 3R rows gives 14 pooled, two
zero and one malformed (59871?). There is no eligible named comparator
in any matching day and type, or even a template on another day.
Both [#1275](caller-by-type/plan.md) rules therefore abstain on all
14, with zero wrong suggestions and zero chances to choose a name.

| Date | Pooled | Named controls | Issued |
|---|---:|---:|---:|
|2008-05-05|2|0|0|
|2010-02-12|4|0|0|
|2010-03-03|2|0|0|
|2010-03-04|6|0|0|

## What remains possible for the other 146

The local gero-public.xlsx is a 403 HTML response and gero28886.xlsx
is an authorization error in JSON. No verified local workbook was
found. [#1950](caller-truth-screen.md) reports 146 additional pooled
links among zero-ID rows but does not publish their row keys. Pool
membership, dates and matched controls for these 146 remain unknown.
The following are exact extrema under each stated relaxation. They
are counts out of 146, with abstentions retained. Adult means a name
marked A in the [figure comparison](gero2016-paper-check-output.txt).
The final column optimizes the paired difference on the same rows.

| Allowed links | Wrong if 6070 | Wrong if 6068 | Wrong adult by rhythm | By frequency | Rhythm minus frequency |
|---|---:|---:|---:|---:|---:|
| Any 146 of 2749 |0–146|0–146|0–146|0–146|−146 to 146|
| Any 146 of 291 in F |0–123|0–123|0–101|0–112|−13 to 2|
| F, 128 of 234 typed and 18 of 57 noise |17–123|17–123|0–101|6–112|−13 to 2|

The last row assumes both unit and typed/noise status transfer to
S01, using 142 pooled typed minus 14 visible and 160 total minus 142
typed. Even that assumption leaves both signs possible. Scores are
fixed before selecting subsets because no zero-ID or pooled row ever
trains the models. Summing the smallest and largest admissible scores
therefore attains the extrema. These bounds ignore any extra constraints
from the actual missing crosswalk. They are neither estimated error
rates nor independent observations of behavior or development.

Next use the verified S24G workbook (SHA-256 in
[the loader](gero2016_identity_load.py)) to locate the 146 and
compare false suggestions against named controls on their exact
dates and types. Individual recognition still needs separate, earlier
verified labels. Sources are Gero, Whitehead & Rendell S24G and the
Dominica Sperm Whale Project [S01](../SOURCES.md#s01-dominica-dialogues).
Local replay uses S01 and the existing #1275 implementation only.

```sh
../inputs/env/bin/python -IB experiments/id_calfset.py ../inputs
git diff --exit-code -- 'experiments/id-calfset-*.csv'
```
