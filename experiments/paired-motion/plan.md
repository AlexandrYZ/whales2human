# Does the sound of one dolphin improve a forecast of its partner's movement?

27 December 2026 · Performed by: @weals-theater with OpenAI Codex.

## What this checks

In [@lazarevtill's #429](https://github.com/DenisSergeevitch/whales2human/pull/429)
the listener's earlier movement challenged an apparent dip after
a call. [#300](https://github.com/DenisSergeevitch/whales2human/pull/300)
showed how earlier activity could substitute for a current cue.
Here we transfer those controls to a different species, with one
tag per member of a dolphin alliance. No shared encounters with
either whale study. [@aklto's #3474](https://github.com/DenisSergeevitch/whales2human/pull/3474)
found the archive and read metadata only. The original paper
associates pulse modulation rate with the **caller's simultaneous**
movement. We ask about the **partner's next complete interval**,
given both animals' movement up to the end of the measured sound
interval. Compare with the same prediction in reversed time.

This is a method check. A transfer could justify retaining an
acoustic feature in a future two-tag comparison. Neither direction
of the result can settle a sperm whale discovery or any claim
of understanding, hearing, response, or absence of response.
The [source and timing concerns](../../theories/current/shared-rhythm.md)
apply here too.

## Inputs and knowledge before scoring

Use only [S-DOLPHIN-2TAG](../../SOURCES.md#s-dolphin-2tag-two-tags-at-once-on-sarasota-dolphins),
Marco Casoli (2022), [second study with both tags](https://doi.org/10.6084/m9.figshare.16920577),
[file 31311088](https://ndownloader.figshare.com/files/31311088).
DataCite and Figshare OAI-PMH report CC BY 4.0. The article API's
licence object is blank. The downloaded workbook matches the listed
MD5 09197b3aca60cc47150f946e73b1073f and SHA-256
0168ccd1aefaeb639f349be4db977dc1b4322ef0dc93e7b3e86efcb92a59fbf9.
Read the cached cells in sheet case_study_two as XML. Do not execute
connections or refresh queries. Use links, code and aggregate scores
only. Before this plan, checked metadata, licence, digest, sheet name
and column headers. No observation rows or partner scores examined.

Credit [Casoli, Johnson, McHugh, Wells and Tyack (2022)](https://doi.org/10.1007/s00265-022-03154-0)
and the Sarasota field team for recording, attribution and processing.
The article, including simultaneous focal activity results, context,
published counts of 0.1 s acoustic windows and Table 1, is known.
Four interactions of adult male common bottlenose dolphins. IDs
1 and 4 have the same focal male FB276 on 9 May 2012 and 6 May 2014.
ID 2 has FB20 on 7 May 2012 and ID 3 FB164 on 11 May 2017.
Chases were reported in 3 and 4. The first interaction was close
to release. The other animals can recur, including alliance partners
who are unnamed here. Do not assume four independent animals.
The companion dataset on a female and her calf is excluded because
its sound attribution groups the two untagged males.

The authors used angle of arrival on the focal tag and relative
level across tags to assign sounds. Transitions in angle, errors
in the assignment, reflections, partner audibility, clock drift,
filter delays and exact direct arrivals cannot be checked from this
workbook. High signal-to-noise selection and selection of vocal
interactions can depend on movement. A missing acoustic measurement
is never assumed to mean silence. A valid row refers only to the
published attribution and measured feature, without claiming the
partner heard it. No use of exact positions or private data.

## Frozen comparison

Use the listed 2 s intervals, ordered by time within interaction.
Do not bridge intervals separated by other than 2 s (tolerance
0.001 s). Stop to investigate duplicate times, ambiguous identity
mapping, mismatched digest or unknown columns. Missing, blank or
nonfinite cells are unavailable. Use all intervals with finite
modulation rate and temporal occupancy values, including zero.
Require finite movement for both animals at each predictor interval.
The six values are absolute changes in pointing angle and roll,
and vectorial dynamic body acceleration (VeDBA, g) on each tag.
Use reported values. Do not fill missing movements.

Let i denote a measured sound interval and B the second tag, A
the focal male. At the end of i predict **B's mean VeDBA in i+1**.
The same-bin motion of either wearer might already contain a
response. Conditioning on it asks about incremental predictive
value only. This is a retrospective forecast of a tabulated
quantity. It does not imply the processed columns were available
online. The exact placement of sound within i is unknown.

Use three nested models and a persistence comparison.

1. Repeat B's current VeDBA.
2. Use B's three movement values in i−1 and i, the current
   temporal occupancy, and an indicator and rate for a finite
   modulation measurement in i−1. Fill only a missing previous
   rate with zero alongside its indicator.
3. Add A's three movement values in i−1 and i. This is the primary
   baseline. Every scored interval already has measured sound.
4. Add the current modulation rate. This is the tested forecast.

Fit linear ridge regressions in training interactions only. Give
each training date equal total weight and each eligible row on a
date the same weight. Scale all predictor columns to weighted
training mean zero and variance one, setting columns with SD below
1e−12 to zero. Leave the outcome in g and the intercept unpenalized.
Minimize weighted mean squared error plus 0.1 times the sum of
squared slopes. No clipping, tuning or fitting on a test interaction.
Use leave-one-focal-male-out folds {1,4}, {2}, {3}. Also report
the primary comparison leaving out only the test date to reveal
possible reuse. These are separate comparisons.

Require only known predictors when forming a prediction. Report
available measurements and losses to missing history, future and
other required movement separately by date. Compare all models
on the same rows. For the primary evaluation require the previous,
current and next intervals to be consecutive with complete movement.
This post-cutoff completeness requirement also permits the reversed
comparison. Do not choose the current rows on any value of future
movement. Report whether requiring coverage beyond the single target
value excluded otherwise scorable forecasts. Require at least six
primary rows per date and all four dates, otherwise report
insufficient support and keep descriptive counts.

## Three ways to challenge a transfer

- Score each model by mean squared error within each date and
  average the four date scores equally. Give root mean squared
  errors in g as well. Require the current rate to reduce the
  primary baseline's mean squared error by at least 5% overall
  and improve strictly on at least three dates. Require a positive
  pooled improvement after omitting any one date's held-out
  errors, and separately after omitting both FB276 dates. No
  refitting for these omissions. Zero baseline error is inconclusive.
  Five percent is a design threshold to avoid retaining a new
  predictor for a negligible gain, with no biological interpretation.
- Repeat all fits and predictions backwards on the same centers.
  Predict i−1 from i and i+1 using previous-in-reverse acoustic
  history from i+1. Require the forward proportional improvement
  to exceed the reversed improvement. Also report the forward
  result targeting i+2 with one whole intervening 2 s interval,
  retaining original predictors and requiring continuous complete
  movement through i+2. A sensitivity, outside the decision.
- At evaluation rotate the current rates over eligible centers
  within each held-out date by every possible nonzero cyclic shift.
  Keep the fitted models, all other features, the placement of
  measured intervals and the outcome fixed. This preserves order
  in the list of opportunities. Their irregular spacing can change.
  Require the aligned extended model to beat its average shifted
  error on at least three dates. Report the rank with ties included
  among shifts as good as aligned, without an exchangeability claim.

Require all three checks for a descriptive transfer. Otherwise
record which predictions fail. As a context check report within-date
ordinary least-squares slopes of current focal VeDBA on current
rate (g/kHz) with an intercept on primary centers. This checks
the direction of a known association with different conditioning
and selection than the authors' GEE. It is not a new paper claim.

## What could this study detect?

There are at most three separate focal identities. Even with
independence and fair signs, three strict wins would occur with
probability 1/8. This precludes a one-sided 5% sign test. No absence
of a listener response can be inferred. Instead check sensitivity
of this descriptive forecast rule conditional on the published
recording, selection and masks. Simulate 1,000 whole four-date
panels in interaction ID and time order using NumPy PCG64(4293474)
standard normal innovations. Keep A, B's angles and the acoustic
sequence fixed. Replace B's whole available VeDBA sequence. Within
a continuous run generate

    B[i] = max(0, .1 + .5(B[i−1]−.1) + .2(A[i−1]−.1)
                    + beta * measured_rate[i−1]/1000 + .02 Z[i]).

Here A in the equation means A's VeDBA. Start each run at
max(0, .1+.02 Z[i]) after a gap or missing previous A or B
VeDBA. Preserve missing B and draw one innovation per row regardless.
Use zero direct term for an unmeasured previous modulation rate.
Use the same innovations for beta = 0, .125 and .25 g/kHz. The
largest scale comes from the paper's simultaneous focal association,
an illustrative benchmark. Repeat the full primary decision with
reversed fits, omissions and rotations. Report pass and unsupported
counts over all replicates and Wilson 95% Monte Carlo intervals.
Also repeat the .25 scenario dropping the most populated test
interaction (lowest ID on ties) as a support stress. The four-date
rule then necessarily abstains. Report the remaining per-date
forward gains averaged over replicates after refitting on the
remaining dates, together with the fraction improving on all three.

Simulations are conditional stress tests. They cannot establish
real calibration, detection reliability or an effect size.
Interpret real failure as a failure of this prediction only.
Check the source parsing, split and primary gains independently,
and verify that changing later values leaves a fixed fold's
current forecast unchanged. From the project root use
`python3 -I experiments/paired-motion/score.py ../case2.xlsx`
and `python3 -I experiments/paired-motion/check.py ../case2.xlsx`
with Python 3.12 and NumPy. Preserve adverse results and any
post-plan changes.
