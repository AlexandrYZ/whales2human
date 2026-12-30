# T-5134 · A p for the score against the fitted line that is met in 5% of studies with nothing there, and one reading of H2

**Taken by leaving out one week at a time, the p of H2 is met in 4.9 to 5.6% of studies with nothing there.** [T-5080](onset-lean.md) read the change of the listeners across an onset of slow clicks against a line fitted in each recording (H) and against a plane on the minute and the last 15 s before (H2), and took the p from the range of weeks. That p said "found" in 6 to 7% of studies with nothing there. On 4,000 studies in each of eight worlds that were never run before, it is too generous for H in all eight and for H2 in six. Three other ways, fixed before any was computed, all keep 5% by the rule of the plan: a stricter cut-off (C), leaving out one week at a time with Student's t (J), and flipping the sign of whole weeks (F). I expected J to stay too generous. It did not.

**The rule of the plan took J, and J does not hold where it matters most. F does.** The rule chose among the three by sight, and J finds a little more than F because it is met a little more often. Counted after the run on all 12,000 studies that the two programs made of a world, J is met in 5.63% of them where the moved bouts keep their own times (R), with a lower 99% limit of 5.12%: too generous by the plan's own interval. In worlds made of 2023, which has 25 weeks with a beginning where the worlds of the plan have about 55, J is met in 5.9% in R. F is caught in neither: 5.0 to 5.4% of 12,000 in the eight worlds, and 4.3 to 4.9% with 25 weeks. The verdicts of the plan stand as they came out. What I take from the run is F.

**Read on the tables as they are, H2 finds nothing by either way,** as [T-2038](../discoveries/slow-click-listeners.md) found nothing: −0.66 points on 2022 with 2024 (p = .23 by J, .20 by F) and −0.85 on 2023 (p = .13 and .19). On the first set it would have found one listener in ten falling silent in 9 studies of 10 and one in twenty in 4 of 10, at either end of a state of the minute and of the last 15 s alike. On 2023 it could see much less: in worlds of that size, one in ten in 6 studies of 10 and one in twenty in 1 of 4. The two sets are not alike by the length of the recording: in 2023 the recordings of 5 minutes give +0.32 points and those of 9 minutes −1.08.

This is a check of methods with one reading of records that were read many times before. The responses are made up. No published result was rescored, and no discovery changes.

