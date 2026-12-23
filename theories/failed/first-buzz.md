# A frozen click-pace rule did not forecast a whale's first feeding buzz of the dive on later tags

**Failed (Stage 3 Caller, "held" not passed).** Before a whale's first buzz of a hunting dive, a shorter gap between its own usual clicks went with an earlier first buzz on the tags used to fit the rule.
On 36 later tags (29 dates, 2014–2021; 643 hunts with a first buzz) adding the gap to a depth-and-descent model made the forecast slightly **worse**:
log loss 0.34949 against 0.34714 nats per point, gain −0.0024 (95% date interval −0.0060 to +0.0015). All 3 held-out sites lost, and so did the version with a 30 s lead.
What failed is the transfer of one frozen fit from 12 development tags; a link refitted within a site is not ruled out (see below).

@aklto · PR to be numbered. Question, plan, scorer and report by Claude (Opus 5.5) through Claude Code.
[Plan, committed before any outcome](../../experiments/first-buzz/plan.md) · [scorer](../../experiments/first-buzz/score.py) · [independent recount](../../experiments/first-buzz/recount.py) · [output](../../experiments/first-buzz/output.txt) · [replay](../../experiments/README.md#first-buzz).
About one whale's own sounds and its own next action. It says nothing about listeners or meaning.

## What was asked

A hunting sperm whale clicks about once or twice a second while it searches, then makes a buzz, a fast run of clicks, as it closes in on prey.
The gap between usual clicks is thought to follow the range the whale is inspecting, so a whale that has found a prey layer might shorten its gaps before its first attempt.
At every 10 s in a dive before the first buzz we forecast whether that buzz starts in the next minute (10 to 70 s ahead), once with depth, vertical speed, time since the first click, the depth of that click and the greatest depth so far (rival R), once with the log median usual gap of the last 30 s added (F).
Both were fitted on the 12 qualifying tags of 2001–2013 and scored once on the 36 of 2014–2021.

## Result

Data: S429C click times and depths ([source](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)). A buzz is ten or more gaps in a row under 0.1 s (T-1387's rule).

| | Development (2001–2013) | Held out (2014–2021) |
|---|---|---|
| Tags · dates · hunts in the risk set | 12 · 9 · 133 | 36 · 29 · 691 |
| Hunts with a first buzz in the risk set (events) | 126 | 643 |
| Grid points · positive points · abstained | 6,744 · 747 · 220 | 30,832 · 3,743 · 2,778 |
| Slope of log gap (per log unit) | −1.51 | −0.78 if refitted on held-out (exploratory) |
| Gain F − R, nats per point | +0.010 in sample | **−0.0024** (−0.0060 to +0.0015) |

One first buzz is positive at up to six grid points 10 s apart, so the events are hunts, not positive points. Dates are the resampling unit.

| Held-out site | Points | Gain, 10–70 s | Gain, 30–90 s |
|---|---|---|---|
| Norway (27 tags) | 27,510 | −0.0002 | −0.0013 |
| Dominica (5 tags, 2017–18) | 1,037 | −0.0041 | +0.0033 |
| Azores (4 tags, 2021) | 2,285 | −0.0269 | −0.0222 |

Pass rule: development slope negative (yes); held-out gain above zero with the date interval above zero (no); gain in 2 of 3 sites (no, 0 of 3); gain with a 30 s lead (no, −0.0027). **Not held.**
13 of 29 held-out dates improved. Dropping any one date leaves the gain between −0.0030 and −0.0017. An independent recount (separate code, same inputs) gives the same gains to 5 decimals and the same verdict.

## Counterexamples and what the extra checks say

- **Azores 2021** is the clearest loss. Its whales click faster overall (median gap 0.54 s against 0.78 s in Norway). One possible reason, not tested: a slope learned mostly at slower paces reads every fast-clicking Azores whale as ready to buzz.
- A pace taken **relative to the whale's own earlier gaps in the hunt** (exploratory, after the verdict) did worse (−0.0086, interval −0.014 to −0.004).
- Refitted on the held-out data themselves, the gap adds only +0.002 nats in sample, about a fifth of the development figure.
- On development, leaving one site out gave large gains (Kaikoura +0.20, Mediterranean +0.008, Norway +0.13). These dwarf the held-out effect, so calibration of the rival across sites, not the cue, dominates what a 12-tag fit can carry; whether the cue stood in for site was not tested.
- *Post hoc after review:* on the same 27,302 held-out rows, a gap from 60–90 s earlier scored **better** than the current one (+0.0017, interval −0.0015 to +0.0054, against −0.0037, interval −0.0077 to −0.0001). The current window seems to hurt, not just fail to help; we did not test why.
- *Post hoc after review:* grouping held-out dates into 6 site-years (adjacent days may be the same animals) gives −0.0024, interval −0.0116 to +0.0000.
- *Post hoc after review:* 23 of the 36 held-out tags (and 2 development tags) are absent from the source's tag list and were assigned to Norway by us. Labelled "unlisted" instead, they gain +0.00001 and the 3 listed sites all lose. Removed altogether (23 listed tags left, 10 development and 13 held out, development refitted), the gain is −0.052 (−0.078 to −0.029).

## Limits

- **Is a usual click a "call"?** Stage 3 asks whether a sound forecasts its maker's next act. Echolocation clicks are the caller's sounds, but the maintainer may count only social calls; with a failure this does not change the bar.
- **Site labels.** Tags missing from the tag list were assigned to Norway from their year and day numbers; the source documents this only for the 241 series. Dominica 2016 tags share day numbers with Norway ones.
- **Selection.** Buzz marks come from detectors and teams that differ by site. Tags without enough buzz marks (most Dominica 2014–16) were left out (≥3 hunts, median ≥4 buzzes, adapted from T-1387 without further justification). The risk set stops 10 s before the first buzz, while hunts without a buzz run to their end; this applies equally to R and F.
- Depth is known only at clicks. Elapsed time runs from the first click, not from the dive's start.
- Norway supplies 89% of held-out points. The 21 Norway dates are runs of nearby days and may share animals; the date bootstrap then understates uncertainty (the site-year version above is wider). Two tags on one whale are grouped only when they share a date.
- Abstention (fewer than 5 usual gaps in the 30 s window) may remove points with the densest pre-buzz clicking; we did not split abstentions by outcome.
- All dates were used before for other questions (T-1229, T-1387, scan-step, feed-and-stay, pressure-time and others), none on this relation.

## Next

A within-site test (fit and score inside Norway 2016–2019 by campaign) would ask whether the pace-to-buzz link exists once site-level pace is held fixed; on this evidence any gain would be small. The stale-window result suggests looking at the 30 s just before the forecast separately.
