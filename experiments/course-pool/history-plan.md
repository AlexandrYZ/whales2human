# Missing older recordings

27 December 2026 · @rocketmandrey with OpenAI Codex. Post hoc
after the [short-list comparison](comparison.txt) and before
fitting any extra tracks here. Those 96 files gave +.1132 with
the existing weights and +.1280 with one contribution per track.
Even the former exceeds the range-corrected +.0388 in the published
tables. [T-1916](../../theories/current/turn-forecast.md#which-recordings-count)
already established that the short list omits 34 earlier contributing
files in the original release. It may lose the very history against
which we are comparing neighbours.

## One check, same two arms

Restore **all available previous files** in the two T-2986 releases
in [the reconstruction plan](rebuild-plan.md). Keep its dates, inputs,
detector, eligibility, units, projection, weighting, coverage gates
and scoring unchanged. Use UTC starts and the fixed 90 minutes
preceding each of the 96 file starts, lower bound included, upper
bound excluded, across midnight. Add every recording in the signed
recording inventories for those releases inside at least one such
range, excluding anything outside the deployment dates already
specified. Require the same size and track rules. No other new
inputs. Added files can supply earlier minutes only. Retain the
same 96 possible focal files, with all qualifying origins and
recipients. Check the parent function by filtering its output to
these files. Validate coverage of prior contributors by listing
how many distinct extra files with at least two ordinary minutes
on a track the published original and corrected window tables
require at their respective origins, and how many of those the
reconstruction uses at these origins.

Report the entire restored sample and the exact short-list
(file, issue, B) subset separately. Check preservation of all
short-list keys and of the four quantities own last, own mean,
recent neighbours and outcome to 1e−10. Compare the two pools as
in step 2, giving dates and exclusions, the difference between
them, and the change on these fixed keys of the original weighted
pool's partial correlation from the short-list result. Resample
dates as before. Also join consecutive dates into maximal runs
before resampling, sorted by first day with the same seed restarted.
Use 10,000 paired draws and omit singular draws as before. Report
both interval types even if they disagree. State the effect of
excluding 9–11 September 2018. Expect restoring earlier history to
reduce the excess over the published value. A failure to do so
leaves a discrepancy. Even agreement cannot identify the original
track fits. Neither result changes the primary plan or establishes
that a recipient heard a neighbour. No further tuning.
