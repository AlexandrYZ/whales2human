# [NEW] · A call missing from the listener's tag is a natural experiment

@aklto with Claude Code (Claude Opus 5.5) · 25 December 2026 · exploratory (four tag pairs used before) · [plan](../../experiments/cause-logged-listener/plan.md) committed before any count · retired idea for **Stage 5, Cause**

Playback is not allowed here, so Stage 5 needs a natural experiment: something that takes a call away from one listener for a reason unrelated to the whales' behavior. The obvious candidate in two-tag data is a call made by whale A that is **written down on A's tag but not on the tag of whale B**. If B's tag missed it, maybe B was out of range or masked and missed it too. Comparing what B does next after logged and missed calls would then work like a coin-flip playback.

**It does not work on the open Dominica tag pairs.** On the four clock-aligned pairs of S19A, inside the stretch where both tags have annotations (first to last logged row, with the plan's 60 s and 30 s margins) and with both whales at least 5 m deep, **160 of 160** calls of one wearer are logged on the other wearer's tag. There is no "missed" group to compare. All 182 calls without any copy (not counting 92 that the table credits to both wearers) fall where the listener's tag was not annotated or a whale was near the surface. A stricter definition (the copy must match every interval within 2 ms) does split the calls 118 to 42. That split is about measurement, not hearing, and it fails the balance test.

## What was tested

Plan: [experiments/cause-logged-listener/plan.md](../../experiments/cause-logged-listener/plan.md). Unit: one coda that `Focal` credits to wearer A, scored in both directions on each date. Exposure L: B's tag has an other-voice row starting within 1 s of the expected arrival (clock offsets of [unanswered_turn.py](../../experiments/unanswered_turn.py), re-estimated to the ms). Before reading any response, L had to be balanced on B's depth, vertical speed, depth gap between the whales, B's own and heard calls in the last minute, B calling while the call arrived, click count, and a placebo (B starting a coda in the 10 s *before* the call). Response: B starts its own coda within 10 s after the call ends.

| Step | Calls |
| --- | ---: |
| Codas credited to a wearer, 4 pairs × 2 directions | 497 |
| credited to both wearers | −102 |
| outside either tag's annotated span | −155 |
| a whale shallower than 5 m | −80 |
| **eligible** | **160** |
| logged on the listener's tag (L) | **160** |
| not logged | **0** |

2015-03-19 (sw15_078a/c) gives no eligible call: none lies inside both annotated spans with both whales deep.

## Where the missing calls are (post hoc)

Written after the first run, [diag.py](../../experiments/cause-logged-listener/diag.py), [output](../../experiments/cause-logged-listener/output-diag-posthoc.txt):

| First step the call fails | Copy within 1 s on the listener's tag | No copy |
| --- | ---: | ---: |
| credited to both wearers | 10 | 92 (logged as the listener's own) |
| outside the listener's annotated span | 19 | 108 |
| outside the caller's annotated span | 14 | 14 |
| a whale shallower than 5 m | 20 | 60 |
| eligible | 160 | 0 |

A copy within 1 s happens by chance at 6.3% of decoy times shifted by ±30, ±60, ±90 s, so the 160 copies are almost all real. **Missing from the listener's tag means "that part of the tag was not annotated" or "near the surface", where S19A lists few codas ([T-1487](../current/deaf-surface.md)).** Neither is evidence that the listener did not hear.

## The strict split

[Output](../../experiments/cause-logged-listener/output-strict.txt). Requiring the copy to match click count and every interval within 2 ms leaves 118 logged and 42 "unlogged". Each of the 42 has a row within 1 s on B's tag: 36 with the same click count and one interval off by more than 2 ms, 3 with more clicks, 3 with fewer. These are the same call measured differently.

| Balance, strict exposure | Logged | Not | SMD (bout bootstrap 95%) |
| --- | ---: | ---: | --- |
| depth gap between the whales, m | 1.74 | 2.66 | **−0.43** (−0.79 to +0.32) **fails** \|SMD\| ≤ 0.25 |
| B calling while the call arrives | 0.23 | 0.33 | −0.23 (−0.57 to +0.05) |
| placebo: B coda in the 10 s before | 0.28 | 0.36 | −0.17; rate difference −0.077 (−0.253 to +0.048) |
| all others | | | within ±0.16 |

B then called within 10 s after 28 of 118 logged and 17 of 42 "unlogged" calls: −0.167 (−0.324 to −0.044), adjusted −0.095 (−0.216 to −0.030). By the plan this contrast is not interpreted, because balance failed. Both groups have a copy on B's tag, so it does not compare heard with missed calls. Only 3 dates and 19 bouts contribute, 2015-03-31 gives 91 of the 160 rows, and the per-direction depth-gap SMDs change sign (−0.57 to +0.65; [table](../../experiments/cause-logged-listener/output-strict.txt)). The balance failure therefore rests on the plan's point rule and is compatible with low power. It does not show a systematic imbalance.

## Checks after review (post hoc)

These were added after the self-review, using the same [diag.py](../../experiments/cause-logged-listener/diag.py) and [output](../../experiments/cause-logged-listener/output-diag-posthoc.txt), parts 5 to 7.

- **Margin, or truly outside?** Of the 127 calls failing the listener-span step, 107 arrive before the first or after the last annotated row on the listener's tag, and none of these has a copy. The 20 that fall inside the span but within the 60 s or 30 s margin have a copy in 19 cases and lack one in 1.
- **Clock.** For each pair, the start differences of strictly matched codas lie within 0.091 s of the constant (n = 75, 9, 176, 60). None is beyond 1 s. A real copy displaced out of the ±1 s window by clock or travel time is therefore unlikely on these pairs.
- **Listener's own calling.** With the strict rule, B called within 10 s after 5/91 logged and 3/28 "unlogged" calls when B was not already calling, and after 23/27 and 14/14 when it was. Most of the raw −0.167 comes from B already calling in 33% of "unlogged" rows against 23% of logged rows. This is descriptive only, with no test.

## Verdict

- **Primary exposure: no natural experiment.** 0 unlogged calls among 160 eligible. Assumptions untestable, Stage 5 Cause *found* **not passed**.
- **Strict exposure: the plan's balance rule fails** on depth gap. Not passed. The strict split measures copies, not hearing.
- **This 0 of 160 follows largely from the design.** Eligibility keeps only calls inside both tags' annotated stretches and below 5 m. Those are exactly where this table logs codas on both tags, so the test shows that in S19A a "miss" cannot be separated from missing annotation or the surface. It does not show that sperm whales never miss calls.
- An independent recount ([recount.py](../../experiments/cause-logged-listener/recount.py), pandas and its own reader, [output](../../experiments/cause-logged-listener/output-recount.txt)) gives the same 497/102/155/80/160, 160/0 and 118/42, every point SMD, the placebo difference and 28/118 against 17/42. It reuses the plan's rules and the listed clock constants. It does not recompute bootstrap intervals, the adjusted difference, the date tables or diag.py, which imports score.py.

## What to preserve

- **Before using a missing record as a missing call, cross-tabulate it against annotation coverage and depth.** Here every miss lies outside the annotated record or near the surface. This partly follows from the eligibility rules, and it is the point: the data contain no other kind of miss.
- A 2 ms interval mismatch between two tags is not a miss. It is more common when the listener is calling at the same time.
- The test needs a listener whose tag was annotated through the whole period, deep, with a caller far enough away to drop out. In S19A that never happens inside the annotated spans.

## Limits

- Four pairs on four dates, all used before; this adds no independent encounter.
- The clock offsets come from codas logged on both tags. They are constants and agree with earlier work to the ms, but a call with a very different travel time (> 1 s off the constant) would be counted as unlogged.
- The "annotated span" uses the first and last logged row of each tag; gaps of annotation inside the span are not known. Real misses inside unannotated gaps would hide among the 160 only if a chance row fell within 1 s (6% rate).
- Horizontal distance is not recorded; depth gap is the only separation proxy.
- The 80 calls lost to the 5 m gate include caller-shallow, listener-deep cases, the closest thing to "out of range" here. They were not split, because surface annotation is incomplete. Not tested.
- The plan header named the owner as @aklto; the GitHub handle is @aklto (corrected after the run, no rule changed).
- **The plan text has the clock sign reversed** (found at review). It writes "t_A = t_B + offset" and "a = s − offset_dir". The code, like [unanswered_turn.py](../../experiments/unanswered_turn.py), uses time on the second tag = time on the first tag + listed offset (for example sw14_119b = sw14_119a − 1870.161 s). The re-estimated offsets confirm that sign. Followed literally, the plan's sentence would put every arrival at twice the offset.
- **Independence.** The bout bootstrap resamples bouts separately within each date × direction. An exchange can appear as calls in A→B and as responses in B→A, and 10 s windows of neighbouring calls overlap. The strict-rule intervals are probably too narrow. The headline 160/0 needs no interval.
- The listener's codas that the table also credits to the caller are removed from the response, the placebo and the 60 s own-call count, but not from `overlapB`.
- score.py gained an early exit for an empty arm after the first run crashed there. No rule changed.
- [#3024](https://github.com/DenisSergeevitch/whales2human/pull/3024) (other tag and coda gap before upright rest) uses the same tag pairs for a different outcome and was not cited before review.

## Next decisive test

A recording where the listener's hearing is cut by something external and *documented*: a ship or sonar loud on the listener's tag and quiet on the caller's, with continuous annotation of both tags through the event. Candidate archives: the S06/S429C deployments with ship passes, or the Norwegian 3S tag pairs. Check annotation coverage before counting a miss.

## Sources

[S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag, Gero, Paradise, Diamant; Dominica Sperm Whale Project), [S06](../../SOURCES.md#s06-depth-and-posture) (Jacobs and colleagues), depth only, read with [tools/s06.py](../../tools/s06.py) default repairs.
