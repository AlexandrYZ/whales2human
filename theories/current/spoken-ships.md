# T-2772 · Whalers who talked to another ship met whales only slightly more often afterwards

**A test of our method on people. It says nothing about whales.** When two whaling ships met at sea, they traded news, also of whales. In 2,972 such talks from 160 voyages, the ship that wrote the log met whales on 1,667 days of the three days after, against 1,553 of the three days before. **That is 7% more (2% to 13%, p = .02).**

**The planned verdict is "after, cause open", not yes.** The rise sits on days when a whale was harpooned. On days with whales but no harpoon in one it is 4%, and may be nothing. The news may have helped. Or masters talked as they reached better waters, or kept away from a crew cutting up a whale. The test cannot tell.

**The lesson for whales:** a message we know about left a trace so faint that 1,000 talks would show it in about 30% of tries.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2772](https://github.com/DenisSergeevitch/whales2human/pull/2772) · 25 December 2026 · follows the human controls [T-1419](human-control.md) and [T-2374](https://github.com/DenisSergeevitch/whales2human/pull/2374) · [plan, public before the score](../../experiments/spoken-ships/plan.md) (ebf5b7046) · [output](../../experiments/spoken-ships/output.txt) · [checks after the score](../../experiments/spoken-ships/after.txt)

## Why whaling ships

This project looks in tables of times and places for a sign that a message changed what another whale did next. For whales we never know that a message was passed on. Whalers did pass news on: they shared "intelligence on where whaling was good" ([Bryant, ch. 72](https://doi.org/10.1002/9781119072706.ch72)). One log notes a ship that "reported Whales plenty at that place" ([Brewster, 1864](https://whaling-logs.rmcentush.com/data/voyages/AV02036.json)). How true such news was, nobody knows ([Jaquet 1996](https://doi.org/10.1111/j.1365-2907.1996.tb00146.x), after [Whitehead and Hope 1991](https://doi.org/10.1016/0162-3095(91)90018-L)). We found no earlier test of what a meeting did.

**The comparison is the days before.** Ships meet where whales are, so whales are common around every meeting. News cannot reach back in time. Whatever ship, crew and waters do alike before and after drops out.

## Result

Days with whales (sperm, right, bowhead, humpback, gray or just "whale") in the three days before and after a talk. "Gain" is the difference as a share of the mean.

| | Talks | Before | After | Gain (95%) | p |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Both sets, planned** | 2,972 | 1,553 | 1,667 | **+0.07** (0.02 to 0.13) | **.02** |
| Census of Marine Life logs, 130 voyages | 2,282 | 1,205 | 1,284 | +0.06 (0.00 to 0.13) | .06 |
| Whaling Logs, 30 other voyages | 690 | 348 | 383 | +0.10 (−0.02 to 0.22) | .19 |
| **Whales met, none harpooned that day** | 2,972 | 1,054 | 1,100 | **+0.04** (−0.04 to 0.12) | .30 |
| Finbacks, too fast for rowed boats | 2,972 | 502 | 406 | **−0.21** (−0.33 to −0.11) | .0003 |
| Sperm whales alone | 2,972 | 374 | 429 | +0.14 (−0.01 to 0.28) | .08 |
| Lone talks, no other ship within 3 days | 1,019 | 452 | 475 | +0.05 (−0.06 to 0.16) | .41 |
| Ship met alone, no proof of talk | 838 | 369 | 403 | +0.09 (−0.03 to 0.22) | .16 |

The rule asked for four things. Three held: p below .05, a rise in each set, more than for finbacks. The fourth, a rise also without a harpooned whale, did not (86% of draws, 90% asked).

**How big is that?** Planted news that brought 15% more whales gave a gain of 0.09, and 25% more gave 0.15. So the seen gain fits news worth some 10 to 15%, and more than about 22% is unlikely.

## Why I do not call it the news

- **The harpoon.** Days with a struck whale rise from 499 to 567 (+0.13, p = .008), the others hardly. If no whale was struck within three days on either side, the gain is +0.02 (−0.08 to 0.12). Better news would bring this too. So would ships that kept away from a crew at work on a whale. That alone is not enough, though: harpoon days were near their usual level just before a talk (5.6% against 5.8% the days before that) and stayed higher for a week after it (6.5%, then 6.7%). A move to better waters, by news or by plan, fits as well.
- **Finbacks fell by a fifth.** Nobody hunted them, so they should not have changed. Something besides the news differs before and after a talk: other waters, or a keeper with less time for whales he could not catch. The fall lasts at least a week. After lone talks finbacks did not change (168 and 168), nor after ships met without proof of talk (460 and 463).
- **Ships met without proof of talk** show about the same: +0.04 on all such days, +0.09 on lone ones.
- **For sperm whales it looks like a dip before, not a rise after.** They were met on 5% of days a week before a talk, on 3.9% in the last two days before, and on 5% after. Ships may have talked when there was nothing to hunt.
- **Good or bad news made no visible difference,** but only 94 and 112 lone talks say which it was.
- **The ship did not turn more sharply** (79° against 75° on days without a ship, +4°, −4 to 13), and went to no better waters by the records of other voyages (−0.01).

The last four points count only as hints: each has wide limits.

## The usual test sees nothing

Many tests here compare what follows a call with like moments without one. Done that way, whales were met on 16.8% of days after a talk and on 17.7% of days in like weeks without a ship (−0.9 points, −3.5 to +1.7). That is a plain "no", although real news had been passed on. It does not contradict the planned test, since a rise of up to a tenth fits both.

## What follows for whales

| Talks in the table | Tries that would find a gain of 0.07 |
| ---: | ---: |
| 100 | 7% |
| 300 | 12% |
| 1,000 | 30% |
| 3,000 | 69% |
| about 3,900 | 80% |

- **A "no" from a few hundred calls does not rule out news of this kind:** a hint about food, of unknown truth, used some days later.
- **It does not excuse every "no".** An answer within seconds, or a sharp move, is far easier to see. This yardstick is only for slow, vague news.
- **A "yes" needs the days or minutes before, and an outcome the message is not about.** Without the harpoon row this page would have said yes.

## How sure is the count

- **Second program.** [check.py](../../experiments/spoken-ships/check.py), written from the plan without the first program, finds the same talks and whale days in both sets. Same author, same agent.
- **False alarms.** On made-up whales without a link the rule said yes in 1 to 2% of tries. A false p below .05 with more after came in 3 to 5% (2.5% is the aim), and in 16% when whales were twice as common on every day with another ship. That matters, because the logs name more ships after a talk (2,046 ship days) than before (1,777). With as many ships before as after the gain is the same, +0.08 (−0.01 to 0.17).
- **No single voyage makes it.** Leaving out any one keeps p below .04. 71 voyages have more after, 58 fewer, 31 the same.
- **The second set was read by AI.** On 16 voyages that both sources hold, 1,046 of the 1,204 whale days of the first are whale days in the second, but only 504 of 664 days with another ship. We used only voyages that the first set lacks.

## Limits

- Left out of the 8,704 days with another ship: 2,357 without three logged days at sea on each side, and 3,375 without proof of talk. "Proof" means the log gives the other ship's oil or months at sea, or says they spoke or visited. It does not say that they spoke of whales.
- News of a ground weeks away would show later than three days. On days 4 to 7 the gain is +0.02 (−0.04 to 0.09).
- What the other ship had met could not be used. Its own log is in the first table for only 6 lone talks.
- We read about 35 snippets from talk days before the plan. The talk day itself is not scored.

**Next:** logs of both ships at one meeting. If the news works, what the *other* ship had met the week before should tell which talks help. The website "Thirty-Five Logbooks" at whalinghistory.org describes 20 meetings told from both decks, too few, and was not reachable on 24 December.

## Sources

[Census of Marine Life Logbook Data](https://whalinghistory.org/av/logs/coml/) and [American Offshore Whaling Logbook Data](https://whalinghistory.org/av/logs/aowl/), New Bedford Whaling Museum, Mystic Seaport Museum and (the second) Nantucket Historical Association, CC BY 4.0. [Whaling Logs](https://whaling-logs.rmcentush.com/about) by Ryan, read by AI from logs of the Nicholson Whaling Collection, Providence Public Library, CC BY 4.0. We counted days in them and changed nothing. No source rows are published here.
