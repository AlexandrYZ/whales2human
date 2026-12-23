# Result: on S62R the last marked click is no nearer the level floor than other clicks

Owner: @aklto · Agent: Claude Code (Opus 5.5) · Track: T03 · [Plan](s62r-end-level-plan.md) (commit `95f5abb1b`, before any level was computed) · Branch `s62r-end-level-margin` · [Recorded output](s62r-end-level-output.md).

**Question.** One rival to a real ending is that the train went on but the next click was too faint to mark. If so, the last marked click should sit near the faintest levels that were marked, so that one ordinary click-to-click drop would hide the next click. On the [S62R](../SOURCES.md#s62r-remote-codas) remote recordings (2022–2023), which chose no ending rule, the last click is not distinguishable in this respect from a first click or from a click that was followed. Under the frozen rule this rules out a gradual fade behind about 15% or more of endings. It does not rule out a smaller share, a sudden drop or fade at the slowed (W01-like) endings, which are too few to tell (see [after review](#after-review-post-hoc)).

**Timeline.** The plan, with every constant, was committed first (`95f5abb1b`). The scorer, the recount, the post hoc script and this page were written afterwards and committed together with the result (`c56673702`). History cannot show that the scorer was not edited after its first run. It was not, but that rests on my account. The plan's thresholds (0.10 and 0.15) were set without knowing the null values (0.06 to 0.08, see below), and they were not calibrated by simulation.

## Counts

| Stage | Rows |
| --- | ---: |
| Rows in the 33 sheets | 1,184 |
| Kept by #1058's rule (85 duplicate views dropped, 0 out of order) | 1,099 |
| Fewer than 4 clicks | −2 |
| Click window leaves the file | −0 |
| First or last click within 10 ms of another row's click (listed in the output) | −36 |
| Eligible | 1,061 |
| No floor (CETI23-131: 6 rows, under 20 interior clicks in file and group) | −6 |
| **Scored** | **1,055** rows · 32 files · 16 encounter groups |

By click count: 147 fours, 657 fives, 105 sixes, 148 sevens, 3 nines and 1 ten (eligible). The most clicks in any kept row is 10, so W01 itself cannot run here; the outcome tested is where the annotated row ends.

## Frozen result

Floor F is the 5th percentile of the levels of interior clicks (not first, not last) in each file. Levels are the largest band-passed (2–24 kHz) sample from −2 to +4 ms of each mark.

| Score | Value | 95% (16 encounter groups, 10,000 draws) |
| --- | ---: | --- |
| E_end: share of endings that one pooled interior drop would take below F | **0.0759** | 0.0706 to 0.0908 (drawn from 17 groups, one empty; 16 groups give 0.0706 to 0.0906) |
| E_start: the same at the first click, backwards | 0.0630 | |
| E_end − E_start | +0.0129 | −0.0045 to +0.0233 |
| Trend: the row's last step, repeated once, reaches F | **0.0777** | |
| Last click at or below F | 0.0540 (57 rows, listed in the output) | |
| Median end margin / start margin | 9.2 dB / 9.9 dB (median difference −0.5 dB) | |
| Leave one group out, E_end | 0.0740 to 0.0806 | |

**Verdict by the plan: FAINT TAIL RULED OUT on S62R** (E_end ≤ 0.10, upper bound ≤ 0.15, trend ≤ 0.10, leave-one-group-out maximum ≤ 0.15). The separately written recount (own reader, filter, level, floor, grouping and bootstrap) gives the same counts, E_end 0.0759, E_start 0.0630, trend 0.0777, interval 0.0707 to 0.0906 with its own random draws, and the same verdict.

Per group, E_end runs from 0.032 (CETI23-093, 16 rows) to 0.201 (CETI23-181..184, 17 rows); five small groups exceed 0.10: CETI23-070 (7 rows, 0.143), CETI23-116 (8, 0.140), CETI23-157 (17, 0.107), CETI23-181..184 (17, 0.201) and CETI23-232 (10, 0.183). The two largest groups, CETI23-221..225 (472 rows) and CETI23-203..205 (169), give 0.072 and 0.079.

## Sensitivities (from the plan; none changes the verdict)

| Reading | Rows | E_end | E_start | Trend |
| --- | ---: | ---: | ---: | ---: |
| S1 floor at the 1st percentile | 1,055 | 0.0327 | 0.0235 | 0.0370 |
| S1 floor at the minimum interior level | 1,055 | 0.0157 | 0.0102 | 0.0190 |
| S2 local noise floor (median noise after the end + 6 dB) | 1,055 | 0.0000 | 0.0000 | 0.0000 |
| S3 rows not overlapping another row | 696 | 0.0847 | 0.0672 | 0.0862 |
| S4 without CETI23-221..225 | 583 | 0.0806 | 0.0708 | 0.0806 |
| S5 five clicks or more | 909 | 0.0711 | 0.0542 | 0.0759 |
| Descriptive: slowed ending (last gap ≥ 1.5 × earlier median) | 64 | 0.1035 | 0.0875 | 0.1094 |
| Descriptive: other endings | 991 | 0.0740 | 0.0614 | 0.0757 |

**Instrument check.** In every file the floor F lies 29 to 46 dB above the median noise level after the last click. The marked clicks are therefore loud compared with the background. The recorder could register much fainter sound. A local noise floor (S2) gives exactly zero by construction, so S2 cannot fail and is not evidence on its own. It also does not show that no fainter click was lost to masking, range or head direction. F is a quantile of the marked levels, not the annotators' true threshold, which is unobserved. What the primary score tests is whether endings sit nearer that low edge of the marked levels than other clicks do. They are not distinguishable from starts (E_end − E_start +0.013, 95% −0.005 to +0.023).

## Post hoc checks (written after the verdict; not part of the frozen test)

`s62r_end_level_posthoc.py`.

* **Baseline.** Removing each row's last click (909 rows with ≥ 5 clicks), so that the "end" is a click the whale did follow with another, gives E_end 0.0775 and trend 0.0803: the same as the real ends (0.0759, 0.0777). Relative to the floor, a real last click is not distinguishable from a click that was followed.
* **Can the test fail? Planted faint tails.** Each row is continued by a level walk with steps drawn from the 2,382 pooled interior steps (mean −0.10 dB) and cut at the last click above F, as the rival says. With every row allowed to cross within 30 steps, about 370 of 1,055 do, and E_end rises to 0.123–0.139 and the trend to 0.156–0.185 over 20 seeds: the frozen rule would no longer say "ruled out". Planted at a fixed share of rows (walk redrawn until it crosses), the point criteria still say "ruled out" in 10/10 seeds at 5%, 3/10 at 10% and 0/10 at 15% or more. So the test excludes a faint tail behind about **15% or more** of endings. It cannot exclude one behind 5 to 10%.
* **The "supported" branch was out of reach.** Even with a planted faint tail behind every ending, E_end reaches only 0.247 (trend 0.350), below the 0.30 the plan required for "supported". The plan's thresholds were not calibrated by simulation. This does not affect the "ruled out" branch, which the planted shares show can fail.

## After review (post hoc)

An independent reviewer checked the branch before publication. Every quoted number matched the reruns. The fixes below were added after that review. The earlier output above is unchanged (`s62r_end_level_review.py`, extended `s62r_end_level_check.py`, [recorded output](s62r-end-level-output.md)).

* **The rule sits close to its own null.** The floor is the 5th percentile of interior levels, so about 5% of any clicks fall below it (0.054 of last clicks do). A followed click scores 0.078 and a first click 0.063, so the null value of E_end is about 0.06 to 0.08. "Ruled out" needed ≤ 0.10, only 0.02 to 0.04 above that. The test can fail, as the planting shows, but its reach is set by those thresholds, not by the data.
* **The full frozen rule on planted tails.** The earlier planting scored only the point criteria. With the bootstrap upper bound (1,000 draws) and the leave-one-group-out maximum added, the rule still says "ruled out" in 3/3 seeds at a 5% planted share, in 1/3 at 10%, and in 0/3 at 15% and 20%. The added criteria never decided a case; E_end and the trend did. The reach is about 15% under one tail model: a random walk of the pooled interior steps, cut at the last click above F. A **sudden** drop below F after the last click, such as a sharp head turn, leaves the last click's level untouched. No level test can see that.
* **Slowed (W01-like) endings are not covered.** The 64 rows whose last gap is at least 1.5 times the earlier median give E_end 0.1035 (95% over 12 groups 0.039 to 0.165) and a trend of 0.1094 (0 to 0.154). Both point values are above the frozen 0.10. Their difference from other endings is +0.030 (−0.049 to +0.089). They are too few to rule out or support a faint tail at the endings that most resemble W01. Sixes (105 rows, E_end 0.122, trend 0.171) and fours (146, 0.102) are also above 0.10. The pooled result rests mostly on fives and the two largest groups.
* **Bootstrap groups.** The frozen bootstrap drew from 17 groups, including CETI23-131, whose 6 rows all abstain. Drawing from the 16 groups with scored rows gives the same interval (0.0706 to 0.0906). Floors are fixed from the full data inside each draw, so the interval leaves out floor uncertainty.
* **Rows are not all separate calls.** 359 of the 1,055 rows overlap another kept row in time. Only views that match within 2 ms are removed as duplicates, so a second annotation pass with different marks stays in. Its clicks then enter both the drops and the floor. Resampling whole encounter groups covers this dependence. Dropping overlapping rows (S3) gives 0.085.
* **Recount scope.** The recount now also recomputes S1, S3, S4, S5, the slowed split and the baseline from its own code, and matches all of them. It does not recompute the planting or the review bootstraps. It implements the plan's definitions, so it checks the coding, not the design.

## What this does and does not show

* It addresses one named rival for **where an annotated call ends**: a gradual fade of the train below the low edge of the marked levels (primary score), pooled over all rows. It does so on a collection, a recorder and an annotation team that chose none of the ending rules. It does not settle that rival for slowed endings, for a share under about 15%, or for a sudden drop (see [after review](#after-review-post-hoc)).
* It does not test an annotation convention that cuts at a gap whatever the level. It also does not test two calls merged into one row, or the unannotated same-pulse-interval clicks that [#1592](https://github.com/DenisSergeevitch/whales2human/pull/1592) found both after and before rows. Those clicks would be above the floor and unmarked, which is an annotation choice, not a fade.
* Masking of the next click by another whale's loud click is not modelled. Thirty-six rows with a neighbour's click within 10 ms of an end were excluded.
* A real fade in emission or a turn of the head is not excluded. It simply does not reach the floor at these endings.
* Levels are file-relative peak amplitudes, so the floor and margins mean nothing across files. One population (Dominica), one recorder type, 2022–2023. The largest group holds 472 of 1,055 rows; without it, E_end is 0.0806.

## Progress bar

Stage 1 (Hear), check **settled**, stays at **3 of 4**. The plan said so before scoring. This narrows one rival for where a call ends: a gradual fade is ruled out behind about 15% or more of pooled endings, but not for the W01-like slowed endings. The gap-cutting annotation convention and merged calls remain, and caller attribution, the other half of Hear, has no open ground truth ([#1950](https://github.com/DenisSergeevitch/whales2human/pull/1950)).

## Commands

Inputs: the 33 S62R sheets and 33 WAVs, hash-checked against `experiments/paired-opening.sha256` by both programs.

```sh
python3 -I experiments/s62r_end_level.py "$D/S62R" "$D/S62R/wav"          # frozen scorer, ~1 min
python3 -I experiments/s62r_end_level_check.py "$D/S62R" "$D/S62R/wav"    # separate recount
python3 -I experiments/s62r_end_level_posthoc.py "$D/S62R" "$D/S62R/wav"  # post hoc baseline and planting
python3 -I experiments/s62r_end_level_review.py "$D/S62R" "$D/S62R/wav"   # post hoc after review
```

Expected key lines: `all: rows 1055 ... E_end 0.0759  E_start 0.0630  trend 0.0777`, `E_end 95% [0.0706, 0.0908]` and `VERDICT: FAINT TAIL RULED OUT on S62R`. From the recount: `E_end 0.0759 E_start 0.0630 trend 0.0777` and `VERDICT (recount): FAINT TAIL RULED OUT on S62R`.

Credit: S62R recordings and click marks by Project CETI, the Dominica Sperm Whale Project and the University of Haifa annotation team, shared through Guy Gubnitsky and Roee Diamant (2024); see the [ledger](../SOURCES.md#s62r-remote-codas). Whether a given sheet's marks were made by hand or by the automatic annotator of Gubnitsky et al. (2025) is not stated in the folders. A detector threshold would make the floor tested here a machine floor rather than a human one; the score is the same either way. The loaders reused are from #1058 (`w04_remote.py`), T-1056 (`remote_shortage.py`) and `s62r_seven_merge.py`, all unchanged.
