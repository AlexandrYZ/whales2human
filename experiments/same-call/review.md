# T-1079 · Can acceleration after the last click change the listener's past?

2026-12-25 · @gulldan with Codex. Correction after the [inline review](https://github.com/DenisSergeevitch/whales2human/pull/1079#discussion_r5010388887).
The closest result is the [maintainer's recomputation](https://github.com/DenisSergeevitch/whales2human/pull/1079#pullrequestreview-6452947774)
on the same [14 dates and tags](output.txt) of S19A and S06. If changing acceleration at or after
the cutoff changes any predictor, the past still leaks. If the score fails with the leak removed,
this filtering error alone does not account for the negative verdict.

## Before rerunning

Exploratory sensitivity only. The published p of .29 and the maintainer's .27 becoming .25 are
known. No new split, dates, source assignments or test of hearing. Preserve the historical command.
Use [the original plan](plan.md#exact-definitions) and [decision](plan.md#decision), including the
same 20,000 rotations, five movement measures, tag selection, unequal date sizes and control.
The table assigns another whale's coda to the time on the wearer's tag. Shared activity, uncertain
assignment and a listener already moving remain alternatives. A coda ending at u is compared with
other listeners' codas for similar movement in the next five seconds beyond the wearer's own history.

For the sensitivity run only, truncate the centred acceleration mean used in history at
j = floor(u × sampling rate), exclusive. The control uses u one window before coda start.
Use the same cutoff on shifted clocks at their shifted u. At sample k, retain the original
left edge k − floor(width/2), cap the exclusive right edge at j and divide by the retained
width. Keep the original zero padding at the start of the file. Width is 21 at 10 Hz and 26
at 12.5 Hz, so only the last 10 or 12 samples in the windows ending at u need repair.
Apply to both the last three seconds and the last full window, including the activity subtracted
from the outcome. Keep the original centred outcome window and other sensors. This isolates
leakage into past activity, not later outcome availability or a live end-to-end forecast.

At both sampling rates, perturb future acceleration and separately insert a missing value at j.
Require identical corrected predictors for both forecasts, demonstrate a change without the fix
and compare against a direct calculation. Check the input hashes, original score, corrected counts,
score, calibration and follow-up. Report deviations from the published recount. Its precise
boundary convention and rotations were not supplied, so equality of p is not required.

## Reproduction

Use the [pinned table and files](inputs.sha256) from [S19A](../../SOURCES.md#s19a-retagged-deployment)
and [S06](../../SOURCES.md#s06-depth-and-posture), under the names in the manifest. Original commands
without the flag retain the historical calculation for existing replays.

```bash
set -euo pipefail
D="$HOME/whales2human-inputs"
E=experiments/same-call
(cd "$D" && shasum -a 256 -c -) < "$E/inputs.sha256"
P=(uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 python -I)
"${P[@]}" "$E/same_call.py" --self-check
"${P[@]}" "$E/check_history.py" "$D"
"${P[@]}" "$E/same_call.py" "$D" --score
for part in --who --score --calibrate --follow-up; do
  "${P[@]}" "$E/same_call.py" "$D" "$part" --cut-past
done
```

### Boundary and eligibility details

These details spell out the [original windows](plan.md#exact-definitions) and the added calculation.
At 10 Hz the full mean at k uses k−10 through k+10, at 12.5 Hz k−13 through k+12.
For the affected samples use the same left edge through j−1, component by component.
Sum squared deviations across the three axes, average across the window, floor at 1e−12
and take half the base-10 logarithm. A missing acceleration in a retained mean invalidates
that history. A missing value from j onwards cannot invalidate it. The earlier history window
ends at least five seconds before u and needs no repair. The outcome still uses the centred
mean, which can reach about one second beyond the outcome window. Depth at u is unchanged.

As in [T-1079](plan.md), sort by start, drop starts less than 10 ms after the previous input
start and take the end as start plus all 40 intervals, blanks zero. Role 1 or focal 1.0 is
the wearer's own. A start gap >60 s separates exchanges. Only other codas with both complete
forecasts enter the primary comparison. Use floor for both window ends and exclude the
right endpoint. No window may start before zero or finish after the last sample deeper
than 5 m. Require finite movement and history and ≥5 usable other codas per exchange.
Take the tag with the most usable codas per date, breaking ties alphabetically.
The original [date and tag list](output.txt) applies unchanged. This checks the effect of
the filter alone. It does not correct the known caller-label and attachment uncertainties
or repeat the separate [T-2646 repair](../all-repairs/studies.csv).

### What changed

The unflagged score reproduces the entire original score section. All 2,071 selected rows,
76 exchanges, 14 dates and 11 listeners remain. [Direct slicing](check_history.py) checks
two history windows for both forecasts per row. All 8,284 activity values change by more
than 1e−8 from the centred version. They agree with the direct formula to within 3.3e−9
on this run. The other 15 predictors are identical. This separate implementation shares
row selection with the scorer. The synthetic self-check changes later acceleration and
introduces a missing value at the cutoff, testing both sample rates and both forecasts.

| Comparison | Published | Cut at u |
| --- | ---: | ---: |
| Largest of five, after | .2926 | .2588 |
| Largest of five, earlier control | .6902 | .6488 |
| Largest of five without 2015-03-02 | .3341 | .3643 |
| Highest after-score, nose up, z | 1.59 | 1.69 |
| Activity, z | 0.94 | 0.63 |

The [score output](cut_score.txt) uses NumPy default_rng(2), with groups of 250 rotations.
The first step needed p ≤ .01. All three steps fail. The earlier independent review got .25
with its own cutoff. The direction agrees. Leaving out 2016-05-12, the date of the unlabelled
tag, gives .027 in the 4,000-rotation omission check. This sensitivity was already known
and is separate from the primary test. Shared movement, incomplete assignments and missed
weak responses remain possible. There are no fresh encounters.
