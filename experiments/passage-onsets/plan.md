# Can the ship passages time a common disturbance at slow clicks?

28 December 2026 · @ormeilu with OpenAI Codex · exploratory coverage audit.
All inputs are spent, from main a45c25f792, checksums in [inputs.sha256](inputs.sha256).
Read the [guide](../../theories/current/slow-click-summary.md), prior results, file schemas
and example rows, including the three published pairs, before planning. No join yet.

Closest is [#3762](../clang-pair/README.md) on the same Northeast Channel recordings
as [T-2748](../../theories/current/slow-two-ways.md) and [T-2038](../../discoveries/slow-click-listeners.md).
If two hunters slow together following the rise of an independently tracked ship's
noise even **before** the first slow click from A, and the click adds no timing
information beyond their prior pace and exposure, a shared disturbance could explain
an apparent response. The reverse order with unchanged noise would challenge it.
[T-3356](../../discoveries/whales-with-the-tide.md) used the ships to orient arrays.
[T-2706](../../theories/failed/ship-passes.md) measured hourly counts in other waters.
Neither timestamps such a disturbance at the two hunters.

## Necessary condition, before measuring behavior

Can any of the three named pairs B and C in #3762 be checked using the retained ship
data? Even one contemporaneous record could support checking the method. Count
observability only. A pass cannot demonstrate a response. Failure means the
comparison is unavailable in this archive slice. No progress check, training,
reserved dates, new encounters or power to infer absence. With three dates even
three same-sign independent contrasts have one-sided sign probability 1/8.
All views stay together by deployment and UTC recording start, grouped by date at
minimum, including tails across midnight. No cross-file claims of identity.

* Use only Northeast Channel, 16 kHz four-channel AMAR511 (season 2022), AMAR700
  (2023), AMAR370 (2024), including their tails into the next calendar years.
  From [S3356A](../../SOURCES.md#s3356a-ships-near-the-northeast-channel)
  (NOAA OCM, BOEM, USCG, CC0), the linked [T-3158](../../tools/whale-north.md)
  exports gulf/ours/ships-passed and ships-heard, not gulf/all or another site.
  Use every distinct (recorder, recording) with at least one row in each. No fit,
  bearing, strength, distance, speed or clock cuts added, even failed bearings
  count toward this upper bound. These are selected passes, not complete AIS days.
  As documented, nominal days are June 1 through September 30 2022 inclusive,
  then offsets 0,3,...,120 days from June 1 of 2023 and 2024 except all selected
  June 2024 dates. Count nominal days separately from retained passage days.
* Use all three published pair file starts (20220526T142110Z, 20230817T172138Z,
  20240622T004124Z). Also loosen selection to every file with any listed slow
  row in either T-2038 bouts or [T-2986](../../tools/whale-minutes.md) slow,
  regardless of fit, edges, other species, repeated rows or available hunters.
  Start from each collection's recordings, stripping the AMAR prefix where present.
  Count each list separately and the union once per recording. Also show T-2038
  files with two or more distinct whole-file listener bearings (who=listener),
  a generous screen only. Count all rows and recording keys, missing matches,
  unique dates and exact coincidences by season. No duration or day extrapolation.
  [S-AEON and S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks) from UNH and
  JASCO via NOAA, tables by @abarsegov and @lemonleks. No raw material redistributed.
* Join by identical deployment and start to the second. Zero shift on a shared
  recording. As a positive control check all screened recordings, not only bouts.
  Contrast same UTC day and sham starts ±1200 s (one nominal duty cycle, same
  deployment). Challenge exact matching by accepting **any** retained AIS point
  from any passage on that recorder inside the recording, even without a ship
  direction. Add signed second to the listed UTC start, pad [start,start+seconds)
  at both ends by 182 s (largest absolute fitted clock plus its reported error,
  68+92 s, plus 22 s slack, not a physical bound). Use longer reported duration
  if exports differ. Give closest distance in time to an AIS point for the three
  named files. Check each outcome by independent union/intersection or SQL.
* A five-second direction or coherence is not a sound level. A position is not
  received noise. If there is a candidate, inspect measurement and source
  feasibility and commit a separate rule before any pace score. Do not select
  recipients from later activity. Array lean, mirrored headings and no compass
  preclude naive azimuth alignment. Unknown paths to each animal, missed
  overlapping clicks, echoes, recorder masking in the first half second and
  clock drift preclude a hearing inference. See [faults](../../tools/known-faults.csv).
  If unsupported, stop before a behavioral comparison. Reproduce from root
  with python3 -I experiments/passage-onsets/audit.py and check.py in that folder.
