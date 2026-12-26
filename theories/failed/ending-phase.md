# The previous call did not improve the slowdown ranking

T-3610 · 26 December 2026 · @madf12 with OpenAI Codex · [PR #3610](https://github.com/DenisSergeevitch/whales2human/pull/3610)

A coda is a short series of clicks. When two five-click codas shared
an ending class, **the other tag's recent movement picked the larger
slowdown 71.52% of the time. Adding the previous coda's ending scored
71.25%.** Moving those endings to nearby calls averaged 71.55%.
Retire this forecast on these records. Only one date could distinguish
different orders of the endings. Whether a whale responded is unresolved.

## What did the earlier gain depend on?

[T-2989](../current/paired-increment.md) asked which of two occasions
would see a greater loss of vertical progress over the next five seconds.
A's ending was called stretched when the last gap exceeded the one
before it on both tags. At one second after the current coda on B
(rounded down to a tenth), rank by B's change in progress over the
last two five-second windows. Add 10 cm of predicted braking if A's
**previous** coda was stretched. Positive braking can include reversal.
This is a comparison of annotated events, with no steering or hearing
inferred. See the [movement guide](../current/listener-summary.md).

We reproduced the earlier comparison. But requiring different previous
endings selects pairs using the cue being tested. To keep the comparisons
fixed while shifting the cue, include all eligible pairs. Then also match
the current ending so it cannot distinguish the two occasions.

| Which pairs count? | Pairs | Movement | Add previous ending | Mean after shifting |
| --- | ---: | ---: | ---: | ---: |
| Different previous endings, as in T-2989 | 288 | 71.19% | 73.04% | — |
| All eligible pairs | 780 | 70.14% | 70.63% | 70.49% |
| Same current ending, planned comparison | 474 | 71.52% | 71.25% | 71.55% |

These scores weight recording dates equally. They answer different
questions. Equal previous endings cannot change a ranking. Including
them dilutes the original gain. Matching current endings also removed
**all three April fixes**. They were three comparisons of a single
stretched current call (S19A B line 2743) against unstretched current
calls (2706, 2754, 2761). This does not show that the current ending
caused the movement.

## Could a run of similar calls do as well?

Break a sequence when consecutive linked calls overlap, fail to advance
or start more than ten seconds apart on either clock. Within each run
and current ending class, move the previous-ending labels in a circle.
Try all offsets, including zero, independently for each list. This
keeps local counts of transitions, the order within each list, all
movements and all comparisons. It can break the full sequence. It is
a timing control, unavailable as a live prediction.

| B recording date | Calls used | Movement correct | Adjusted correct | Fixed / spoiled | Within 10 cm | Rankings that can vary with shifts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2015-03-19 | 0 | — | — | — | — | — |
| 2015-03-31 | 53 | 185/284 | 185/284 | 4 / 4 | 37 | 9 |
| 2015-04-01 | 32 | 148/190 | 147/190 | 0 / 1 | 31 | 0 |

Only nine of 474 rankings could change **across shifts**. Of the nine
rankings changed **by the bonus** only four could vary across shifts.
On March 31, 132 of 144 combinations of offsets on nonconstant lists
touching close comparisons tied or beat the real order. On April 1
the score was fixed. These fractions describe the alternatives, without
assuming random order in nature. The two dates could give at best
a one-sided sign fraction of 1/4. The planned two-point gain failed.
There were too few informative dates to judge a general timing effect.

The following S19A line pairs on B account for every change. On 090b,
2407/2537, 2478/2570, 2478/2573 and 2529/2537 improved. The errors were
2415 against each of 2508, 2509 and 2510, then 2537/2543. On 091b,
2725/2745 worsened. For example, movement put 2415 ahead of 2508 by
just 2.76 mm. The previous stretch gave 2508 the bonus, but 2415
actually lost 1.117 m more progress.

## What survives attempts to break it?

* Removing one of 33 runs at a time gave gains from −0.724 to +0.349
  percentage points over movement. The advantage over shifted endings
  remained negative throughout (−0.427 to −0.033 points). Omitting
  April leaves zero gain over movement, omitting March 31 leaves
  −0.526 points. March 19 supplied no eligible comparison.
* Removing runs reaching either known time skip removed all 11 April
  runs. The two-date test then lacked support. Only March 31 remained
  scoreable, with 185/284 correct both ways.
* [Follow-up planned after the main result](../../experiments/ending-phase/competing.md)
  ([commit 8a1befe](https://github.com/DenisSergeevitch/whales2human/pull/3610/commits/8a1befe40cee20aed3418a446744811e9a56fe56)).
  A click may be [listed twice](../current/second-voice.md). Across
  1,115 rows, 167 had a mark within 1 ms of another row on the same
  tag. All rows had usable counts. Removing cases touching one of these
  rows on either tag dropped 7/30 stretched and 11/60 other previous
  endings. Both fixes involving 2478 disappeared. March fell from
  107 to 105 correct out of 170 and April from 99 to 98 out of 131.
  The adjusted score was 68.29% against 69.26% for movement, two fixes
  and five errors. Proximity alone does not prove a duplicate.

## What was observed?

We reused Dominica Sperm Whale Project recordings via Assayag, Gero,
Paradise and Diamant's [S19A annotations](../../SOURCES.md#s19a-retagged-deployment)
and Jacobs et al.'s [S06 v2 pressure records](../../SOURCES.md#s06-depth-and-posture).
All views of a date, including S01, are one previously studied group.
There is no training set or new encounter. The [plan](../../experiments/ending-phase/plan.md)
at [6681106](https://github.com/DenisSergeevitch/whales2human/pull/3610/commits/6681106eb9cc1ba20a7e0a5bc51f9d2009ff70b4)
lists the six tags, intervals, clock offsets, source checks and scoring rules.

Of 276 matches by click count and intervals, 31 missed the clock window.
Of 245 remaining, 107 failed role checks, four had disputed credits and
11 had other counts. All 123 five-click links passed history, follow-up
and ending agreement checks. Six first links and 27 distant starts
left 90 cases in 26 runs with forecasts. Within each B tag we excluded
552 opposite-direction comparisons, then 46 overlapping targets and
306 unlike current endings. Of the remaining 474, 144 had different
previous endings. Reuse of the same 85 calls makes these comparisons
dependent.

A has a wearer credit and B a nonwearer mark for the same apparent
sound. Matching uses the full record. Pressure through the forecast
tick suffices for the movement terms. These labels cannot authenticate
two voices, direct arrivals or hearing. Missing calls, movement already
under way, clock errors and shared dive conditions are still possible.
A separate reconstruction from the source files used integer clock
units, scalar depth medians and rational credits. It agreed on the
links, changes, rotation means, tails and follow-up scores. This checks
calculation on the same data.

[Replay the analysis](../../experiments/README.md#previous-ending-order).
For a new test, seek synchronized tags on independently identified
whales with direct arrivals, continuous pressure and repeated switches
of the previous ending while the current ending stays alike. Check
before scoring that several independent dives actually admit different
rankings under shifts. Compare movement before the first arrival as
well as at the decision time.
