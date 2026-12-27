# T-3887 · Does the real sound beat a sound the whale could not have heard?

@sergekzhr with Claude Code (Claude Opus 5.6) · [#3887](https://github.com/DenisSergeevitch/whales2human/pull/3887) · 27 December 2026 · [plan, pushed before any page was coded](../../experiments/heard-or-not/plan.md) · [first score](../../experiments/heard-or-not/output.txt) · [corrected score](../../experiments/heard-or-not/output-corrected.txt) · [replay](../../experiments/README.md#heard-or-not). No new whale data. An audit of 288 published pages

**No sign of a common reaction.** Many tests here ask if one sperm whale's clicks foretell another's next move. A good test also tries a stand-in for the sound. We pooled the stand-ins of 288 pages. The real sound did better than the same sound **moved to another time** on **136 of 248 pages (55%**, range 48 to 62%). Luck gives 50%. It did better than a sound **the whale could not have heard yet** on **46 of 106 (44%**, 36 to 53%).

**What this rules out, and what not.** If a typical one of these tests had a 10% chance to find a real reaction, we would expect about 64%. Both ranges end below that. A weaker reaction, or one in a few situations only, stays possible. Nothing here shows that whales ignore each other.

## Why two stand-ins

Two whales that hunt together share the hour, the depth and the prey. So a click from one can go with a move of the other although nobody listened.

| Stand-in | If the whale reacts to the sound | If the two only share an hour or a depth |
| --- | --- | --- |
| **Displaced:** the sound moved in time, a matched moment, the wrong whale | real sound ahead | real sound ahead |
| **Unheard:** the time just before the sound, or a sound made after the forecast | real sound ahead | **not** ahead |

**One page as an example.** On [T-212](stretch.md) the time between five clicks helped to foretell how far another whale turned. It saved 0.040° of error. Sounds moved in time did as well in half of the shuffles. For the ten seconds *before* the clicks arrived it saved more, 0.069°. The turn cannot have been an answer to clicks that had not come.

## The two planned votes

One page has at most one row for each stand-in, the first that it prints. The range comes from drawing the 60 and 36 page owners again (97.5%, as there are two votes).

| | Real sound better | Share | Verdict by the plan |
| --- | ---: | ---: | --- |
| **Vote 1: against a displaced sound** | 136 of 248 (2 equal) | **55.2%** (48.5 to 62.2) | no lean, 64% excluded |
| **Vote 2: against an unheard sound** | 46 of 106 (1 equal) | **43.9%** (36.0 to 53.3) | no lean, 64% excluded |

By the [table written beforehand](../../experiments/heard-or-not/plan.md#score-and-votes) this means: the lean of [T-2970](more-than-luck.md) towards the prediction is not seen in this wider set. T-2970 had counted 69 tests with a chance value and found +0.54 sd, made by the 12 that passed. Its other 57 showed +0.10 sd, about 54% on our scale. Our 55% fits that.

**Of 50 pages where the real sound beat a displaced one and that also print an unheard one, the unheard one did better on 24.** So half of these small wins fail the next question.

## Our first score was wrong on vote 2

The plan asked for a second reading of 40 random pages. All 45 comparisons we had taken from them kept their sign, two with another number. **But five more stood on those pages and we had missed them.** A word search of all 288 pages gave 45 missed ones in total. Most were a line such as "ten seconds earlier it cost more".

| | First score | Corrected |
| --- | ---: | ---: |
| Vote 1 | 127 of 233, 54.9% (47.8 to 62.5) | 136 of 248, **55.2%** (48.5 to 62.2) |
| Vote 2 | 27 of 76, **36.2%** (23.9 to 49.2), *behind* | 46 of 106, **43.9%** (36.0 to 53.3), *no lean* |

The first score said that unheard sounds do *better*. That does not stand. The added rows were chosen by the old rules, but with the first score known. The main reading is the same with both.

## Trying to break it

- **A second program** without shared code gives the same counts and ranges within 0.4 points ([output](../../experiments/heard-or-not/recount.txt)).
- **Without the owner with most pages:** 55.2% (47.5 to 63.3) and 43.4% (34.7 to 54.5).
- **Only stand-ins named in a page's plan,** so none printed because it looked bad: 57.0% (49.8 to 64.6), **undecided**, and 41.7% (32.5 to 55.2). This is the closest that vote 1 comes to a lean.
- **By sound, vote 1:** buzzes 54% of 113, codas 53% of 91, hunting clicks 71% of 24. The last is one of many splits and no result.
- **Dominica and Norway, vote 2:** 52% of 65 and 29% of 34. Of these 34, 28 use the time before, mostly from tables by the minute. The minute before touches the sound, the forecast minute begins 30 to 118 s after it. A shared state alone then favours the minute before. We cannot separate this from anything else.
- **Not planned:** pages with a chance value lean no more than the others, 75 of 137 and 61 of 111. So counting gains is not what makes our lean smaller. 15 of the 137 are at .05 or below, where luck gives 7. That agrees with T-2970.

## Limits

- **All encounters are shared.** 266 of the 288 pages use the same tags from Dominica or Norway. This passes no check of the progress bar.
- **A vote counts signs.** A large gain and a tiny one weigh the same, and most of these tests are small.
- **An unheard stand-in is not a clean zero.** If the sound marks a slow state, the time before it can do well even when whales listen ([T-2678](unheard-control.md)). So vote 2 is weak against slow cues such as depth, and says more on calls.
- **One reader,** a Claude agent that saw all numbers and also made the second reading. It missed about one comparison in eight. Some may still be missing. Every row has its [quote](../../experiments/heard-or-not/codes.csv), also the [added ones](../../experiments/heard-or-not/added.csv).

## For the next listener test

1. **Print the same score for a window that ends before the sound,** as far from it as the real one. 86 of the 288 pages print a window before at all, and the Norwegian ones mostly closer to the sound than the real one.
2. **The decisive test needs new whales:** two tags with one clock and sound that shows when each call reached the listener. Freeze one short reaction. It should beat the sound moved in time *and* the equally distant window before it. If it beats only the first, the two whales shared the moment.

[T-2703](listener-summary.md) says in words what was tried. Start there.
