# Plan: all seven places, whole encounters and days as units, and the times between

Written 27 December 2026, before any drift of a southern ship was scored at a time between 180 and 360 s. Owner @codeproger, with Claude Code (Opus 5.6). It follows [the first plan](plan.md) of this folder and belongs to the same pull request.

**Why.** The row of T-3175 speaks of 154 new whales at seven places, likeness +0.33. A turning recorder was tested against it at two times only, 180 and 360 s after the hunters. Our [look at the times between](between.txt) found that what ships in the Gulf leave over is most alike right there, +0.47 at 240 s. The new whales are heard 228 s after their hunters. So the [fifth plan](../newcomer-course/plan-turns-on.md), which held for all seven places with ships further south, looked past the time that counts. So did we.

**Two more weak points, of our first plan too.** Strangers were drawn one by one, though several new whales come from one encounter. And ships were drawn again by passage, not by day.

**Seen already.** Everything in the first plan and its outcome: the Gulf ships at all times from 180 to 360 s, by single whales and passages. For the south 180 and 360 s, from the fifth plan: likeness of the drifts +0.15 and +0.26, whales reached in 0.25 and 0.70%. The south alone at 180 s: 6.3%. [What follows without a southern rate](seven-before.txt): strangers without a turn, made-up turns, the number of ships. **Not seen:** any southern ship between 180 and 360 s, and any score with whole encounters as units and real ships.

**Closest result:** the fifth plan. **Shared encounters:** the whales are those of T-3175, and nearly all ships were used before. This is an audit of a published verdict and no new evidence for the whales. **What tells the explanations apart:** if recorders turn for minutes on end, southern ships are as much alike at 240 s as those of the Gulf or more, and strangers with such turns reach the whales in 5% of tries or more.

## The test

[`seven.py`](seven.py) `score`, once.

