# T01 · Does the pitch repair change the matched comparison?

27 December 2026 · @Nafarion with OpenAI Codex. Correction to
[#2034](https://github.com/DenisSergeevitch/whales2human/pull/2034).
Before recounting, I know both the original 0/17 versus 0/17 and
[@sergey-nechaev's 0/19 versus 1/19](https://github.com/DenisSergeevitch/whales2human/pull/2034#issuecomment-8044416469)
from [#2669](../posture-audit/README.md), command 6136, also flagged
in [#3765](https://github.com/DenisSergeevitch/whales2human/pull/3765).
Use the same [minute rules, clocks, input versions and seven tag
pairs](plan.md). This exploratory audit can tell whether a depth
event changed or a different comparison minute was selected. No
new dates, animal identities, evidence about hearing or stage change.

Keep the four primary and three auxiliary dates separate. Change
only pitch in the first comparison, using the [published repair](../nose-axis/frame.py)
with its default stays, as in 6136. Heading never enters the score.
Check which exact primary pairs enter or leave, the date and gap
behind any discordance, the eight date sign assignments, matched
past and future errors, all 60 grid phases, the ambiguous listing
exclusion and the shallow departure screen. Compare raw and repaired
pairs at identical 60 s grid origins. Repeat the main count with a
separate assignment algorithm. Fail the reproduction if either
original or repaired totals disagree. Do not select a phase by score.

For sensitivity to [known faults](../../tools/known-faults.md),
also run the [common reader](../../tools/s06.md) with posture,
pressure, end of wear and compass repairs. Exclude either five-second
pitch average straddling a repair boundary as a further check.
Keep the original post-break 091 clock, S19A any-listing rule and
prior movement comparison. No roll, heading, inter-tag identity
or absence of sound inferred. Report the two directions of time
and original numbers even if the corrected comparison differs.

## Recount in [#3945](https://github.com/DenisSergeevitch/whales2human/pull/3945)

Use the [original inputs and versions](../../theories/failed/vertical-persistence.md#replay).
From the repository root, with D pointing to those files, run

```bash
set -eu
E=experiments/vertical-persistence
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -I -B "$E/pitch.py" "$D"
for script in score review reverse
do
  python -I -B experiments/posture-audit/turned.py pitch "$E/$script.py" "$D" "$PWD"
done
```

[The checker](pitch.py) uses the unchanged #2034 landmarks and
outcomes. It reads S06 with [s06.py](../../tools/s06.py) first
without repairs, then with posture alone. Only pitch enters alongside
pressure. As a sensitivity check it adds depth and wear corrections
with either sensor blamed for the reversed axis. The second assignment
uses binary variables for allowed pairs within a day. Each minute can
appear at most once. Subtract twice the day's candidate count from
each cost, enough that an extra pair beats any possible total distance
at the 1.5 limit. Require exactly the original solver's selected pairs
for each version, not just the same number.

The separate [6136 wrapper](../posture-audit/turned.py) uses
[frame.py](../nose-axis/frame.py). The pitch input is the mean of
five one-second medians, with no pitch difference taken across a
change of frame. No scored five-second pitch window straddles a
repair boundary on the original grid. The other phases below use
the same level statistic without a boundary exclusion. Neither
raw inputs nor prior plans were edited.

| Four acoustic dates, original grid | Original | Pitch repaired |
| --- | ---: | ---: |
| Splits with / without listing, before matching | 0/41 vs 37/311 | 0/41 vs 37/311 |
| Pairs on 119, 061, 090, 091 | 0, 9, 7, 1 | 0, 9, 9, 1 |
| Forward splits | 0/17 vs 0/17 | 0/19 vs 1/19 |
| Backward gaps of at least 30 m | 1/17 vs 1/17 | 1/19 vs 1/19 |
| Forward absolute error, pooled (m) | 1.73 vs 0.72 | 2.00 vs 2.83 |
| Forward error difference, equal dates (m) | +0.57 | −0.66 |
| After minus before difference, equal dates (m) | +1.93 | −0.86 |
| Joint departures, before matching | 0/19 vs 2/187 | 0/19 vs 2/195 |
| Joint departures in 16 pairs | 0 vs 1 | 0 vs 1 |

All 352 close-depth minutes keep their mark, gap change and outcome.
Eleven original matches survive, six disappear and eight enter. On
2 March 2015 (061b/c), the marked pivot at 14,220 s on the B clock
now matches 21,660 s instead of 10,260 s. The new control's depth
gap goes from 0.0693 to 35.4313 m. Its prior-motion distance to
the marked pivot is 0.21239. This is the only matched split. Without
March 2 there are none. Each of the eight date sign assignments
has the same absolute contrast. Removing repeated wearer labels
leaves all 19 matches and the 999 rotation contrasts unchanged.
Both full repair variants select the same 19 pairs. The separate
departure screen admits eight extra unmarked minutes, no losses.

On March 2, March 31 and April 1 the matched difference in change
of absolute error (after minus before, marked minus unmarked) is
−6.60, +6.21 and −2.21 m. The [criterion](plan.md#branch-check--did-stability-already-precede-the-listing)
requires negative values on every contributing date. **Post hoc**,
drop the only pair with a split, keep the others fixed and average
by date again. The two contrasts become +0.55 and +0.27 m.
This deletion diagnoses leverage. It selects by outcome and cannot
replace the primary estimate. Across 60 grid phases, the number
with any matched split changes from 21 to 28, those with smaller
forward error after a listing from 31 to 43 and those with a
negative after-minus-before contrast from 49 to 52. Phases reuse
the same dives. See [the corrected result](../../theories/failed/vertical-persistence.md).
