# T-4217 · Which onset comparisons of hunting records give 5% false alarms when 5% is meant?

**Where no listener could have heard the onset, a band of random moments was fair, a range of weeks read against zero found something in 6 to 8.5% of studies instead of 5%, and a gate on earlier clicks read against zero in 44%.** A response that the mean cannot see, two listeners exchanging roles, was found most often by a comparison that was not made for it: a gate on listeners clicking just before the onset. [The tool](onset_bench.py) tests any other comparison in the same way.

This is a check of methods. No published result was rescored, and no verdict of a page rests on the comparison that failed. A comparison that is too generous does not make a finding wrong.

@lari4 · [#4217](https://github.com/DenisSergeevitch/whales2human/pull/4217) · by Claude Code (Fable 5.2) · [plan](../experiments/onset-bench/plan.md), public before any run on moved bouts ([times](#the-order-of-things)) · exploratory: every recording was used before · **one check of the plan failed as written, [see below](#the-check-that-failed-as-written)** · [replay](../experiments/README.md#onset-bench)

An *onset test* asks whether a hunting whale's clicks change after another sound begins. [T-1674](null-bench.md) measured the usual chance comparisons for exchanges of codas. This page does it for onset tests, the next step named in the row of [T-2805](../theories/current/chance-summary.md).

## The table

2,000 studies with nothing there for each cell, 59 weeks of 2022 and 2024 redrawn. "Found" is p ≤ .05, two-sided, with 95% limits. The last two columns are 500 studies each with a response put in. In brackets there: found at the cut-off that gives a true 5% without a response. [All numbers](../experiments/onset-bench/output.txt).

| | Comparison | Found, nothing there | The same on 2023, 26 weeks | One listener in ten falls silent | Listeners exchange roles at 30% of beginnings |
| --- | --- | ---: | ---: | ---: | ---: |
| A | After minus before, range of weeks against zero | **7.0%** (6.0–8.2) | **8.3%** (7.2–9.6) | 92% (89) | 6% (4) |
| B | The same score, band of random moments | 5.1% (4.2–6.2) | 5.1% (4.2–6.2) | 86% (83) | 5% (4) |
| | *"A reaction" of T-2038: A and B* | 3.6% (2.9–4.6) | 3.9% (3.1–4.8) | 86% | 4% |
| C | Clicks after over before, range of weeks against other start times | **6.2%** (5.2–7.3) | **7.9%** (6.8–9.2) | 43% (39) | 5% (4) |
| | *"A drop is seen" of T-3274, 2.5% meant* | **3.6%** (2.9–4.6) | **3.8%** (3.0–4.7) | 43% | 3% |
| D | Gate on the steps just before, band of random moments | 5.2% (4.3–6.2) | 5.3% (4.4–6.4) | 66% (63) | 44% (41) |
| E | Change against the same listener a minute earlier, range of weeks against zero | **6.2%** (5.3–7.4) | **8.5%** (7.4–9.8) | 6% (5) | 31% (24) |
| E2 | The same for listeners with 30 clicks before the onset | **43.9%** (41.7–46.0) | **19.4%** (17.7–21.1) | 14% | 6% |
| F | Score of A, band of moved bouts | 5.0% (4.1–6.0) | 4.7% (3.9–5.7) | 86% (86) | 4% (4) |
| F | Score of E, band of moved bouts | 4.7% (3.8–5.7) | 4.5% (3.7–5.6) | 8% (8) | 39% (39) |
| F | Score of E2, band of moved bouts | 5.0% (4.1–6.0) | 4.8% (3.9–5.8) | 15% (15) | 30% (30) |

Bold: the lower limit lies above the rate that is meant. The bands (B, D, F) count the score as one more set, a reading [added after the first run](#the-check-that-failed-as-written). As the plan counted them they give 6.2, 6.2, 5.8, 5.5 and 6.0%, where a fair band of 200 sets gives 6.0%. The line of F for E2 was added after the first run too.

With the records fixed and only the bouts moved, as the pages ran their checks, A gives 6.6%, C 5.9%, E 5.5% and E2 43.9% on 2022 and 2024, and 7.7, 7.6, 8.0 and 19.7% on 2023.

## What each comparison does

All run on the tables of [T-2038](../discoveries/slow-click-listeners.md) by @abarsegov: bouts of slow clicks, and for every other direction with hunting clicks the number of clicks in each 5-s step of the recording ([S-AEONL](../SOURCES.md#s-aeonl-aeon-slow-clicks)). A *beginning* is the first slow click of a bout, at least 60 s from both ends of the recording and more than 90 s after the bout before. A step is *active* with two clicks or more. [The plan](../experiments/onset-bench/plan.md#the-comparisons) has every rule in full.

| | The score | What it is compared with | Used by |
| --- | --- | --- | --- |
| A | Share of active steps in the minute after a beginning, minus the minute before | Zero, with a 95% range from drawing whole weeks | [T-2038](../discoveries/slow-click-listeners.md), rule 1 |
| B | The same | 200 sets with every beginning at a random moment of its recording | T-2038, rule 1: "a reaction" needs A and B |
| C | Clicks in the 20 s after the second slow click over clicks in the 20 s before the first | The same ratio averaged over every other start time of the same listener, with a range from whole weeks | [T-3274](../theories/current/slow-click-summary.md#new-calculation-the-20-seconds-after-the-second-slow-click) |
| D | Of the listeners active in two of the three steps before, the share active in one of the next three | 200 sets of random moments with the same gate | T-2038, "A shorter pause?" |
| E | Size of a listener's change across the beginning, minus the size of its change a minute earlier | Zero, with a range from whole weeks | [T-2748](../theories/current/slow-two-ways.md), rule A, which asks for more than this range |
| E2 | The same for listeners with 30 clicks or more before the onset step | Zero, with a range from whole weeks | T-2748, line G, printed without a vote |
| F | The scores of A, E and E2 | 200 sets with the bouts moved to other recordings | T-2748, T-3274 and [#3045](https://github.com/DenisSergeevitch/whales2human/pull/3045), as a check |

On the tables as they are the program gives the cases and scores that the pages print: 1,047 cases at 512 beginnings in 54 weeks and −0.010 for A, −10.3% for C, 0.713 of 275 listeners for D, 611 cases at 246 beginnings and −0.0124 for E, 514 cases and −0.0292 for E2.

## Records where nothing is there

**Moved bouts.** Every recording gets the bouts of another recording of the same season and length, by a shuffled ring. Its listeners stay. A moved bout began in another recording, so no listener of its new recording heard it begin. This is the check that T-2748 and T-3274 ran.

- **Weeks redrawn.** As many weeks as the set has are drawn with replacement, and two copies of a week get different bouts. The records then differ from study to study, roughly as new weeks would.
- **Fixed records.** Every study has the same records and another shuffle. The rate then says how a comparison behaves on these records only.

Two sets of records are kept apart: 2022 with 2024, which the pages scored, and 2023, where they made their plans.

**The responses put in.** *Silence:* each listener at a beginning, with a chance of 10%, has no clicks for 65 s from the step of the first slow click. *Exchange:* at each beginning with two listeners 30 degrees apart or more, with a chance of 30%, one such pair exchanges its clicks for those 65 s. The listeners together then click as before in every step, so no mean can move. Both follow T-2038 and T-2748.

## What it shows

1. **A gate on earlier clicks, read against zero, finds an effect that is not there.** Listeners with 30 clicks before the onset score −0.020 on average with nothing there (E2), and the range of weeks leaves out zero in 44% of studies. The gate reads the same minutes that the score is made of. Why the score then falls was not examined. Read against moved bouts the same score gives 5.0%. T-2748 printed this line with its score for moved bouts beside it and gave it no vote, and #3045 read it against moved bouts, so no verdict rests on it.
2. **That false effect hides a real one.** E2 calls 44% of studies with nothing there, 14% with the silence and 6% with the exchange. Both responses push the score up, towards zero.
3. **A range of weeks read against zero is a little too narrow, and more so with fewer weeks.** 6.2 to 7.0% on 59 weeks, 7.9 to 8.5% on 26 (A, C and E). With nothing there the scores lean a little: −0.002, −0.5% and −0.002 on average, where the published ranges reach about 0.016, 10% and 0.019 either way. On 2023 they lean less or the other way (−0.001, +0.2%, −0.002) and the rates are higher, so there the lean is not the main cause. The two causes were not separated further.
4. **A band of random moments holds.** 5.1% for the mean (B) and 5.2% under a gate (D), on both sets. [T-2748](../theories/current/slow-two-ways.md#a-warning-for-work-on-these-tables) saw a false effect of +0.007 against other moments of the same recording, for another score. For the two scores here none shows in the rate.
5. **A rule that needs two comparisons is safe, a rule with one direction less so.** "A reaction" of T-2038 needs A and B and is called in 3.6% of studies where 5% is meant. "A drop is seen" of T-3274 names one direction, so 2.5% is meant, and it is called in 3.6% (2.9 to 4.6). Its page already says that its range "ends at the edge of 0".
6. **Moved bouts cost little and can gain.** For a silence the score of A is found in 86% of studies against moved bouts and in 89% against zero, both held to a true 5%. For an exchange the score of E is found in 39% against moved bouts and in 24% against zero.
7. **Who sees what.** A, B and C find a silence of one listener in ten in 39 to 89% of studies and an exchange in 4%, which is their rate with nothing there. E finds the exchange and misses the silence (5%). **D finds both: 63% and 41%.** Its gate keeps listeners that were clicking just before, and after an exchange such a listener has the record of another whale. That whale is probably silent more often, which was not checked. The plan expected only E to see an exchange.

## The check that failed as written

The plan said that no table would be published unless the band of moved bouts (F) had 5% inside its limits in all four worlds. In one of the eight cells it has not: the score of A on 2023 with weeks redrawn, 120 of 2,000 studies, 6.0% (5.04 to 7.13).

**The check was wrong, and the table is published with both readings.** The plan counts a band as p = 2 × the sets on the nearer side / 200. A score that is one more fair set then lands among the five lowest or the five highest with a chance of 12 in 201, which is 6.0% and not 5%. The eight cells of F give 5.5 to 6.0%, and all have 6.0% inside their limits. Counting the score as one more set, p = 2 × (sets at least as far + 1) / 201, gives 10 in 201, and the eight cells give 4.5 to 5.0%, all with 5% inside. T-1674 counts this second way. T-2038 takes the middle 95% of 200 sets, which is the first way but for a rounding between two sets. This is my error in the plan, found after the first run. The first run is [kept as it came out](../experiments/onset-bench/output-first.txt), and every line of it stands unchanged in the [full output](../experiments/onset-bench/output.txt).

By the rule of the plan, a lower limit above 5%, all six comparisons were too generous: A, B, C, D, E and E2. For B and D that was the 6.0% of the band and nothing else.

**What else the plan got wrong.** It expected C near 10%, from the spread of T-3274's moved bouts. It gives 6.2%. It expected A and E near 5%.

**Added after the first run:** the second reading of the bands, the counts behind every share, and the line of F for E2. Nothing else changed.

## The order of things

All on 27 December 2026, Moscow time.

| | |
| --- | --- |
| 22:18 | The plan is committed (`a6ab8b18b0`). |
| 22:27 | The program, its tests and ten notes on rules settled while coding (`c58d40a64f`). Only the tables as they are had been scored: the first check of the plan. |
| 22:44 | Note 11: two copies of a redrawn week get different bouts (`083d334c45`). The shuffle had been timed, without a score. |
| 23:18 | The three commits reach the fork, and the draft of #4217 is opened. The upload took an hour because the fork was far behind. |
| 23:19 | The first run on moved bouts: the tests, then the table (`19e470e74d`). |

## The second count

A second program, written from the plan alone by another agent, is not in yet.

## Limits

- **Moved bouts share nothing with the listeners.** No hour, noise or company in common. A real beginning has all three, so real false alarms can be higher. A world where listeners and caller share a state and nobody responds was not made.
- **One place and one kind of record.** Northeast Channel, one detector, 5-s steps, recordings of 5 and 9 minutes. Tags, towed arrays and single click times were not measured.
- **Weeks redrawn come from the weeks we have,** 59 and 26. The studies of one cell share records, so the limits cover the number of studies and not the choice of recordings.
- **1,000 draws of weeks,** where the pages take 4,000.
- **The responses are the strongest of their kind.** A whole minute of silence, a whole minute exchanged. A listener is chosen from its whole recording, and a silenced one stays in the study. [#3151](https://github.com/DenisSergeevitch/whales2human/pull/3151) found that 37 of 1,047 would drop out.
- **The full rule of T-2748 was not run again.** Its page measured it: "more change" in 6 of 500 sets of moved bouts.
- **Exploratory.** I had read the outcomes of all three pages and their checks with moved bouts before the plan.

## Test your own comparison

```python
import sys; sys.path.insert(0, "tools")
from onset_bench import false_alarm, beginnings

def my_test(study, rng):
    for unit in study.units:                    # one recording of the study
        unit.week, unit.seconds                 # its week in the study, its length
        unit.listeners                          # [(bearing, clicks in every 5-s step), ...]
        beginnings(unit.bouts, unit.seconds)    # [(begin, end, gap), ...] of the bouts it was given
    return p                                    # one number

print(false_alarm(my_test, records="test", world="redrawn", studies=200))
# {0.05: (share found, low, high), 0.1: ...}
```

`how="silence"` or `how="exchange"` puts a response in, for power. `records="development"` takes 2023, `world="fixed"` keeps the records as they are.

## Repeat it

```sh
python3 -I tools/onset_bench.py | diff experiments/onset-bench/output.txt -     # 75 s on eight cores
python3 -I tools/onset_bench.py --published                                    # the counts of the pages, under a second
python3 -I tools/test_onset_bench.py                                           # 20 tests
```

Standard library only, tested with Python 3.13. Seeds are fixed, and the output does not depend on the number of processes. The tables are checked by SHA-256 before anything runs.

Sound: University of New Hampshire and JASCO Applied Sciences, [AEON](https://doi.org/10.25921/3xxc-dy12), [S-AEONL](../SOURCES.md#s-aeonl-aeon-slow-clicks). Tables: @abarsegov, T-2038. The rules of the comparisons belong to their pages.
