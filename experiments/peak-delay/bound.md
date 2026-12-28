# Could a different period have saved the two-peak rule?

28 December 2026 · after seeing 36/100 and 39/111 paired switches and
0/5 matched starts under [the initial plan](plan.md), before this bound.
Keep that cohort, last confirmed peak, actual marks, interventions (even
their sizes), windows and denominators frozen. The uncertainty is whether
the median period alone explains low recovery, as a frequency limit
mattered in [T-132](../../theories/failed/pitch-delay.md).

Give the predictor both future peaks under the quarter shift. Let it pick
a *different* forecast period Q per prefix, even with that foresight.
For shifted time y at ordinal k in {1,2}, Q must be in the closed interval
[(y−L)/(k+3/8), (y−L)/(k+1/8)]. Count nonempty intersections.
Missing either peak within 20 s always fails. First allow any positive Q,
then require compatibility with the same earlier motion. Intersect
with [3,8] seconds, [d/1.2,d/0.8] per previous interval d and
[(t−L)/0.8,(t−L)/0.2]. Ignore false alarms entirely, making these upper
bounds on correct switches. If even this second ceiling is below 80%
on either date, replacing the median by any compatible period alone
cannot pass the original check. Count original failures separately as
missing future marks, first outside target band, then second outside.
Verify by checking individual candidate periods at all interval endpoints.

After checking the full [fault list](../../tools/known-faults.csv)
again, note the 37 double-wearer conflicts on 119. A row attributed
to the wearer on 119a already fails Whale > 1. No cross-tag inference.
Removing 119 entirely leaves only one date and cannot add matches.
