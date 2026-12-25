# T03 · Does the fainter view of one call lose its last clicks?

**No verdict.** On the three held two-tag dates only 77 calls could be
linked across two tags, short of the 100 the plan required, and one held
date linked none. Where the two views of a call differed, it was once at the
end and once at the start. In 62 calls credited to one wearer, the far view
ended earlier once and the near view never did.

@aklto with Claude Code ·
[plan](../../experiments/tail-views-plan.md), committed before any held row
was linked · [program](../../experiments/tail_views.py) ·
[output](../../experiments/tail-views-output.md) · reanalysis of spent
Dominica recordings, not new observations.

## The rival

[Where a call ends](endings.md) is disputed in Stage 1. One rival of any
ending rule is that a marked ending is where a fading train fell below what
the recorder or annotator could pick up. Off Dominica a loud call is often
marked on two tags of one day. The two recorders hear the same train at
different levels. If endings were detection cuts, the quieter view should
lose clicks at the end more often than at the start, and the view far from
the caller should end first.

## Method

Rows of [S01](../../SOURCES.md#s01-dominica-dialogues) on two tags of one
date are linked by their click times, never by their click count: the best
shift between two rows must align at least three clicks within 5 ms, the
shift must lie within 0.5 s of a clock offset that the sound-file pair
supports strongly (at least five row pairs, three times any other offset),
and each row must be the other's unique best match. The **near** view is the
tag whose wearer the annotators credit (`Focal = 1` in
[S19A](../../SOURCES.md#s19a-retagged-deployment)) when the other view does
not credit its own wearer. A difference counts only if one view has **more
clicks** before the first shared click (start) or after the last (end).
The development dates of W01 chose these constants. The held dates are the
two-tag dates W01 never used to choose its rule: 2015-04-01, 2015-04-10 and
2016-05-12.

## Result on the held dates

| Date | Linked calls | Same click count | End differs | Start differs | Near/far calls | Far ends first | Near ends first |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2015-04-01 | 70 | 67 | 1 | 1 | 62 | 1 | 0 |
| 2015-04-10 | 0 | – | – | – | – | – | – |
| 2016-05-12 | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| All | 77 | 74 | 1 | 1 | 62 | 1 | 0 |

The sample minimum (100 calls, 40 near/far, two dates) failed on the call
count, so the plan gives **no verdict**. The planned cluster bootstrap printed
upper bounds of 0.000 and 0.033, inside the pass limits, but with one or two
discordant calls in eight excerpt pairs it is degenerate. *Post hoc after
review:* the exact one-sided 95% bound for 1 far-first ending in 62 is 0.074,
above the 0.05 limit, so these calls could not have ruled the rival out even
at full size. All 62 near/far calls come from one tag pair (091a/b). No file pair on 2015-04-10 had a strong enough
clock offset. Eight excerpt pairs on two dates carry the result, 70 of the 77
calls from one date.

The one far-view early ending is S01 rows 2719/2789: four clicks on 091a,
five on 091b, whose wearer is credited. The start difference is rows
2714/2784, where the far view has one more click at the start.

A separately written [recount](../../experiments/tail_views_recount.py)
(*post hoc after review*; same rules, new code) reproduces every held count
and the verdict.

On the development dates, seen while choosing the constants, 377 linked calls
showed 4 end and 3 start differences, and in 150 near/far calls the far view
ended first 0 times and the near view 3 times.

## What this cannot exclude

- **Not independent marking.** The marks of the two views are never identical
  to a microsecond, but 33 of the 77 agree within 0.1 ms. One team marked both tags,
  possibly looking at both. A shared convention would make the ends agree.
- **Calls not linked.** Linking needs three shared clicks. On the held dates
  20 credited-wearer calls and 67 others in accepted file pairs had nothing
  on the other tag. A call cut to fewer than three clicks, or missed on the
  far tag, cannot enter the test. Annotation coverage of each tag is not
  documented, so this is not evidence of silence.
- **Focal is a label.** Near and far come from the caller credit, not from a
  measured level. Both views can be faint.
- **Most held rows never entered.** *Post hoc after review:* 438 of the 679
  held rows, 59 of them credited to a wearer, lie in sound-file pairs whose
  clock offset failed the rule, including all of 2015-04-10 (100a/b). The
  test covers only file pairs with a clear offset.
- **Counts seen before.** [T-1554](missed-click-slope.md#where-it-is-weak)
  had already counted click-count differences between two Dominica tags
  (11 of 402) on recordings that include these dates, and
  [experiments/README](../../experiments/README.md#which-recordings-count)
  lists dates from 2015-04-01 on as already scored. The held dates did not
  choose W01 or these constants, but they are not unseen.
- **Spent recordings.** All dates are Dominica Sperm Whale Project recordings
  used in many earlier studies.

## Next test

The same comparison needs about 100 linked calls on dates that did not choose
it. The remaining Dominica two-tag days are all spent. A new collection with
two or more simultaneous recorders and per-recorder annotation, for example
further CETI tag pairs, could run the frozen program after adding its loader.
Measure received level per click rather than using caller credit.

[Endings](endings.md) · [Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md)
