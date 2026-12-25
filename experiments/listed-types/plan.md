# Plan · Do three verdicts hold with the types listed in the table?

Written on 25 December 2026 before any of these runs. @makifag with Claude Opus 5.6.

**Why.** Our tests T-1560, T-1530 and T-1752 named a call by a rhythm rule of our own. [T-2742](../../theories/current/setting-dive.md#what-else-hangs-on-this-rule-of-kinds) found that it mixes quick `5R1` with `1+1+3`, repaired only that, and reported that no verdict changed. For T-2265, which used the same rule, @solucas1 went on to the types listed in the table, and there [the answer did not stay](../../theories/failed/memory-or-dive.md#correction-the-kinds-were-mixed). We owe our own three the same step.

**How.** The three programs run unchanged except for the name of a call. It comes from `guy_coda_type` of [S19A](../../SOURCES.md#s19a-retagged-deployment). Calls of the dialogue table are found there by their gaps, each within 2 ms. About 98% are found. The others keep the old name with a question mark. As a second list, `decision_tree_coda_type`.

**What counts.** The rules of the old plans, on the first list. T-1560: "mostly setting" if the upper end of the share is below .5. T-1530: P1 and P2 hold with p < .05 over dates. P3 and P4 need p < .05 against 100 rotations. T-1752: p < .05 over all pairs.

**Seen before.** The results with our rule and with the split. For T-1530 and T-1752 nothing with listed types.

**Prediction.** T-1560 and P1 stay. P2, that the habit reaches past the last call, stays but shrinks below the +.182 bits of the split. P3, P4 and T-1752 stay not shown.
