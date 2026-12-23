# A whale's click pace did not tell that its first feeding buzz of the dive was near

**Failed (Stage 3 Caller, "held" not passed).** Before a whale's first buzz of a hunting dive, a shorter gap between its own usual clicks went with an earlier first buzz on the tags used to fit the rule.
On 36 later tags (29 dates, 2014–2021) adding the gap to a depth-and-descent model made the forecast slightly **worse**:
log loss 0.34949 against 0.34714 nats per point, gain −0.0024 (95% date interval −0.0060 to +0.0015). 2 of 3 sites lost, and so did the version with a 30 s lead.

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
| Tags · dates · hunts | 12 · 9 · 133 | 36 · 29 · 700 |
| Risk-set points · first-buzz events | 6,744 · 747 | 30,832 · 3,743 |
| Slope of log gap (per log unit) | −1.51 | −0.78 if refitted on held-out (exploratory) |
| Gain F − R, nats per point | +0.010 in sample | **−0.0024** (−0.0060 to +0.0015) |

| Held-out site | Points | Gain, 10–70 s | Gain, 30–90 s |
|---|---|---|---|
| Norway (27 tags) | 27,510 | −0.0002 | −0.0013 |
| Dominica (5 tags, 2017–18) | 1,037 | −0.0041 | +0.0033 |
| Azores (4 tags, 2021) | 2,285 | −0.0269 | −0.0222 |

Pass rule: development slope negative (yes); held-out gain above zero with the date interval above zero (no); gain in 2 of 3 sites (no, 0 of 3); gain with a 30 s lead (no, −0.0027). **Not held.**
13 of 29 held-out dates improved. Dropping any one date leaves the gain between −0.0030 and −0.0017.
3,743 events in 30,832 points (12%), 2,998 points abstained for want of 5 usual gaps or a click 30–60 s earlier. 785 of 833 hunts had a buzz.

## Counterexamples and what the extra checks say

- **Azores 2021** is the clearest loss: its whales click faster overall (median gap 0.54 s against 0.78 s in Norway). One possible reason, not tested: a slope learned mostly at slower paces reads every fast-clicking Azores whale as ready to buzz.
- A pace taken **relative to the whale's own earlier gaps in the hunt** (exploratory, after the verdict) did worse (−0.0086, interval −0.014 to −0.004).
- On held-out data the gap does carry a little information when refitted there (in-sample gain +0.002 nats), less than a quarter of what the development tags showed. A gap from 60–90 s earlier did as well as the current one (+0.0017, not voting), which argues against a sharp approach signal.
- On development, leaving one site out gave large gains (Kaikoura +0.20, Norway +0.13): the rival was poorly calibrated across development sites, and the cue partly stood in for site.

## Limits

- **Is a usual click a "call"?** Stage 3 asks whether a sound forecasts its maker's next act. Echolocation clicks qualify as the caller's sounds, but the maintainer may count only social calls; with a failure this does not change the bar.
- Buzz marks in this table come from detectors and teams that differ by site. Most Dominica 2014–16 tags and many others list no buzzes and were left out (tag rule: ≥3 hunts, median ≥4 buzzes).
- Depth is known only at clicks. Elapsed time runs from the first click, not from the dive's start.
- Norway supplies 89% of held-out points; paired tags of one date move together in the bootstrap, but two tags on one whale are not merged beyond that.
- All dates were used before for other questions (T-1229, T-1387, scan-step, feed-and-stay, pressure-time and others), none on this relation.

## Next

A within-site test (fit and score inside Norway 2016–2019 by date) would ask whether the pace-to-buzz link exists once site-level pace is held fixed; on this evidence the gain would be small.
