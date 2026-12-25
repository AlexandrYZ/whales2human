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
