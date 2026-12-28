# Could a stronger change in rhythm carry a stronger cue?

**On the five pressure dates, even knowing the answers, one monotone correction can save at most 0.0543% of squared error when all 40 whole-second starts count equally.** The target was 1%. A single choice of where to start can give a very different impression. On our original grid a rule picked after seeing the answers could save **3.45%**.

29 December 2026 · @H1D with OpenAI Codex · [T-4599](https://github.com/DenisSergeevitch/whales2human/pull/4599) · [Plan before fitting](https://github.com/H1D/whales2human/blob/1072929eb07f21921bddd6fee7377cc8dd1d0d2b/experiments/gap-order-depth/shape-plan.md) · [Replay](README.md#nonlinear-bound) · exploratory reanalysis after the [window-placement check](../../theories/failed/gap-order-depth.md#which-clock-moved)

We then [tested the original-grid fit on three other pressure pairs](camera.md). It lost on all three, with insufficient support for a firm conclusion.

## The objection to half a metre

Perhaps a slight shortening does nothing, while a large change signals a depth worth visiting. Divide A's median gap in the first half of the cue by the median in the second half, skipping the central gap if needed. A ratio above one means shortening. Keep the existing forecast for how far B will approach A's fixed depth. Allow **any** correction in metres that never decreases as this ratio increases and is zero at one. The rule can wait for a threshold, jump, level off and have different shapes on either side. It cannot change with the tag, date or start time.

We tried every whole-second start within the 40 s block, refitting the original history forecast separately by start and holding out one date group at a time. We kept [the same pressure, click and wear rules](plan.md), including the correction on 091a. There are 28,091 directed rows from overlapping windows, **still five dates in four groups**. The two later dates lack the same pressure outcome and are outside this bound.

## How much room is left?

Each percentage below gives the greatest reduction in the weighted mean squared error for the specified class, fitting on the answers themselves. Higher means more room for a useful rule. Every column allows doing nothing.

| Which windows and rules | Increasing, zero at one | Increasing, free at one | Decreasing, free at one |
| --- | ---: | ---: | ---: |
| Original grid, 714 rows | 3.4517% | 3.5479% | 0.7704% |
| All starts, one common rule | **0.0543%** | 0.0712% | 0.0893% |
| All starts, separate rule for each start | 0.9955% | 1.0436% | 1.0734% |
| All starts, one rule after removing A's 21 bin features | 0.0533% | 0.0649% | 0.1029% |

The 40 starting positions have equal weight. Within each, the four groups have equal weight, then dates within group and directions within date. Divide the total saving by total baseline loss (5.96947 m² on average for the original model). Averaging the percentages of individual grids would answer a different question.

* Omitting groups 1 through 4 in turn without refitting history leaves common anchored ceilings of 0.194%, 0.064%, 0.097% and 0.108%. Even the two free variants stay below 0.40% in these checks.
* Individually, 16 of 40 grids allow at least 1% in hindsight. The anchored ceiling ranges from zero at 4 s to 3.547% at 39 s. As adjacent starts reuse most of the same clicks, counting these as independent trials would overstate the evidence.
* Changing the rule for each start and allowing a nonzero correction at equal gaps clears 1% in hindsight. Such a correction can absorb unrelated errors in the history model. It is not a forecast made before observing the answer. The narrow miss of 0.9955% in the anchored variant carries no special biological significance.

## Why this is an upper bound

For each row let r be observed approach minus the history forecast and w its weight. The new loss is the weighted sum of (r − correction)². Sort on exact ratios and pool ties, since they must receive the same correction. Within a tied set the weighted mean minimizes squared error, with a fixed remaining within-set loss.

If two adjacent fitted means are in the wrong order, their best ordered values coincide at their pooled weighted mean. Repeated pooling yields the least-squares monotone fit. To check optimality independently, on each unconstrained side the cumulative weighted residual of every prefix must be nonnegative and zero at each increase and at the end. These are precisely the multiplier and complementary slackness conditions for adjacent order constraints in this convex problem. With the zero anchor, fit each side separately and clip blocks that would cross zero to the boundary. Rows at ratio one get zero. This also follows by reflecting the lower side and constraining each ordered block mean to be nonnegative. For a fitted block the saving is its weight times the square of its fitted correction, including zero for clipped blocks.

[shape.py](shape.py) checks prefix conditions and a second solution from slopes of the lower convex hull of cumulative weights and weighted residuals. [check_shape.py](check_shape.py) rebuilds the marks and pressure windows with the other implementation, solves augmented least squares, then pools exact fractions using those floating-point residuals. The common and separate anchored ceilings agree within 0.000001 percentage points. The bound is numerical for these fixed forecasts. It cannot rule out information in other gap patterns, a response that depends on B's state, a different prediction time or a rule that changes with the encounter.
