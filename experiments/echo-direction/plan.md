# Diving or rising from the drift of an echo: rules

**Exploratory.** Parts 1, 2 and the Gulf share were written locally on 24 December 2026 before their scores, not published beforehand. We had already compared these delays with depth ([T-2753](https://github.com/DenisSergeevitch/whales2human/pull/2753)). What was added after the first scores is named below. We did not know [T-2639](../../theories/current/pacific-fast-start.md), which uses the same reading of direction, until all scores were done.

**Data:** [S-AZORES-ECHO](../../SOURCES.md#s-azores-echo-surface-returns-and-pressure), tag sw17_196a, one sperm whale, 27 dives, three files of [Zenodo 3981161](https://zenodo.org/records/3981161) with the MD5 sums in [check.py](check.py). Gulf: [S1812G](../../SOURCES.md#s1812g-gulf-receivers), 184 echo lines in [gulf_lines.csv](gulf_lines.csv).

**Slope**, everywhere: the median slope over all pairs of points more than a quarter of the piece apart in time.

1. **On the tag.** The marked `surface` and `bottom` echoes, all tracks of a dive together, cut in pieces of 30 s from the first mark. Kept: 8 marks or more, spread over 10 s or more, depth known at each. Prediction: a surface delay grows and a seabed delay shrinks when the whale dives. Scored where the tag moves .3 m/s or more up or down. Pass: 95% right, with at least 10 pieces each way. Control: the same drift against another scored piece of the same dive, 200 draws.
2. **Far hydrophone, model.** Pieces of 60 s from the start of each dive with 20 or more `CLreg` clicks and depth known throughout. The whale is placed .5 to 15 km from a hydrophone 1,390 m under the surface. It keeps its real depth and swims level in one random direction at one random speed from 0 to 2 m/s. Straight rays at 1,500 m/s, exact path lengths. Usable where the sign is right in 90%.
   - Added after the first scores: the hardest case (dives of .3 to .6 m/s, 2 m/s straight toward or away, the worse of the two), and the route by the seabed (10 m under the hydrophone) and then the surface.
   - Planned and dropped: a lower limit on the drift. The rule chose no limit.
3. **Gulf lines.** Echo lines of [T-2730](https://github.com/DenisSergeevitch/whales2human/pull/2730) (rules there, steps 1 to 6) with under 12 sharp sounds a second. Left out: days kept for another test, and deployment dep03_s1, whose listed depth does not fit its position. Drift and delay of each line, and the median gap between clicks up to 3 s apart.
   - Added after the first scores: a line counts only if its median delay is under the earliest possible seabed-then-surface arrival (column `earliest_seabed_route_ms`: the smallest over curved and straight rays, 15 and 20 km, flat seabed), and if every third click, taken as three separate sets, gives the same sign.
   - Range: 95%, recording days drawn again.

**What would count against it:** a wrong sign on the tag in more than 5% of moving pieces, or a level swimmer that turns the sign at usual distances.
