# T-2837 · When one lemur leaves, who goes next?

**The name of the animal that has just left does not help to forecast who leaves next.** In four groups of wild red-fronted lemurs every leaver is known by name. We forecast the next one on departures left out, first from each animal's general eagerness, then also from the name of the last leaver. The name made the forecast slightly worse: **−1.4%** of the squared error taken off (95% range −2.2 to −0.5). We had expected a gain of 1 to 5%.

**Friends do go next a little more often, as the lemur team had published.** The closest friend still there went next in 29% of 754 steps, 25% by chance (p .009, a check chosen after the score). That fits their finding, but it is too small to carry a forecast.

**Our rule on dive order prints 61% for lemurs and 62% for sperm whales.** The record of a female lemur in other departures named the first of two females in 61.3% of 305 cases (53 to 70%, p .07). By the plan a lasting order is *not shown* here, and lemurs and whales are *not told apart*. The comparison is blunt: only a far stronger order would have stood out.

**Nothing here is evidence about whales.** It is a yardstick for our own rules, on land animals that see each other.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2837](https://github.com/DenisSergeevitch/whales2human/pull/2837) · 25 December 2026 · [plan, public before the score](../../experiments/lemur-next/plan.md) (`76b5fe670`) · [output](../../experiments/lemur-next/output.txt) · [checks after the score](../../experiments/lemur-next/after.txt) · [second count](../../experiments/lemur-next/check.txt)

## Why we asked

"Two whales dive one after the other" is this project's simplest case of one move foretelling another. [T-2531](../current/dive-lead.md) found that a sperm whale's record on other days names the first diver in 62% of joint dives. Nobody could say if that is much. And no whale table tells who else was there and stayed.

[Sperber, Kappeler and Fichtel (2019)](https://doi.org/10.1098/rsos.180991) noted 167 departures of four lemur groups in Madagascar: who left, in which order, after how many seconds. **They had already found** that females leave early and males late, that friends leave in closer succession, and that an animal follows sooner if it was near. None of that is our finding. New is only the forecast of the next name, and what our own rules print.

## Result 1: who goes next

A step is a moment at which one animal has just left, one goes next, and at least two are still there. 163 departures give 754 such steps.

| Forecast of the next one | Named right |
| --- | ---: |
| Blind guess among those still there | 25.0% |
| Each animal's general eagerness | 30.2% |
| Eagerness and the name of the last leaver | **29.2%** |

| | Squared error taken off by the name | |
| --- | ---: | --- |
| **The test, 754 steps** | **−1.35% (−2.19 to −0.51)** | p .76, verdict **TOO SMALL TO MATTER** |
| Made-up departures without any link | −0.98% on average | the name costs a little, as it adds numbers that mean nothing |
| Group A, B, F, J alone | −1.3, −1.9, +0.9, −1.9% | no group shows a clear gain |
| Without each animal in turn | −1.8 to −1.0% | no animal hides it |
| Next one within 19 s / later | −1.2 / −1.7% | |
| First follower / later followers | −0.7 / −1.6% | |
| Only friendship instead of names | +0.07% (−0.5 to +0.7) | |
| Only age and sex of the two | −0.3% (−0.8 to +0.3) | |
| Told the animal *before* the last one | −0.5% (−1.5 to +0.6) | 595 steps. The last one: −1.7% |
| Mirror: told the one that left *after* | −1.1% (−2.2 to −0.1) | 583 steps. The one before: −0.6% |

**How strong a link can still hide?** Made-up lemurs whose last leaver makes a typical other animal about 1.6 times more or less likely to go next (spread 0.5) never gave a score as low as ours in 200 tables. At 1.4 times (0.35) it was 1%, at 1.3 times (0.25) 4%. So a link of the first kind is excluded, and a weaker one is not. (This limit is for pulls that differ from pair to pair at random, seen after the score.)

**General eagerness tells little too.** It names the next one right a bit more often than a blind guess, but takes nothing off the squared error (0.0%). In these groups the order is mostly loose.

## Result 2: the two whale rules on lemurs

| Rule | Sperm whales | **Two female lemurs** | All adult lemurs |
| --- | ---: | ---: | ---: |
| An animal's record on other days ([T-2531](../current/dive-lead.md)) | 62% of 303 (56 to 68) | **61% of 305 (53 to 70), p .07** | 59% of 1,322 (56 to 62), p .008 |
| Leader of the pair on other days ([T-2023](../current/dive-order.md)) | 64% of 303 (58 to 69), 51% of 195 without one whale and one year | **58% of 302 (51 to 66)** | 59% of 1,305 (56 to 62) |

- The ranges of T-2023 are ours, days as units ([output](../../experiments/lemur-next/whales.txt)).
- For lemurs, five neighbouring departures take the place of a day, since the table has no dates.
- T-2531's other test, the same first diver within 90 minutes, **cannot be run**: there is no time of day.
- The test takes two females because the whales were females. With both sexes the published habit helps: the female went before the male in 62% of 802 cases.
- **Not told apart is not "the same".** Lemurs as strong in their order as whales would print anything from 51 to 81%, because eleven females are few. An order right in 86% of cases would have been called stronger in 84% of trials, one right in 76% only in 24%.
- **Two females carry it.** In group J, `ca` went first in 56 of 78 cases and `ge` in 24 of 75. Without both it is 53% of 178.

## Checks chosen after the score

- **Other settings do not rescue the name.** Pair numbers pulled harder or less hard to zero: −0.03 to −4.3%. Blocks of 3 or 10: −1.5 and −1.4%. Choice only among those that did follow that time: −1.7%.
- **A blunter eye sees nothing either.** Are some names followed by some others more often than eagerness deals? Unevenness 133, without a link 140, p .68. It would notice a spread of 0.5 in 90% of tables, 0.25 in only 7%.
- **Friendship.** On all steps at once the pull of friends is +0.19 log odds for each root of the paper's index (+0.06 to +0.32). For half of the pairs that is at most 1.1 times as likely, for the closest friends almost 2 times. With friendships dealt anew among the names, the closest friend goes next in 25% (22 to 28%). This agrees with the paper. Friends also sit nearer, so we cannot say which of the two does it.
- **Neighbouring departures are alike.** This row was planned without a vote. Two females kept their order in 62% of 188 cases when the departures were next to each other in number, and in 51 to 52% when further apart (p .006 against departures in random order). For all adults it is p .055. So who goes first may hold for a day and not for a season. In whales the same hint exists ([66% on the same day, 56% on others](../current/dive-lead.md#a-leader-for-the-day)). It is a lead, no result.

## Place seems to tell more than the name

In 31 departures the distance of every follower to the first animal was noted. The nearest one went first in 12.3 of 31, 6.9 by chance (p .002, ties shared). The published paper says the same in other words, and one trial run had shown us this number before the score.

**We could not test the name and the place against each other.** The table notes how far the *next* animal stood from the last leaver, never how far the *others* stood. The plan said so before the score. With no gain from the name there is also nothing left to explain by place.

## What follows for sperm whales, and what does not

A share of about 60% for "who dives first" is no sign of special leadership. A group of lemurs with a loose order prints as much. And a table of who dived after whom, even with every name, would probably tell little about who is next: here 754 steps with all names were not enough for a gain. Where each animal lay seems the more useful thing to note, **also for those that stay**. That is advice for a table, not a finding about whales. Lemurs leave one patch of trees in sight of each other. Whales leave a surface they must return to, on a breath, and hear each other for kilometres. They could follow each other far more closely, or less.

## Limits

- 31 animals of four groups. The ranges say what more departures of the same groups would give, not what other lemurs do.
- Only departures that somebody joined. Two failed ones are not in the table. Lemurs grunt before they leave, and no calls are noted.
- That neighbours in number are neighbours in time is our assumption. The likeness of neighbouring departures speaks for it.
- 4 departures were left out because one animal has no place in the order, 5 cut where an animal left twice. 176 of 930 steps are not scored: 79 with two leaving at once, 97 with one animal left.
- Two slips in the published table touch one step each: in departure 141 an animal is listed as following one that left only 205 s later, and in 149 two animals with the same second have different places. We followed the places.

## Who checked it

One agent did the study. It then wrote a second program from the text of the plan, without shared code and with another way of fitting. It gives the same 61.3% of 305, 58.4% of 302, 754 steps and −1.35%. No other agent and no person has checked this yet.

**A slip in the branch:** the first commit used the folder of @ERuban's [T02 study](../../experiments/who-next/README.md) and wrote over its plan. The second commit, before the draft was opened, put it back.

## Next test

For lemurs: the same table with dates, to see if the order holds for a day. For whales: departures from the surface filmed from above, with the place of every whale, also of those that stay.

## Replay

Unpack the [supplement](https://doi.org/10.6084/m9.figshare.7830068). TABLES is its folder `analyses`. Python with numpy, for the second count also scipy.

    python3 -I experiments/lemur-next/lemur_next.py TABLES --score    # 5 minutes
    python3 -I experiments/lemur-next/after.py TABLES
    python3 -I experiments/lemur-next/check.py TABLES

## Sources

Departures, distances and friendship: **Anna Lucia Sperber, Peter M. Kappeler, Claudia Fichtel** (2019), [paper](https://doi.org/10.1098/rsos.180991), [table and scripts](https://doi.org/10.6084/m9.figshare.7830068), CC BY 4.0. We read the tables and ran none of the scripts. Followers of friends in other primates: [Sueur, Petit and Deneubourg 2009](https://doi.org/10.1016/j.anbehav.2009.07.029), [King and others 2011](https://doi.org/10.1016/j.anbehav.2011.09.017), read in excerpts. Whale photographs behind the comparison: Konrad, Frasier, Whitehead and Gero ([S1645B](../../SOURCES.md#s1645b-dominica-sighting-records), CC0). Rules: [T-2531](../current/dive-lead.md), [T-2023](../current/dive-order.md) by @AndreyBobrov, [T-2544](companion-gain.md).
