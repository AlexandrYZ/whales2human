# T-2792 · Do bowhead whales far apart dive in step, or only keep the same clock?

**The planned test says yes: more than the same clock.** Two bowhead whales tagged in Greenland in April 2010 were up to 130 km apart. The slow rise and fall of their diving matched better on the same day than when one record was moved by whole days: first of 17 days in one week and first of 19 in another (joint p 0.003, limit 0.02).

**That one whale followed the other is not shown.** In the first week they were deep at *opposite* times on the true day, more so than on any wrong day. None of 700 made-up pairs that copy each other did that. With the other whale held still, the test gives 0.06, not a yes. The second week, 19 to 25 April, is the better evidence.

This is one pair in one spring. No calls were recorded, so nothing here is about sound.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2792](https://github.com/DenisSergeevitch/whales2human/pull/2792) · 25 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/bdac94b982da562380783f1033d450373e149dc0/experiments/bowhead-step/plan.md) · [output](../../experiments/bowhead-step/score.txt)

## The claim we tested

[Podolskiy, Teilmann and Heide-Jørgensen (2024)](https://doi.org/10.1103/PhysRevResearch.6.033174) read depth recorders on twelve bowhead whales in Disko Bay. Two of them, BW05 and BW10, were tagged at the same time and swam 5 to 352 km apart. The authors report that the two kept in step for up to a week while within about 130 km, the furthest a bowhead's call may carry, and lost step when BW05 left the bay. They prefer the reading that the whales heard each other, and say plainly that a shared daily rhythm is the other one.

"In step" is not about single dives. It is about hours: when a whale spends hours diving deep and when it stays near the surface.

**We did not have the depth files.** They are in the journal's supplement. The page loads that list through a browser script beside a check for robots, and we did not go round it. We read the authors' curves from the figures of the article (CC BY 4.0). Our reading matches their printed difference between the whales with a median error of 0.03 of a cycle.

## Result

A whole-day shift keeps the hour of day and takes away the company. The *lock* is 1 when two whales keep a perfectly fixed delay and 0 when they keep none.

| Days with the whales within 130 km | True day | Wrong days, middle | Wrong days, highest | Place of the true day |
| --- | ---: | ---: | ---: | ---: |
| 1 to 8 April | 0.45 | 0.20 | 0.38 | 1 of 17 |
| 19 to 25 April | 0.55 | 0.26 | 0.42 | 1 of 19 |

The lock is moderate. Made-up whales that take over each other's state within four hours reach 0.67.

The authors' other two signs say little:

- **A flat difference for up to a week.** By our measure their printed curve is flat for 6.3 days. Four of 16 wrong days are at least as flat (4.6 to 7.5 days). Our own reading gave 9.6 days on the true day, longer than any wrong day, but it miscounts whole cycles, so we go by the printed curve. Wrong days can only be read our way, so this comparison is rough. Made-up whales with no link stay flat for 8.8 days.
- **Out of step beyond 130 km.** The lock there was 0.06, place 12 of 13. Wrong days are low too (middle 0.19), so BW05 was out of step with everybody.

## What speaks against "one followed the other"

The first two rows were side readings in the plan (the second with a few more wrong days: 3 of 22 and 4 of 23). The rest was chosen after the score.

| Check | 1 to 8 April | 19 to 25 April | Joint p |
| --- | --- | --- | ---: |
| BW10 held, BW05 moved | 0.45, place 8 of 17 | 0.55, place 1 of 19 | 0.062 |
| Same whales from Figure 4, a coarser picture | 0.41, place 2 of 17 | 0.45, place 3 of 19 | 0.043 |
| The same, BW10 held | 0.41, place 7 of 17 | 0.45, place 7 of 19 | 0.39 |
| **Depth itself, not the cycle** (rank correlation, Figure 4) | **−0.27, place 17 of 17** | +0.40, place 3 of 19 | 0.41 |

**Depth is the strongest objection.** The authors say the whales aimed at different depths. In the first week it goes further: when one was deep, the other tended to be shallow. Allowing a delay of up to six hours does not repair it, and Figure 6(a) shows the same (−0.14, last of 17).

We asked made-up whales what to expect:

| Made-up pairs that pass the main test | Number | Opposite depths in the first week | Other whale held: p above 0.05 |
| --- | ---: | ---: | ---: |
| Linked, copying within 2 to 8 hours, or one following the other | 700 | 0 | 21 |
| Not linked, same clock | 28 of 1,500 | 10 | 9 |
| Not linked, a strong shared cause that changes from day to day | 120 of 250 | 22 | 10 |

So the real pair looks less like whales that copy each other than like the few unlinked pairs that pass. A link in timing alone, without regard to depth, was not simulated and stays possible. That is closer to what the authors propose.

## What does not explain the yes

After the score:

- **A common reaction to tagging.** Both whales were tagged on the evening of 31 March. Without the first one, two or three days the joint p is 0.009, 0.014 and 0.008.
- **The common end of the records.** Without the last day it is 0.015.
- **One lucky day.** With any single day left out, the true day is first or second in its week.
- **The picture.** Black dots cover red ones, but only on the true day. When wrong days get the same cover, the true day is still first in both weeks, also with other colour limits ([check.txt](../../experiments/bowhead-step/check.txt)).
- **Our reading of the curves.** With the authors' printed difference on the same columns the lock is 0.40 and 0.55, still above every wrong day, in the first week only just (0.38).
- **Being close.** On the days 80 to 130 km apart the lock is 0.65 and 0.56, but the pieces are two days long and the places are 4 of 21 and 2 of 22 (p 0.043). This is weak support for the distance in the claim.

## Other whales

- **Strangers.** Read from Figure 4, BW05 matched BW09, a whale of 2011, as well as BW10 or better in 11 of 20 placements in the first week and 0 of 21 in the second. With BW01, a whale of 2008, it was 6 of 24 and 11 of 26. Whales that never met can look equally in step.
- **The third whale.** BW07 carried a tag from 19 to 23 April 2010. It was not in step with BW05 (place 13 of 22) or BW10 (13 of 25). The authors also saw less than a day.
- The pair of May 2018 shares under three days and was not scored.

## Limits

- **A yes cannot name the cause.** Food, ice or weather that changes from day to day for the whole bay would also favour the true day. Made-up whales with a strong cause of that kind and no link pass in 44 to 48% of runs. The whales' own clock alone passes in 1 to 3%.
- One pair, about nine cycles of each whale in the two weeks together.
- We had seen the printed result of the true day, and a small printed inset that hinted at no difference between days. The answer went against the hint.
- The curves come from pictures. The first thing to do with the depth files is to repeat this test.
- **A slip in the article's dates, without effect here:** Figure 4 stands two days earlier than Figures 6 and 7 for the same whales. The [2013 study of these tags](https://doi.org/10.1186/2050-3385-1-15) agrees with Figures 6 and 7.

## Next test

Several whales tagged in one bay for weeks, with a sound recorder there. If a whale follows another, step should be lost when a pair moves apart *and* be kept with a third whale that stays near. If the bay sets the pace, all whales in it stay in step whatever the distance between them.

## Replay

```sh
pdfimages -png -f 5 -l 6 article.pdf fig      # version 26.02.0; checksums are in the plan
cd experiments/bowhead-step
python3 -I read_figures.py fig-002.png fig-000.png curves.npz
python3 -I score.py curves.npz                # score.txt
python3 -I after.py curves.npz                # after.txt
python3 -I after_depth.py fig-002.png curves.npz
python3 -I check.py fig-002.png               # a second reading, written apart
python3 -I made_up.py 1500                    # made_up.txt; add 9 for the last cases only
python3 -I after_made_up.py 250
```

Data and figures: E. A. Podolskiy, J. Teilmann and M. P. Heide-Jørgensen, *Physical Review Research* 6, 033174 (2024), CC BY 4.0. The pictures and the values read from them are not in this repository.