1. **Whales:** the 154 of [`elsewhere.py`](../newcomer-course/elsewhere.py). In each try **every encounter gets the hunters of one other encounter**, of the same place if there is one.
2. **Turns:** each recording gets two stretches of three minutes of one ship. The hunters get the first, the new whale the second. For Gulf whales the ships are those of the first plan, new and old. For the others they are those of the recorders in [#3294](https://github.com/DenisSergeevitch/whales2human/pull/3294), with the rule of the fifth plan: less than 3 degrees a minute left over. Stretches begin at every half minute.
3. **Time between the two:** each recording's own, to the nearest half minute from 180 to 360 s. Then once more with every recording at 210, 240, 270, 300 and 330 s.
4. **Uncertainty:** the ships are drawn again by whole **days of a recorder**, 400 times.

| At each recording's own time | At all five times between | We say |
| --- | --- | --- |
| Below 5%, and below 10% in 95% of the draws | the same | **A turn alone does not make it** |
| 5% or more | | **A turn stays possible** |
| Anything else | | **Open** |

Two readings have a vote: **all 154 whales**, for the README row, and **the 83 of the Gulf**, for what our first plan said.

**The 71 whales south of the Gulf get no verdict.** Their likeness is +0.25 and by itself not shown (p .055). Strangers reach it in 6.8% without any turn, so no ship could bring that below 5%. We print the numbers.

## What could this study detect?

Made-up ships with the rates of the published stretches of #3294 (root mean square 0.66) and a given likeness from the hunters' time to that of the new whale. **All pairs of one recorder and day are the same pair,** so the units are days, 61 for the Gulf and 52 for the south at most. The whole rule on 60 sets a line, seeds 0 to 59 ([output](seven-power.txt)):

| Likeness of the two stretches | All 154: a turn alone does not make it | Open | A turn stays possible | The Gulf alone: does not | Open | Stays possible |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.00 | 97% | 3% | 0% | 93% | 7% | 0% |
| 0.25 | 72% | 25% | 3% | 47% | 42% | 12% |
| 0.50 | 8% | 27% | 65% | 3% | 12% | 85% |
| 0.75 | 0% | 2% | 98% | 2% | 0% | 98% |

So for all 154 a turn that lasts, 0.5 or more, is seldom let through, and one that does not last seldom blocks. For the Gulf alone the test is less sharp: at 0.25 it is a coin toss.

## What follows

- **All 154, a turn alone does not make it:** the README sentence of this pull request stays, now for the seven places it speaks of.
- **All 154, a turn stays possible:** the sentence "A recorder that turns a little would do the same" goes back to the README, the page of T-3175 and the logs.
- **All 154, open:** README, page and logs say that ships leave it open.
- **The Gulf alone** decides in the same way what the page says about the Gulf, whatever single whales gave.

**We expect** the first for all 154. For the Gulf alone we do not know: made-up turns with the drift and the likeness of its ships at 240 s come close to the limit.

No vote: likeness of the southern stretches at each time, only the ships of the four places where the whales are, every recorder with a ship in the tables, and the first plan's way with single whales.

## What it cannot show

That recorders stand still, or that a turn makes no part of the likeness. Ships and whales were heard on different days. A shared course is no sign that whales listen to each other, and the progress bar cannot move.

## Outcome

Scored once on 27 December 2026, after this plan was public in `2cf5acbcb5` ([output](seven-score.txt)). By the table both readings say "a turn alone does not make it". **We withdraw that. The test counts the turn twice, which favours the claim. Put right, ships leave it open for all 154 whales, and for the Gulf a turn stays possible.**

| Strangers as much alike as the whales in | Own time | Days drawn again, 95% below | Highest of 210 to 330 s | Days drawn again, highest |
| --- | ---: | ---: | ---: | ---: |
| As planned, all 154 | 0.9% | 2.6% | 1.7% | 4.1% |
| As planned, the 83 of the Gulf | 2.9% | 6.8% | 4.3% | 9.2% |
| **Turn counted once, all 154** | **2.3%** | **8.1%** | **4.7%** | **16.9%** |
| **Turn counted once, the 83 of the Gulf** | **7.1%** | **22.1%** | **13.6%** | **48.7%** |
| Limit | 5% | 10% | 5% | 10% |

**The error.** If a recorder turns, the heard drift of a whale is its own part and the turn. The program takes the heard drift whole and puts a ship's turn on top. Its strangers move more than any whale did, and the surplus hides the likeness that a turn makes. The plans before this one do the same. A second agent, asked to break the result, found it after the score. We then wrote [`twice.py`](twice.py) ([output](twice.txt)): the whales' own part is made smaller, for each region and for hunters and new whales apart, until own part and turn have the root mean square of what was heard. In the Gulf 0.49 and 0.56 are left of it, further south 0.90 and 0.86.

This correction was made after the score and has no vote of its own. It can only take a verdict back, and that is what we use it for.

- **How much of it is a turn?** All of the above takes everything that ships leave over as a turn. If it is half, all 154 are reached in 0.8 to 1.3% and the Gulf in 2.2 to 3.2%, days not drawn again. We have no measurement of the share.
- **Each recording has its own turn here.** With one turn for a whole encounter, counted once, it is 8.6% for all and 19.5% for the Gulf.
- **Much rests on one place.** Without the 25 whales of Jordan Basin in 2023 the likeness is +0.25, reached in 2.4% without a turn and in 10.2% with one counted once. Fewer whales are a part of that.
- **The Gulf sat on the limit even as planned.** With other seeds the highest of the draws at 330 s is 9.2 to 10.6%.
- **Southern ships** do not show a turn that goes on, +0.01 (-0.29 to 0.33) at 240 s, those of the Gulf do, +0.41 (0.21 to 0.58) ([output](seven-look.txt), with the other looks named above).
- **Recounted by two more agents of ours,** whose programs are not kept here. One rebuilt the planned test from the words of this plan alone and agrees with the first two rows. The one that found the error put it right with a program of its own and gets the same two verdicts. No person has recounted it.

**Two sentences above are wrong.** "No ship could bring that below 5%", of the 71 whales further south: a turn that does not last adds noise and would bring it to 4.9 or 4.7%, as our own output says. So a pass there would have meant nothing. And the table of power does not say how often a likeness made by a turn is let through. It says what other ships would have given for the same whales, with 1,500 tries and 40 draws in place of 20,000 and 400.
