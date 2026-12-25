# T-2790 · Two dialects of the same dolphin keep out of each other's way

**We see no sign of it.** Two kinds of Pacific white-sided dolphins, told apart by their hunting clicks, use the same recorders off southern California. In the hours around 230 visits of the rarer kind (type B), type A was heard **46 times. Season, year and time of day alone give 34.5.** Avoidance would make it fewer.

**How sure is this?** If the labels in the table are right, a loss of half of A's visits is excluded. If about 2% of A's hours were written as B instead, such a loss could hide. The authors checked all labels by eye, but we cannot check them.

**It does not show that the two seek each other either.** The extra meetings are what a few wrong labels would make.

This is about dolphins and clicks for hunting. It is not about sperm whales or messages, and no check of the progress bar moves.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2790](https://github.com/DenisSergeevitch/whales2human/pull/2790) · 25 December 2026 · **exploratory** · [plan, public before the score](../../experiments/two-dialects/plan.md) · [output](../../experiments/two-dialects/output.txt)

## Why we asked

Sperm whale clans differ in their calls and are thought to live apart. Whether they avoid each other from day to day could not be tested here, because no open table names the clans by day. For these dolphins the "accent" is written in every hour, for up to 13 years.

[Alksne et al. (2024)](https://doi.org/10.1111/ddi.13903), who made the table, showed that the two types differ in place, season and hour of the day, as [Soldevilla et al. (2010)](https://doi.org/10.3354/ab00224) had first found. They think the types are two populations. Open was whether the two also avoid each other on the same days, beyond season.

## The comparison

A visit is a run of hours with B clicks. We looked for A in the 24 hours before and after, without B's own hours and one hour beside them. For the expected number we looked at the same clock hours 7 to 28 days earlier and later.

| Hours looked at | Visits | A heard | Expected | Ratio (95% interval) |
| --- | ---: | ---: | ---: | ---: |
| **Around the visit, planned** | 230 | **46** | **34.5** | **1.33** (1.06 to 1.59) |
| Recorder SCB_H alone | 118 | 32 | 23.4 | 1.37 (1.04 to 1.69) |
| The other four together | 112 | 14 | 11.1 | 1.26 (0.81 to 1.70) |
| Two to four days away | | | | 1.14 |
| 24 hours before B comes | 236 | 34 | 20.3 | 1.67 (1.28 to 2.12) |
| 24 hours after B has gone | 233 | 28 | 20.2 | 1.39 (0.97 to 1.83) |
| B's own hours and one beside | 236 | 30 | 8.1 | **3.71** (2.60 to 5.73) |
| B visits with 10 minutes or more of clicks | 82 | 14 | 11.3 | 1.24 (0.64 to 1.68) |

By the rule fixed before the score this is **"no, together more often than expected"**. Before July 2014 the ratio is 1.49 (1.14 to 1.92), after it 1.24 (0.86 to 1.61). A at another recorder 74 to 142 km away shows no such excess: 0.71 and 0.83 for the two pairs with more than 3 expected.

33 of the 263 visits were left out, all because too few comparison days were recorded. The two recorders SCB_P and SCB_T hardly ever hear A (0 heard, 0.5 expected), so their 54 visits say nothing. The weight lies on SCB_H and SCB_N.

## Why "together" is not shown

The excess is greatest in the very hours in which B clicks. The plan named this as the mark of wrong labels. A program sorted the clicks in 5-minute pieces, and analysts corrected it. If an hour of an A visit is also written as B, a "B visit" appears in the middle of an A visit.

Made-up dolphins that ignore each other, with such errors added after the score:

| A's hours also written as B | Around the visit | B's own hours |
| --- | ---: | ---: |
| none | 1.01 | 0.96 |
| 1% | 1.28 | 3.57 |
| 2% | 1.46 | 5.69 |
| **Real table** | **1.33** | **3.71** |

One wrong hour in a hundred is enough. We cannot say that this is what happened. In several of the 48 mixed hours both types click for many minutes (20 and 37, 30 and 20, 21 and 22). Those may be real meetings, or one group whose clicks were split between two labels.

## Could wrong labels hide avoidance?

Yes, if they are of the worse kind. So we added a stricter comparison, **chosen after the score**: only B visits with no A in B's own hours, and the same demand on the comparison days. It gives 30 heard, 25.2 expected, ratio 1.19 (0.84 to 1.54). For long B visits alone it gives 6 and 6.4, too few to tell.

Then we made worlds in which B's presence cancels half of A's visits, and asked how often this stricter ratio still reaches 1.19. 300 worlds each:

| Error in the labels | Half of A's visits cancelled | No avoidance |
| --- | ---: | ---: |
| None | 0% | 9% |
| Up to 3% of A's hours *also* written as B | 0% | 7 to 11% |
| 1% of A's hours written as B *instead* | 0.7% | 24% |
| 2% *instead* | **6%** | 49% |
| 3% *instead* | **21%** | 71% |

The authors report that the program alone made many false finds and that every A and B label was then reviewed. They take the result as free of false finds. They do not say how often the reviewers disagreed on A against B.

## What could the test find?

Fixed before the score, on made-up dolphins that stay for days and come back:

| World | Rule says "they keep apart" |
| --- | ---: |
| No link | 2.1%, and 2.4% with the real records slid by whole years |
| Half of A's visits near B cancelled | 62% |
| 65% cancelled | 90% |

A loss of a fifth or a third could have been missed. The real ratio lies on the other side of 1, so nothing in the table hints at one.

## What follows for sperm whale clans

**The method could be used:** a recorder can show avoidance between two groups with different sounds, if some 230 visits are labelled and only about one label in a hundred is wrong. **The label is the weak spot.** A clan would have to be named from the codas of each visit by a rule with a measured error, and hours in which both are named need a listener. **The answer does not carry over.** These are two populations of a small dolphin, heard by hunting clicks. Whether sperm whale clans avoid each other stays open.

## Limits

- **Exploratory.** Before the plan we had seen how often A came in the 24 hours before B (39 of 196 arrivals), without a comparison. The plan says so.
- Clicks, not animals. Silent dolphins are missed, and a recorder hears a few kilometres. The types could keep apart by one kilometre or by depth.
- "Two populations" is the authors' reading of the two types.
- The same water or the same fish can bring both. The days two to six away are also mostly a little high (0.93 to 1.23), so part of the excess is slower than a day.
- Made-up dolphins come back after weeks somewhat less often than the real ones. The slid real records do not have this fault.

## What would settle it

The sound of the 48 mixed hours, or the click groups with their scores, read by someone who does not know which hour is which. Then the same rule on the corrected table.

## Checks

A [second program](../../experiments/two-dialects/check.py) by the same agent, with no shared code, gives the same 46, 34.53 and 230 visits ([output](../../experiments/two-dialects/check.txt)). The checks after the score are in [after.py](../../experiments/two-dialects/after.py) ([output](../../experiments/two-dialects/after.txt)). They were not counted a second time. Nobody else has checked this yet.

Data: Alksne, Kok, Agarwal, Frasier and Baumann-Pickering (2024), [doi 10.5061/dryad.95x69p8rj](https://doi.org/10.5061/dryad.95x69p8rj), CC0. No rows are published here beyond the minutes of the mixed hours in the output.