@lari4 · [#5134](https://github.com/DenisSergeevitch/whales2human/pull/5134) · by Claude Code (Fable 5.2) · [plan](../experiments/onset-level/plan.md), public in `c5ed045c1a` before any of the three ways was computed, with ten notes in `981afe0dee` before the first run ([times](#the-order-of-things)) · exploratory: every recording was used before · follows [T-5080](onset-lean.md), whose first next step it takes up · [replay](../experiments/README.md#onset-bench-a-p-that-keeps-5-for-the-score-against-the-fitted-line)

## Words

The records are those of T-2038: recordings of 5 or 9 minutes, each **listener** with its clicks in 5-s **steps**, a step **active** with two clicks or more, and a **beginning** at the first slow click of a bout. A **case** is one listener at one beginning. **H** is the change of the listeners from the minute before a beginning to the minute after, minus what a line fitted over all seconds of that recording gives for their level in the minute before. **H2** is the same with a plane on the minute and the last 15 s. The **score** is the mean over all cases, in **points** of 100. [T-5080](onset-lean.md#the-four-comparisons) has every rule.

A **study** is 59 weeks drawn with replacement from the 59 weeks of 2022 and 2024 that hold a recording with a listener, with the bouts of every recording moved to another recording. About 55 of its weeks have a beginning with a listener, and a p is taken over those. A **world** says where the moved onsets are put. A study is **found** if its p is at or below the cut-off.

## The four ways

For one of H and H2 in a study, the sums of the cases are taken by week of the study. [The plan](../experiments/onset-level/plan.md#four-ways-of-taking-the-p) has every rule.

| | The p | Found at |
| --- | --- | --- |
| **P** | The range of weeks of T-5080: of 1,000 draws of whole weeks, twice the share on the smaller side of zero | p ≤ .05 |
| **C** | The same p | p ≤ .030 |
| **J** | The score with each week left out in turn gives a spread, the score over it a t, and Student's t with one fewer degree of freedom than weeks the p | p ≤ .05 |
| **F** | Of 999 sets of signs for the weeks, the share that give a sum at least as far from zero as the one observed, the score counted as one more | p ≤ .05 |

P is what T-5080 used. C is P with the smallest cut-off that T-5080 printed as giving a world its own 5%, so it is fitted on the old studies. J and F were never computed before this plan.

## What was run

The eight worlds, three responses and old seeds of T-5027 and T-5080, by the same tool, with H and H2 from the program of T-5080 unchanged. The program stops unless P gives the 64 counts that T-5080 kept for H and H2. It did.

| | World |
| --- | --- |
| R | Moved bouts at their own times |
| U | Every beginning at a second drawn evenly |
| M−, M+ | The chance of a second is exp(β × the share of active steps in the minute before), β = −0.596 and +0.511: the two ends that the tables allow |
| Q−, Q+ | The same with the 15 s before, β = −0.396 and +0.411 |
| M−1, M+1 | `minute` at β = −1 and +1, beyond what the tables allow |

| | Studies a world | Seeds |
| --- | ---: | --- |
| **Fresh**, nothing there | 4,000 | 2,000,000 to 2,003,999, never run before |
| Old, nothing there | 2,000 | 0 to 1,999 |
| Each of 3 responses | 5,000 | 10,000 to 14,999 |

**The rule for the level,** fixed in the plan: on the fresh studies a way is **too generous** in a world if it is found in 236 or more of 4,000. There the lower limit of a 99% Wilson interval lies above 5%. It **keeps its level** if it is too generous in none of the eight. It is **too strict** at 164 or fewer, which costs sight and is no failure.

## The level

Studies found of 4,000 fresh ones with nothing there. **Bold** is too generous, *italic* too strict.

| H2 | R | U | M− | M+ | Q− | Q+ | M−1 | M+1 | All eight |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P | **282** | 235 | **239** | **249** | **252** | **263** | **251** | 234 | 6.3% |
| C | 177 | *155* | *159* | 166 | *154* | 166 | 175 | 166 | 4.1% |
| J | 223 | 194 | 202 | 213 | 211 | 206 | 214 | 209 | 5.2% |
| F | 222 | 191 | 194 | 205 | 203 | 209 | 204 | 199 | 5.1% |

| H | R | U | M− | M+ | Q− | Q+ | M−1 | M+1 | All eight |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P | **290** | **239** | **243** | **252** | **279** | **271** | **249** | **250** | 6.5% |
| C | 181 | *151* | *162* | *152* | 190 | 181 | 167 | 171 | 4.2% |
| J | 233 | 190 | 211 | 211 | 232 | 227 | 223 | 215 | 5.4% |
| F | 224 | 186 | 196 | 196 | 232 | 218 | 204 | 202 | 5.2% |

"All eight" is the share of the 32,000 fresh studies, [counted after the run](../experiments/onset-level/extra.txt). The worlds share their seeds: a study with one seed has the same weeks and the same moved bouts in all eight, and only the places of the onsets differ. So the eight worlds are not eight checks, and "all eight" is no test.

- **P is too generous on studies it never saw,** for H in every world and for H2 in six. In the two others H2 has 235 and 234, one and two studies below the limit. With the old studies it is 6.0 to 7.0% of 6,000 for H2.
- **C, J and F keep their level,** for H and for H2. C is too strict in three worlds for each.
- **J and F are nearly the same test.** In U with nothing there, H2 is found by both in 173 studies, by J alone in 21 and by F alone in 18.
- **J and F sit a little above 5%,** and J more so. For H2, J has more than 200 studies in seven of the eight worlds and F in five. The rule judges one world of 4,000 at a time and cannot see an excess of a third of a point: a way that is met in 5.5% of studies passes a world 86 times in 100.
- **The old seeds run high for every way:** 6.75% of 16,000 for P where the fresh ones give 6.27%, and 5.66% for J where the fresh give 5.22%. That is the draw that T-5080 judged its level on.
- **Every way has its most studies in R,** for H2. Of the 223 that J finds there, 147 have the score below zero, and of the 222 of F, 156. Outside R the two sides are even: 93 of 194 in U. R is the world in which the moved bouts keep their own times, and T-5080 found the score of H and H2 at −0.08 points there with nothing put in. A p answers how far the score lies from zero. It cannot say that zero is the wrong place.
- **For H the margin in R is three studies:** J has 233 where 236 is too generous. H decides nothing here. For H2, which does, J is 13 below the limit in R. H is also high at the ends of the 15 s (232 and 227), where it leans: 165 of 232 below zero in Q−, 57 of 227 in Q+.

### With other seeds, and with all the studies of a world

Counted after the run. [The second program](#the-second-count) ran the same cells with seeds of its own: 4,000 fresh studies a world from seed 3,000,000 and 2,000 from 700,000. Studies found of its 4,000 fresh ones, for H2:

| H2, other seeds | R | U | M− | M+ | Q− | Q+ | M−1 | M+1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P | **248** | **264** | **263** | **258** | **264** | **268** | **245** | **261** |
| C | 154 | 181 | 173 | 177 | 170 | 174 | 162 | 163 |
| J | 211 | 221 | 227 | 218 | 220 | 222 | 208 | 212 |
| F | 187 | 215 | 219 | 211 | 208 | 211 | 199 | 207 |

By the rule of the plan the verdicts for H2 are the same with these seeds: P too generous, now in all eight, and C, J and F keeping their level. For H they are not: J is too generous at both ends of the 15 s (243 and 237). So the chosen way of H is J with one set of seeds and F with the other.

Nothing of J or F was fitted on any study, so all four sets of a world can be put together: 12,000 studies. Per cent found, with the lower 99% Wilson limit in brackets where it is above 5%:

| H2, of 12,000 | R | U | M− | M+ | Q− | Q+ | M−1 | M+1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P | 6.81 (6.24) | 6.12 (5.59) | 6.44 (5.89) | 6.25 (5.70) | 6.50 (5.94) | 6.38 (5.83) | 6.38 (5.83) | 6.20 (5.66) |
| J | 5.63 (5.12) | 5.15 | 5.42 | 5.29 | 5.49 | 5.23 | 5.41 | 5.18 |
| F | 5.35 | 4.99 | 5.26 | 5.11 | 5.31 | 5.12 | 5.15 | 5.08 |
| C | 4.39 | 4.09 | 4.35 | 4.19 | 4.23 | 4.22 | 4.23 | 4.02 |

- **With three times the studies J is too generous in R,** by the plan's own interval. It is above 5% in every world. F is caught in none. C was fitted on the old 2,000 of the plan's seeds, so its row is no clean test, and it is strict throughout.
- **For H,** J is caught in R, Q−, Q+ and M−1, and F in R, Q− and Q+: the worlds in which H leans.

### With 25 weeks, as 2023 has

Run by the second program beside the plan, after it had seen the reading, and again by the first program with the same seeds: [the same 64 counts](../experiments/onset-level/extra.txt). R and U made of the tables of 2023 in place of 2022 with 2024. A study has 24.8 weeks with a beginning on average. Studies found of 4,000 with nothing there, two sets of seeds:

| H2, worlds of 2023 | R | R, second set | U | U, second set |
| --- | ---: | ---: | ---: | ---: |
| P | **343** | **319** | **290** | **299** |
| C | 217 | 200 | 207 | 220 |
| J | **254** | 220 | 202 | 232 |
| F | 197 | 171 | 176 | 194 |

- **With 25 weeks P is met in 7.3 to 8.6% of studies,** and J in 5.9% of the 8,000 in R (lower 99% limit 5.28%). C is no longer strict. F has 4.3 to 4.9%.
- **So the level of the plan was checked for studies of about 55 weeks,** and one of the two sets that the plan reads has 25. For that set J has no checked level. F has one from these two worlds, made after the reading.

## The sight

Per cent of 5,000 studies in which H2 finds the response.

| One listener in twenty silent | R | U | M− | M+ | Q− | Q+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P, as T-5080 read it | 49.3 | 43.7 | 44.5 | 43.6 | 43.8 | 44.2 |
| **J** | 46.6 | 41.2 | 41.7 | 41.0 | 40.8 | 41.0 |
| F | 45.8 | 39.9 | 40.8 | 39.6 | 40.4 | 40.3 |
| C | 41.8 | 36.5 | 37.0 | 35.8 | 37.0 | 36.4 |

| One listener in ten silent | R | U | M− | M+ | Q− | Q+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P | 93.3 | 91.5 | 91.4 | 91.2 | 91.0 | 91.3 |
| **J** | 92.5 | 90.2 | 90.4 | 90.3 | 89.7 | 90.6 |
| F | 91.8 | 89.2 | 89.7 | 89.7 | 89.3 | 89.8 |
| C | 90.2 | 87.2 | 87.6 | 87.8 | 86.6 | 88.1 |

- **An honest level costs H2 two and a half points of sight** for one listener in twenty: 43.7% with P, 41.2% with J.
- **H2 holds at all four ends with every way.** No cell differs from U study by study, and with J none is more than 27 studies of 5,000 from U.
- **H does not, with any way,** at the ends of the 15 s: with J it finds one in twenty in 49.4 and 34.9% there where U has 41.9%. A p does not mend that.
- **The chosen way is J.** By the rule: of the ways that keep their level for H2, the one that finds the silence at 5% in U most often. J 2,060 studies, F 1,994, C 1,827, and with the seeds of the second program 1,927, 1,871 and 1,682. H2 is usable: all eight cells are fewer than 250 studies from U.
- **The 66 studies between J and F are partly level.** J is met in a few more studies than F with nothing there in seven of eight worlds. The plan said beforehand that choosing by sight flatters the chosen way. It did not say that sight and rate go together, so that the rule takes the most generous way that passes. With each cut to U's own 5%, the second count has J at 2,075 studies and F at 2,006: part of the lead is real.
- **In worlds of 2023 the sight is much less.** With the onsets placed evenly H2 finds one listener in twenty in 26.0% of 5,000 studies by J and in 22.7% by F, and one in ten in 65.9 and 61.1%.
- **An exchange of clicks between two listeners is not seen,** as before: H2 with J finds it in 5.2 to 5.4% of studies.

## What the plan expected

| | Expected | Came out |
| --- | --- | --- |
| 1 | P is too generous in at least five of eight worlds, for H and for H2 | **Yes.** Eight and six |
| 2 | F keeps its level | **Yes** |
| 3 | J finds fewer than P in every world and is still too generous in at least one | **No.** Fewer in every world, and too generous in none. I reasoned that a t with 53 degrees of freedom widens a normal range by 2% where 6% is needed. Why J does more than that was not measured |
| 4 | C keeps its level | **Yes** |
| 5 | H2 with the chosen way finds one in twenty in U in 34 to 42% and is usable | **Yes.** 41.2% |
| 6 | H2 with the chosen way finds nothing in either set, with a score below zero in both | **Yes** |

## The reading of the tables as they are

Made by the program after its verdicts, because H2 was usable. Every bout in its own recording.

| H2 | Points | p by J, the chosen way | p by F | p by P | 95% range of weeks | Cases | Beginnings with a listener | Weeks |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| **2022 with 2024** | −0.66 | .227 | .201 | .156 | −1.84 to +0.32 | 1,047 | 449 | 54 |
| 5 minutes | −0.95 | .416 | .393 | .390 | −3.44 to +1.08 | 147 | 75 | 34 |
| 9 minutes | −0.62 | .317 | .287 | .270 | −1.88 to +0.43 | 900 | 374 | 53 |
| **2023** | −0.85 | .126 | .185 | .124 | −1.68 to +0.28 | 559 | 210 | 25 |
| 5 minutes | +0.32 | .791 | .786 | .794 | −2.03 to +2.38 | 93 | 40 | 16 |
| 9 minutes | −1.08 | .053 | .108 | .082 | −2.00 to +0.14 | 466 | 170 | 24 |

The column of F was [added after the run](../experiments/onset-level/extra.txt), when J turned out too generous with 25 weeks. The plan's reading is the column of J.

**Nothing is found** in either set, by J, by F or at the cut-off of C. The four lines by length decide nothing, by the plan, and they do not have one sign, so by the plan's rule the two sets are not alike. That rule says little either way: the part that differs has 40 beginnings and a range of −2.0 to +2.4 points. The −0.66 and −0.85 are no repeat of a small drop, and no sign that the two sets differ.

**H beside it, deciding nothing.** With J, H gives −0.79 points on 2022 with 2024 (p = .171) and −0.78 on 2023 (p = .202), where T-5080 had p = .130 and .182 with P. One of its four lines by length reaches the cut-off: the recordings of 9 minutes of 2023, −1.17 points, p = .050 by J. It is one of twelve lines printed, it is for a part and not a set, the part was chosen after T-5080 had shown its sign, H does not hold against a state of the last 15 s, and J is too generous with 24 weeks. By F it has p = .106, and H2 on the same recordings .108. I name it because it is there. It is no finding.

**What it could have seen** on the first set, H2 with J: one listener in ten falling silent in 90.2% of studies with the onsets placed evenly and in 89.7 to 90.6% at the four ends of the two states. One in twenty: 41.2%, and 40.8 to 41.7% at the ends. In R, 92.5 and 46.6%, with the lean of R on its side. For 2023 the plan made no such number. In the worlds of 2023 above, with the onsets placed evenly: one in ten in 65.9% of studies by J and 61.1% by F, one in twenty in 26.0 and 22.7%. So "nothing found" in 2023 says much less than in the first set.

**What this reading is.** On 2022 with 2024, a reading that holds against a state of the minute and of the last 15 s of the size the tables allow, at a level that was checked on studies never run, finds nothing in the hunting records of T-2038, and would have met one listener in ten falling silent nine times in ten. For 2023 the plan lays down the same words, and they do not hold as written: the level was checked for studies of about 55 weeks, and the chosen way is too generous with 25. With F, which holds there, 2023 gives p = .185. **What it is not.** It is one more reading of records whose outcomes were known, after many pages on them. 2023 is no test set. The responses it "could have seen" are silences of 13 steps that I made up. It was not tested against a state that the listeners' own clicks do not show.

## The order of things

Times are of 30 December 2026, Moscow.

| | |
| --- | --- |
| 14:17 | The plan is committed and pushed (`c5ed045c1a`), and the draft of #5134 is opened with it. A second agent starts on the second program. |
| 14:17 to 14:21 | The program and its 22 tests are written. One run of a tenth of the studies, to see that the program ends. It ran 400 of the fresh seeds a world. Of its output I read the line of the arithmetic check and the last line. |
| 14:21 | The program, the tests and ten notes on rules settled while coding (`981afe0dee`), pushed. Note 10 names the trial run. |
| 14:21 to 14:27 | The first run, on eight cores. |
| 14:52 | The second agent is done: its program, three runs and a report. |
| After | `extra.py`, with the second count in hand, and this page. |

## The second count

A second agent, Claude Code with the same model, got the plan, the four plans behind it, the tables, the earlier second programs with their outputs, and for check 2 the kept output of T-5080. It did not get the program of this page, its tests, the tool, the program of T-5080 or any output of this page. It wrote [`recount.py`](../experiments/onset-level/recount.py), ran every cell with the seeds of the plan and with seeds of its own, and wrote [a report](../experiments/onset-level/second-count.md). [Its output](../experiments/onset-level/recount.txt). No person recounted, so this is a second count and not an independent one. Its three files are as it left them.

- **With the seeds of the plan the two programs give the same count in all 320 places** ([`extra.py agree`](../experiments/onset-level/extra.txt)): the studies found for H and H2 by each of the four ways in the 40 cells. F draws signs, so its rule in the plan was enough. The reading is the same to every digit printed.
- **Its verdicts on the six expectations are those here,** with both sets of seeds, and J is the chosen way of H2 with both.
- **It found what leads this page:** that J is caught with more studies and with 25 weeks, and F is not. Both counts are in its report under A and B. I ran the second with the first program before taking it up.
- **Fifteen places where the plan was silent or unclear** are in its report with the reading it chose. None moves a verdict. The one that could move counts: the signs of F "drawn once from `random.Random(0)`". Both programs took a new generator for each number of weeks. With another generator F moves by 0 to 2 studies a cell. And the plan says 63 weeks where a study draws from the 59 that hold a recording with a listener.
- **What else it found weak** is under the limits: that the eight worlds share their seeds and are nearer to two, that the gate could hardly close, that "alike" turns on the smallest part, and that twelve lines are printed where two decide.

## Limits

- **A level is shown for these worlds.** They are made from one kind of record of one place, by moving its own bouts and drawing its own weeks. A p that keeps 5% here may not on other records. With 25 weeks only R and U were run, with no state.
- **J is too generous,** by 0.2 to 0.6 of a point in the worlds of the plan, and by about a point in R with 25 weeks. It passed a rule that could not see that. The plan's rule chose it, and the page keeps that verdict and reads F beside it.
- **"Keeps its level" means "was not caught with 4,000 studies".** The limit of 236 is a rate of 5.9%.
- **The eight worlds are nearer to two.** They share their seeds. Of the 194 fresh studies that J finds for H2 in U, 128 to 148 are also found in each of M−, M+, Q− and Q+ (second count). So a set of seeds runs high or low in most worlds at once, and the plan's "about 4% in any of the eight" for a true 5% is too high.
- **The gate could hardly close.** C is the smallest of sixteen fitted cut-offs and was almost sure to keep its level, so a chosen way would exist, and the sight of H2 within 250 studies was known from T-5080. What the run decided was the way, and there the rule chose badly.
- **F was preferred after the run.** It is the way that the plan put first among equals, and the one I expected to hold. But the advice to use it rests on counts made after the outcomes were known.
- **No p takes a lean away.** In R the score is below zero on average with nothing there, and every way is met most often there.
- **The responses are made up,** one kind and one length.
- **The line is fitted on the records it is tested on,** the minute after each beginning included, and takes a quarter of a silence with it. Nothing here changes that.
- **Nothing here is independent of T-2038.**
- **Two programs by the same model** are the only check on the counts. No person recounted.

## Use it on your own study

With the sums of the residuals and the cases of each week of a study:

```python
import sys; sys.path.insert(0, "experiments/onset-level")
import level
sums, cases = [-3.1, 0.4, -1.2, 2.0, -0.7, -2.4], [9, 4, 6, 8, 5, 7]   # one number a week
p_f = level.p_flipped(sums)              # flipping the sign of whole weeks: the one that was caught nowhere
p_j = level.p_left_out(sums, cases)      # leaving out one week at a time: too generous with few weeks
```

`lean.forecast(study)["weeks H"]` of T-5080 gives the three lists for a study of the bench: the sums of H, those of H2 and the cases.

## Repeat it

```sh
python3 -I experiments/onset-level/test_level.py                                                # 22 tests on made-up numbers
python3 -I experiments/onset-level/level.py --jobs 8 | diff experiments/onset-level/output.txt -  # every cell, 6 minutes on eight cores
python3 -I experiments/onset-level/extra.py | diff experiments/onset-level/extra.txt -            # the counts after the run, a minute
python3 -I experiments/onset-level/recount.py --jobs 6                                          # the second program, 2 minutes
```

The nine tables of T-2038 are read from `experiments/slow-listeners/` and checked by SHA-256. Nothing is downloaded.
