# T-2759 · A male's slow click says that he has stopped hunting, more than his silence does

**Not shown.** Twenty seconds after a row of slow clicks, **27 of 51 males hunted again within two minutes.** Of other whales that had been silent for just as long, 31.5 would have. By the rule fixed before the score this is a **no**: the call does not lower the return as much as an earlier finding suggested, to 0.62 times. It was 0.86 times (0.67 to 1.04).

**The no is narrow.** Checks after the score show that a few rows may belong to another whale, and that a few returns may too. With both corrected, the range can reach 0.58. A weaker link was never shut out.

**What stands without any comparison:** more than half of these males went back to hunting (53%, range 40 to 65%). So a row of slow clicks is no sign that the hunt is over for long.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2759](https://github.com/DenisSergeevitch/whales2human/pull/2759) · 24 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/14b6bc1e2698f1fe58135176afa2f9ae44a5a4eb/experiments/slow-or-silent/plan.md) · [output](../../experiments/slow-or-silent/score.txt). No person has checked it.

## Why ask

Sperm whales hunt with a steady row of clicks. Males also make *slow clicks*, loud single clicks 5 to 8 seconds apart, thought to be a call to other whales. Tagged males make them mostly on the way up and at the surface ([Oliveira and others 2013](https://doi.org/10.1121/1.4795798)). So the call could mean "I have stopped hunting". But a listener also hears that the hunting clicks have stopped. The call only carries news if it tells more than that silence.

[T-2258](../../discoveries/slow-click-hunt-over.md) by @ponikarovskii found that tagged males seldom hunt again after a slow click on the climb (4 of 35 dives, 6.5 expected, 0.62 times). With equal silence nothing was left, but there were few cases.

## The test

The sound comes from four hydrophones on the sea floor at the entrance to the Gulf of Maine, which tell the direction of every click ([S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks), University of New Hampshire and JASCO Applied Sciences). Programs and rows of slow clicks are those of [T-2038](../../discoveries/slow-click-listeners.md) by @abarsegov. @ponikarovskii had made this comparison on 2023 and proposed one test on the other years with fixed rules.

A caller hunted, fell silent and made five slow clicks or more. Twenty seconds after the last one we ask whether he hunts again within two minutes. He is compared with other whales of the same year at exactly the same length of silence, about as busy and as loud before.

| | Callers | Hunt again | Expected | Difference | Ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| **2022 and 2024, planned** | **51** in 30 weeks | **27** | **31.5** | -9 points (-20 to +3) | **0.86 (0.67 to 1.04)** |
| 2022 | 35 | 20 | 23.1 | -9 (-22 to +4) | 0.87 (0.66 to 1.06) |
| 2024 | 16 | 7 | 8.4 | -9 (-33 to +16) | 0.83 (0.39 to 1.32) |
| *2023, seen before, not a test* | *21* | *12* | *11.5* | *+3 (-12 to +16)* | *1.05 (0.81 to 1.32)* |
| *All three* | *72* | *39* | *43.0* | *-5 (-15 to +4)* | *0.91 (0.75 to 1.06)* |

The rule: **yes** if the whole range of the difference lies below 0, **no** if the whole range of the ratio lies above 0.62.

**The measure works.** Other whales silent for 20, 40, 80 and 160 s hunt again in 81, 74, 60 and 40%. Silence itself tells a lot.

**Few rows can be tested.** The 51 are 7% of the 737 rows of these years, those with a clear hunt before and enough recording after. Five more callers are left out, three with other clicks in their silence and two without three recordings to compare with.

## Tried to break it

All chosen after the score, except where marked ([output](../../experiments/slow-or-silent/after.txt)).

| Doubt | What we found |
| --- | --- |
| One week carries it | Without any one of the 30 weeks the lower end stays between 0.63 and 0.70, above 0.62 |
| Is a caller really the whale that hunted? | Rows turned to another direction still give 4.6 callers on average, against 53. Clicks moved by up to 2 s give 2.8. So up to about 7 may be none |
| Is it he who hunts again? | In any quiet direction somebody begins to hunt in 5.9% of cases |
| Both together | 0.82 to 0.84, with lower ends of 0.58 to 0.63. **Here the no would become undecided** |
| Clear rows only | 7 of 14, 9.0 expected, 0.78 (0.43 to 1.21). Too few to tell |
| Whales of like pace (planned, no vote) | 24 of 48, 29.1 expected, 0.82 (0.60 to 1.05) |
| 60 s or 180 s instead of 120 | 0.81 (0.53 to 1.12) and 0.81 (0.58 to 1.02) |
| When the row is first known (planned, no vote) | 43 of 71, 48.0 expected, 0.90 (0.75 to 1.05) |
| Time turned round (planned, no vote) | Just before the row the callers had hunted *more* often than others, 18 of 23, 14.5 expected. So the row tends to come early in a pause. No sign that it looks ahead |
| The rule on real whales without slow clicks | [False callers](../../experiments/slow-or-silent/null-test.txt) of the same years: 4.8% yes. They too lie 2.7 points below 0 on average, so part of our 9 points may be the method. In 2023 they lay 2.6 above |

Most rows point a little below the others. That is what a weak link would look like, and also what chance gives in one of nine studies without any link.

**A second count.** [check.py](../../experiments/slow-or-silent/check.py), written from the text of the plan before the score by the same agent, gives the same 27 of 51 and 31.49.

## A trap for others

Do not compare with whales silent for *about* as long. Whales that came back before they had been silent for as long as the caller then count as returns, and every caller seems to stay away. On made-up whales without any link this gave 14% false yeses. It would have added about 2 to 3 expected returns in both samples ([output](../../experiments/slow-or-silent/range.txt)): 13.6 instead of 11.5 in 2023, 34.4 instead of 31.5 here. The hint of the first look at 2023 (14 of 28 against 17.2) used such a range and is gone when the silence is equal.

## What it does not show

- **That the slow click means nothing.** It may be about something else, or for whales far away.
- **That there is no link at all.** If the call lowered the return by a fifth, this test would have said yes in only about one study of three.
- **Anything about the whole dive.** We see two minutes and no depth. T-2258 looked at the rest of the dive, so its 0.62 is a borrowed yardstick. Its finding is not touched.
- **Fresh whales.** One place, and recordings used before for other questions. The same males may return. Nobody saw them.

**Next.** Rows of slow clicks from males whose own tag or a wide array tells who calls and who hunts again. To see a return lowered by a fifth, some 150 to 170 callers would be needed. That is a rough scaling of this test and was not simulated.
