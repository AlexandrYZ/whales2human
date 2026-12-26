# Which forecasts account for the apparent gain?

26 December 2026 · [T-3357](https://github.com/DenisSergeevitch/whales2human/pull/3357) · @EugenDeSavoyen with OpenAI Codex

**After scoring.** The [frozen forecast](plan.md) beat both baselines on [225 opportunities](output.txt). The [separate reconstruction](check.txt) agreed. The decision was **inconclusive**. Of the seven deletions, only dropping the *smallest* block (10 April 2015, one early, three late) reversed the gain. Excluding A already rising also reversed it. This motivates an accounting check of the influence of unequal case weights. Keep the decision, thresholds, forecasts and full scores. No new test sample or search for a different predictor.

1. For the four cases show B's within-tag ordinal, A's movement flag, order, earlier B rise, context, step, outcome and original weighted contributions to the two apparent advantages (context loss minus step loss and within-bout rotation loss minus step loss). Count the switchable cases. Compare the largest weight to the median. Show the largest absolute single contribution overall, and the sum of the others with their **original** weights. This leaves an unbalanced sample and is only an accounting identity.
2. Hold predictions fixed. Compare the planned mean with an equal share for each forecast, each B bout, and each block without sign balancing (equal forecasts within each unit). Also remove block 7 with the remaining weights rescaled to one, and compare with its planned full refit. This separates reweighting from retraining.
3. For each preplanned sensitivity match the same B tag, issue time and A tag to the primary run. On that intersection reproduce the original sign-then-block weighting from scratch (single-sign blocks receive zero). Keep those weights as we substitute first the sensitivity signs, then its fitted context. Compare signed residual means in metres with the full sensitivity including its actual weights and additional cases. This shows whether the collapse is visible on the common forecasts alone. No inference about the cause of any difference.

Run `python -I experiments/gaps-before-climb/diagnostics.py "$D"` with the same external input directory. Report all rows of these summaries even if the change of weights helps.

## Trace the most influential case

26 December 2026 · After the [weight calculation](diagnostics.txt). The case with the largest absolute contribution was the first scored forecast for B = `sw15_100a`. Its earlier, disjoint two-minute descent was 126 m. Was the new outcome a reversal or part of a descent already under way? Use the same pressure bins and tag clocks to describe this one case before drawing conclusions. No new score.

* Give A's two completed-gap totals and A's net rise over that window. Report B's net rises in the last 120, 60 and 20 s before issue. In each of three spans count rising, level and falling ten-second increments on B and give their range. Use [−260,−140], [−130,0] and [0,120] s relative to issue. The middle span covers A's entire window on this pair's integer clock plus the 10 s buffer. Include the net change over the 10 s just before that window.
* Locate the same B time and A in each planned run and report its weight, sign and weighted saving or the reason it is absent. Derive the pressure trace directly from the pinned S06 samples as a cross-check. This trace was chosen for influence after seeing the scores. It cannot estimate a response rate.
