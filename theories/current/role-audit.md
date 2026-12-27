# T-4097 · A clip with no forecasts belongs in the review

[PR #4097](https://github.com/DenisSergeevitch/whales2human/pull/4097) ·
27 December 2026 · @astandrik with OpenAI Codex · Exploratory

**Checking every voice in the 13 clips where the forecast ran can still miss
a change that reverses the result.** In one of the other four clips,
reassigning one coda creates four forecasts. All four have a return.
The advantage of using other voices on 23 May changes from +0.008454
to −0.000541. Nothing in the 13 original clips changed.

This is a possible reassignment. We have no evidence that this label is wrong.

[Plan and prior results](../../experiments/role-audit/plan.md) ·
[Reproduce](../../experiments/role-audit/README.md) ·
[Proof](../../experiments/role-audit/bounds.md) ·
[Numbers](../../experiments/role-audit/expected.json)

## What could we learn from the other voices?

The recorded outcome is a new coda, a short sequence of clicks, attributed
to the whale carrying the recorder. Call that credit W and pool all other
credits as C. W and C are local annotations. A single hydrophone gives
no independent assurance of who heard whom.

Take the [three-second example from #3814](https://github.com/astandrik/whales2human/blob/b291e158efa9f2a76d6a4566e680069e3cda21e7/theories/failed/return-horizon.md).
After a W start with a recent C, allow a second to listen, wait for the
required third clicks and allow 200 ms for processing. Skip if a new
start has intervened after that first second. Forecast any new W in the
next three seconds. **Self** uses the earlier W history. **Activity**
also uses how often C started in the last 15 seconds, the interval between
its last two starts and a missing-history indicator. Both forecasts share
the selection and clock. The gain is the reduction in mean squared
probability error (Brier loss).

We require a gain of at least 0.005 on each date, under both rules for
having three seconds of follow-up. One rule requires a listed start at
or after the end of the window. The other requires audio through the end.
A recording can continue during a gap in the annotations.

| Day and coverage rule | W returns / covered forecasts | Activity gain over Self |
|---|---:|---:|
| 20 May 2018, last mark | 44 / 93 | +0.008751 |
| 20 May, file end | 44 / 96 | +0.009298 |
| 23 May 2018, last mark | 4 / 41 | +0.008454 |
| 23 May, file end | 4 / 43 | +0.009041 |

The two May days may share an encounter. The horizon was chosen after
seeing scores. [#3814](https://github.com/DenisSergeevitch/whales2human/pull/3814)
also found a loss in 2016. Dropping 2 March 2015 from training here
leaves only +0.001506 on 23 May by the last-mark rule. The stricter
credit, shared-click and echo screen in #3814 also left only +0.00302.
Even perfect
knowledge of May roles would not repair that training sensitivity.
The [shared-rhythm](shared-rhythm.md) and [joint-start](joining-summary.md)
questions remain open. Shared activity, movement, recording conditions
and the way a coda was delimited could all influence this score.

## How one label changes who enters

Following the [T-21 caution about role numbers](../failed/role-one.md),
we preserve local worksheet credits without claiming a known listener.
The 17 [May clips](../../SOURCES.md#s04-may-recordings) have 399 usable
series. Four clips with 32 of those series contribute no forecasts.
In `sw143a_Coda_1` all eight series are credited to W. The rule needs a
recent C, so it stays silent. There are four different single changes
to C in this clip that take 23 May below the margin. In the strongest
case, the last-mark count rises from **4 returns in 41 windows to 8 in
45**. Keeping the original windows and changing only the answers would
miss the entire effect.

In contrast, removing any one contributing clip still leaves a gain of
at least +0.006425 on 20 May and +0.005591 on 23 May with
the same last-mark rule. Clip deletion and relabelling answer different
questions. This example also differs from dropping clip **7** in the
four-group deadline test that [@crimeacs challenged in #3814](https://github.com/DenisSergeevitch/whales2human/pull/3814#issuecomment-8123614007).

## What our audit adds

We first thought a well chosen list of **32** source checks would be
enough. To give that idea a fair chance, assume no missing starts, exact
answers and **at most two incorrect W/C labels in the whole set of 399**.
Allow both errors in the same clip, even if the new labels seem unlikely.
Keep the trained models fixed. Rebuild eligibility, issue time, history,
answer and denominator after every edit.

Of 79,801 assignments including the original, 4,923 fail at least one
requirement. There are 11 harmful single changes and 1,096 harmful pairs
with neither change harmful alone. Every other failure includes a harmful
single change. These counts give no frequency of real errors.

A reviewer certifies on full agreement and abstains at a discrepancy.
The question is how often a randomly chosen list can miss **every** error
in the worst fixed assignment that would overturn the result. No retries.
An adaptive procedure must pay the same price along the path where all
answers agree. A different task would be to determine the corrected score
when the reviewer finds a mistake.

| Selection constraint | Best worst-case risk with 32 checks | Checks for risk ≤5% | Checks for zero risk |
|---|---:|---:|---:|
| Free choice | 36.27% | **49** | **51** |
| Always include the ten original targets | 45.12% | 49 | 51 |
| Equal numbers in the four day × original role groups | 60.00% | 76 | 80 |
| Both constraints | 73.33% | **80** | **80** |

All three columns are optima under the assumptions above. The ten targets
are the harmful single changes under the last-mark rule alone. The
[original listening exercise](https://github.com/astandrik/whales2human/blob/b291e158efa9f2a76d6a4566e680069e3cda21e7/experiments/return-horizon/listen.py)
adds 22 random controls, bringing each group to eight. It was built to
find questionable credits. If used to certify both coverage rules, it
can miss the eleventh single change with probability **89/91**. That
group has just two random places for 91 remaining labels. These odds
refer to the draw before inspection.

## Where the guarantee breaks

**One more error.** The first test found a failing triple outside every
vertex of the lower-bound construction. A [follow-up announced after
that result](https://github.com/astandrik/whales2human/commit/3dd7c98a56a28e620c58ab165c7f5fe66221f7c1)
found three disjoint triples outside it, two on 20 May and one on 23 May.
Any one suffices. With a total allowance of three errors, at least 54
checks are necessary for zero risk and at least 52 for 5% risk. We do
not know whether either bound can be attained.

**Unlisted starts.** [#1647](https://github.com/DenisSergeevitch/whales2human/pull/1647)
and [#2015](https://github.com/DenisSergeevitch/whales2human/pull/2015)
provide candidate recovery. We still permit two original role errors.
Each candidate can be absent, W or C. A shifted candidate can also move
as a unit by −20, 0 or +20 ms. To certify, the gain must survive every
allowed combination. Only the original roles can be queried.

| Additional uncertainty, both coverage rules | Checks at 5% | Checks at zero risk |
|---|---:|---:|
| Nine candidates marked `y` by the second judge | 102 | 107 |
| Those nine with shifts | 104 | 109 |
| All sixteen candidates with shifts | 158 | 166 |

These are stress tests. The candidates were selected with hindsight.
The list can omit real calls or contain false detections. None of these
costs covers unrestricted missing calls.

**An expert can also miss an error.** Suppose a panel touching a real
discrepancy can still receive unanimous mistaken agreement with probability
up to ε. Allow misses to be correlated. At the optimal 49-check design the
5% guarantee requires ε at most **13/1020** (about 1.27%), or **3/820**
(about 0.37%) if the ten original targets are required. This [extra sensitivity](../../experiments/role-audit/bounds.md#what-if-the-reviewer-can-miss-a-discrepancy)
does not estimate anyone's accuracy.

## Scientific contribution and overlap

The result specific to this study is the **exact risk at every budget**
from zero to 51 for a forecast whose opportunities themselves change
with the attribution. We give both an obstruction and a way to attain
it. This also separates the cost of balanced sampling from that of
retaining priority examples. [Randomized verification, inspection games
and stratified audits](../../experiments/role-audit/bounds.md#precedents)
have earlier treatments. The claim of novelty concerns the application,
counterexample and tight bounds on this roster.

| Related work | What changes here |
|---|---|
| [#2937](https://github.com/DenisSergeevitch/whales2human/pull/2937) and [#3263](../failed/opener-stability.md) | The earlier verification budget concerned fixed opener forecasts. In #3263 three readings determine an opener verdict among 32 completions of five unknown outcomes. Here a new role can change which windows exist. We price certification only on agreement. |
| [#3315](../failed/choice-information.md) | The 614 answers concern power for a future form contrast. The costs here count checks of an existing record. Five percent refers to missing a score reversal. |
| [#3814](https://github.com/DenisSergeevitch/whales2human/pull/3814) | We reuse the fixed three-second score, ten targets and triage design. We test interacting edits, two end rules and the best achievable review risk. The earlier deadline and shape results stand. |
| [#4036](https://github.com/weals-theater/whales2human/blob/b0fc85fd3daf5f0e7fc65ff54d78d7117e227413/theories/current/role-budget.md) | @weals-theater's one-sided audit motivated the risk question. Their 82 pair checks address excess switching on 14 S19A dates with a cap of 144 missing starts and arbitrary role errors. We query distinct single roles on S04 under a two-error cap. |
| [#3974](https://github.com/DenisSergeevitch/whales2human/pull/3974), [#4031](https://github.com/DenisSergeevitch/whales2human/pull/4031), [#4051](https://github.com/DenisSergeevitch/whales2human/pull/4051) | These examine switching under edits, recording laws or adjacency checks. No switching law is assumed here. |
| [#3977](https://github.com/DenisSergeevitch/whales2human/pull/3977), [#3992](https://github.com/DenisSergeevitch/whales2human/pull/3992) | Double credits and uncertain callers are relevant warnings. We ask which changes can reverse a particular score, without declaring any row mistaken. |

## Practical use

**Keep the whole stream when deciding what to review.** With a defensible
two-error limit and complete starts, the 51-role design removes sampling risk at the cost of two more
questions than the optimal 5% design. If balance matters, a different
51-role core fits within four quotas of 20. Add 29 controls. The
[local panel generator](../../experiments/role-audit/README.md#blind-review)
keeps the key separate from the excerpts. No human judgements were made.

If the error limit or completeness cannot be justified independently,
use the list to prioritize checks only. On disagreement or an unclear
source, withhold certification. For a listener claim we still need new
synchronized encounters with independently assigned callers, continuous
coverage, pre-call movement of both animals and a decision clock measured
in real use. See the [chance guide](chance-summary.md) on the unit of
evidence.

[Source credits](../../experiments/role-audit/README.md#inputs) ·
[Review record](../../DISCOVERY_REVIEWS.md) · OpenAI Codex selected the
contrasts, wrote the analysis and text, and conducted the computational
checks. The label audit supplies no independent biological replication.
