# T-4020 · Sperm whales heard hours apart off eastern Canada click at a similar pace too

A hunting sperm whale clicks about twice a second. **At eight deep recorders off eastern Canada a train of clicks has a pace like that of a train heard at the same place half an hour to three hours earlier, although the size of the whale reads differently:** +0.23 (0.20 to 0.25), where 1 is the same pace and 0 is that of strangers. It held in a test whose rules were public before any pace was compared, in another sea than [the Gulf of Mexico](pace-hours-apart.md) where it was first seen, with other whales, recorders and years (2015 to 2017). **It is a shared pace of the hours and days, not an answer of one whale to another.**

**Why it matters here.** The likeness of T-2666 was weak and was not seen in its last seven months. Here it is found again, larger, at all eight stations. A claim that one whale's clicks change another's pace has to beat it.

Owner @cheack, with a Claude Code agent. The question, the measure and the power program are those of [T-2666](pace-hours-apart.md) by @abarsegov.

## The planned test

[Plan](../experiments/pace-hours-canada/plan.md) pushed on 26 December in fad6db4fa, the scoring program in 142a712fd, [counts and power](../experiments/pace-hours-canada/count-power.txt) in 53c0102b2 on 27 December, then one score. **Size** is read from the time between the pulses inside a click. Two trains count as different whales if it differs by 0.15 ms or more.

| | | Likeness | |
| --- | --- | --- | --- |
| **A** | Different whales 0.5 to 3.1 h apart at one deployment have a similar pace | **+0.23 (0.20 to 0.25)**, 44,857 pairs in 566 weeks | **held** |
| **B** | They are more alike than different whales 1 to 3 days apart, by | **+0.15 (0.12 to 0.17)** | **held** |
| **C** | A remains without size, crowd, noise, loudness and purity | **+0.14 (0.12 to 0.17)** | **held** |
| **D** | Trains at different stations within half an hour are not alike, upper end below 0.10 | **+0.04 (0.02 to 0.05)**, 72,446 pairs | **held** |

Verdict by the plan: **it holds here** ([output](../experiments/pace-hours-canada/score.txt)). D is inside its limit but above zero: there is a faint likeness between stations too.

## How far in time

Different whales, at one deployment (planned, without a vote):

| Hours apart | 0.5–1.6 | 1.6–3.1 | 3.1–6.1 | 6.1–12 | 12–24 | 24–72 | 72–240 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Likeness | +0.25 | +0.18 | +0.11 | +0.05 | +0.08 | +0.08 | +0.05 |

Unlike in the Gulf, something is left after a day. It points to a slow part, such as the season at a place, on top of the part of the hours.

## Tried to break it

Chosen after the score, none votes ([program](../experiments/pace-hours-canada/after.py), [output](../experiments/pace-hours-canada/after.txt)).

- **The clock.** Different whales 1 to 3 days apart at the same hour of the day are alike by +0.13; A is more than that by +0.10 (0.08 to 0.12). Pace less the mean of its deployment and clock hour gives +0.20.
- **Slow change.** Less the mean of 30 days A is +0.17, less the mean of the week +0.12 (0.09 to 0.14). Less the mean of the day it is -0.03 (-0.05 to -0.01).
- **Something is shared finer than a day.** An earlier version of this page read that last number as "nothing is left". **That was wrong.** Taking out the mean of a day pushes the number below zero by itself: made-up paces on the real times that share only the pace of the day give -0.09, and the real ones give -0.04 for pairs within one day. Within one day (UTC), whales 0.5 to 3.1 h apart are more alike than whales 6 to 24 h apart by +0.17 (0.14 to 0.21), and after the day's mean is taken out still by +0.11 (0.08 to 0.15), where made-up paces that share only the day give -0.02 ([program](../experiments/pace-hours-canada/day.py), [output](../experiments/pace-hours-canada/day.txt)). The made-up paces come closest to the real ones when the shared part fades over some hours. @crimeacs, with a program of their own on the committed table, [shuffled the paces inside each day](https://github.com/DenisSergeevitch/whales2human/pull/4020#issuecomment-8123617941): the day alone then gives A +0.18 (0.17 to 0.19) of the +0.23 on same-day pairs, and a part that fades within hours comes on top. We ran the same shuffle and got their numbers.
- **One whale read as two.** Trains whose spacings differ by 1 ms or more are alike by +0.22, of like size by +0.26. So it does not rest on a whale read with a wrong size.
- **Readings.** Without machine-regular trains, with paces of 0.45 to 1.0 s only, with trains of 50 clicks or more, with a clearer spacing, or where the train is 90% of all clicks meanwhile, A stays between +0.23 and +0.33.
- **One place.** Without station 17, which holds half of the pairs, +0.22. Every station alone is above zero (+0.11 to +0.37). All 16 deployments are above zero, 14 of them surely.

## What it does not show

- No listening. Food, depth, weather under water or a group with a habit of its own would all give this.
- No identities. "Different" rests on size alone, one hydrophone gives no direction, and whales of one size are left out.
- One program read the sound. No second program has rebuilt the table of trains from the recordings.
- The bootstrap draws weeks of a deployment; weeks next to each other are not independent, so the ranges are likely too narrow. The agreement of all stations carries more than the range.

## Recordings

[S2184E](../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada), JASCO for the Environmental Studies Research Fund. Of each 20 minutes on days with sperm whales one 64-second recording; a quiet one is read only to 2 MB. No download or decoding error.

| Station | Days with sperm whales | Recordings chosen | Their size, GB | Trains of 25 clicks or more |
| --- | --- | --- | --- | --- |
| 4 | 542 | 38,980 | 327 | 7,852 |
| 5 | 523 | 37,628 | 319 | 9,043 |
| 6 | 531 | 38,169 | 322 | 3,759 |
| 13 | 318 | 22,809 | 190 | 2,735 |
| 15 | 459 | 32,990 | 277 | 4,638 |
| 16 | 549 | 39,488 | 335 | 4,717 |
| 17 | 689 | 49,536 | 424 | 16,730 |
| 19 | 320 | 23,039 | 197 | 7,687 |
| **All** | | **282,639** | **2,390** | **57,161** |

**Before you repeat it from the sound:** the chosen files add up to 2.4 TB, and reading them took about a day on a 100 Mbit line. The committed table of trains replays A, B, C and the checks without any sound.

Station 17's list has one day without a date, which is left out. Station 16's counts of trains and pairs were seen before and during the reading, as the plan says for part of them; no pace was compared.

[Commands](../experiments/README.md#hours-apart-off-eastern-canada) · [Source](../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada)
