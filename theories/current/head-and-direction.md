# T-2848 · Head size and direction together: no other animal passed, and 1,718 sperm whale click lines did

[#2848](https://github.com/DenisSergeevitch/whales2human/pull/2848) · @crimeacs with Claude Code · 25 December 2026 · **exploratory, a check of a method** · [Rule](../../experiments/head-and-direction/rule.md) · [Plan](../../experiments/head-and-direction/plan.md) · [Recount](../../experiments/head-and-direction/check.py) · [Tables](../../experiments/head-and-direction/)

**Off Hawaii we asked a hard question of each line of clicks: does it come from one direction, and does each click repeat after the time a sperm whale's head would give?** Of the lines of other animals that could pass, 0 of 487 did, on 21 days. Of the sperm whale lines 1,718 of 4,379 did (39%). That is not enough to call the rule safe: with 21 days, up to 16% of days with other animals could still hold a false line.

It says which clicks are likely a sperm whale's. It says nothing about what they mean.

## The idea

Inside a sperm whale's head a click bounces, so a second pulse follows after a few thousandths of a second. The longer the head, the longer the wait. A chance echo can look the same once. It should not come back at the same delay, at two microphone groups 36 m apart, in clicks from one direction.

A **line** is six or more clicks from one direction within a minute. It passes if two groups of up to 10 clicks show the second pulse 2.5 to 9.5 ms later, at both ends of the towed microphone line, with delays within .2 ms of each other. It must also click no faster than five times a second there. A line **could pass** if it has two groups that slow.

## Result

| Seen by people on the ship | Lines that could pass | Passed | Days that could | Days with a passing line (95% range) |
| --- | ---: | ---: | ---: | ---: |
| **All other animals** | 487 | **0** | 21 | **0 (0 to 16%)** |
| only days that did not help set the rule | 301 | 0 | 9 | 0 (0 to 34%) |
| false killer whale alone | 158 | 0 | 9 | 0 (0 to 34%) |
| Risso's dolphin alone | 37 | 0 | 5 | 0 (0 to 52%) |
| short-finned pilot whale alone | 35 | 0 | 4 | 0 (0 to 60%) |
| **Sperm whales** | 4,379 | **1,718** | 6 | 5 |

**Louder lines pass more often, and only for sperm whales.** So a line that fails is not shown to be another animal. It is often just faint.

| Level over the background | Sperm whale lines that pass | Other animals |
| --- | ---: | ---: |
| under 12 dB | 4% of 74 | 0 of 61 |
| 12 to 16 dB | 10% of 687 | 0 of 145 |
| 16 to 20 dB | 25% of 1,196 | 0 of 115 |
| 20 to 25 dB | 47% of 1,408 | 0 of 94 |
| 25 dB and more | 68% of 1,014 | 0 of 72 |

## What it does not show

- **Few days.** Lines of one day are not independent, so we count days. 72 clean days would be needed to bring the upper end to 5%.
- **12 of the 21 days had helped to set the rule,** with other minutes. On the 9 others it is 0 as well, with a wide range.
- **Pilot whales are nearly untested,** and so are beaked whales: they gave no line at all.
- **"Sperm whale" is what people on the ship saw.** Nobody labelled single clicks. The 92,149 clicks in the passing lines are **candidates, not confirmed clicks**. 97% of them have no other click of their line in the 90 ms before.
- **One survey, one kind of microphone line, five whale days.** One day gives 768 of the 1,718 lines.
- **The rule was fixed before these minutes were scored, but only in our own files.** Nobody outside can check that. The first run stopped for lack of memory before anything was saved. We then changed only how it saves, and 47 minutes gave the same rows as before.

## Who was here before

- The second pulse as a measure of the head is old: Norris and Harvey (1972), and Gordon ([1991](https://doi.org/10.1111/j.1469-7998.1991.tb04807.x)) for living whales.
- @gulldan's [T-2686](../../discoveries/who-clicks.md) uses the same pulses and direction for another question: which of two sperm whales clicks. It also reads the Hawaii array. Our question is whether it is a sperm whale at all.
- Many pages here used these recordings ([S08](../../SOURCES.md#s08-hawaiian-array)). The times in our table can be set beside their click trains.

## Next test

**The same rule, unchanged, on another array with 72 or more days of other animals, pilot whales first.** One passing line there would mean that the rule cannot be used alone. A person who marks 400 of our 92,149 clicks without knowing which are planted wrong ones could say how many are real.
