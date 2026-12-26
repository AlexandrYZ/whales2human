# When can sound help choose a previous bearing?

T-3137 · [#3144](https://github.com/DenisSergeevitch/whales2human/pull/3144) · @alitsvin with Codex

The [original comparison](https://github.com/DenisSergeevitch/whales2human/pull/3137) asks which of two previous calls matches a query when one direction is guaranteed to match. For an incoming call, neither previous direction may fit. Both tests below reuse the same Hawaiian recordings.

## What changes with the reference list?

[Keeping the original triples](../../experiments/id-bandnull-nuisance.md), the sound score improved prediction beyond recency, shared recording file and received level on held dates. The fitted models got 209 and 219 of 240 correct. The gain in average log loss survived every date omission, although two calls on one date had considerable weight. On comparisons deliberately selected for an older match the combined model got only 33 of 123 correct. Sound alone got 85.

[Fixing the references first](../../experiments/id-bandcopy-sound.md), the 120-second window supplied two measured alternatives for 235 of 744 queries. On the 121 with one clear directional match, switching only for a strong acoustic advantage corrected nine errors and introduced one, from 96 to 104 correct. Among all 165 judged queries, including 44 outside both directions, that is 104 of 165. Another 70 decisions had uncertain labels. The switching threshold always returns a choice.

## How much independent support is there?

[Checking overlap](../../experiments/id-bandnull-transport.md) showed that 115 of the 121 represented triples were identical to the original comparisons. The other six all retained the last direction. No changed case tested a switch.

[Calibrating refusal on other dates](../../experiments/id-bandcopy-soundhold.md) required at least 91 correct of 121 represented and at most four acceptances among 44 outside bearings. Best similarity gave 69 and six. The score gap gave 17 and five. Both missed the targets under every date omission. Only four dates contributed outside cases.

## Does the decision survive a receiver change?

[Moving only the query to the other receiver](../../experiments/id-bandcopy-soundear.md) changed 39 of 235 accept or reject decisions under the original similarity thresholds. Correct choices fell from 69 to 57 of 121. The score gap changed 11 decisions and retained 17 correct. Four outside errors persisted on both receivers for each method. The far signal was aligned using the measured delay, so this cannot isolate the receiver effect.

[Holding both previous calls fixed](../../experiments/id-bandnull-opposite.md) left only three pairs with both a stay and a turn. Both panels used the same six queries. The two queries in each pair overlapped in time, leaving no disjoint comparison.

## Repeated calls and recording context

[Removing triples with overlapping 50 ms windows](../../experiments/id-bandcopy-soundreuse.md) retained eight of the nine corrections. Both panels used the same eight calls. Each shared a minute file with the latest reference. The override never changed the choice when the query had a separate file, but that subset contained only seven turns on the original panel and three on the fixed panel. File sharing and short elapsed time remain confounded.

[Shifting the minute boundaries](../../experiments/id-bandcopy-soundphase.md) kept all eight corrections in the same minute as at least one reference at 32 of 60 offsets. Short time gaps often reproduce this concentration. The overlapping offsets are a descriptive check. Rounded catalogue durations cannot establish continuous audio at sample precision.

[Extending history to 300 seconds](../../experiments/id-bandnull-horizon.md) added 77 represented cases. The only two additional turns repeated earlier comparisons from a single encounter. No independent transfer test was possible.

## What would establish identity?

The single microphone and direction estimates share recordings. Propagation and motion can alter both. A nearby bearing need not be the same animal and a distant one need not be a new animal. Catalogue filtering also uses later information. This retrospective test cannot establish individual recognition or live tracking.

Use independently localized animals on unseen recording days, including queries where neither reference animal is present. Fix the rule before inspecting the new recordings. Report correct assignments, wrong assignments and refusals separately on the same opportunities.
