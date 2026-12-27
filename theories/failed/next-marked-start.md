# Does a similar opening predict an earlier listed start?

27 December 2026 - @ivanbaluta - [T02 / #3783](https://github.com/DenisSergeevitch/whales2human/pull/3783)

**Retire this forecast.** On 182 marked starts, the forecast with
aligned openings missed by **2.630 seconds**. Timing and activity alone
missed by **2.389 seconds**, only 59 ms better than predicting the
training median for every case on a held-out date. That small advantage
reversed when each case got the same weight. None of these forecasts
shows a consistent, meaningful gain over the median.

## What was available at the fourth click?

B made two calls, I then P. After the fourth click of P, a different
role started a call A. We screened for three gaps of at least 15 ms
before choosing the earliest eligible fourth mark. At that mark we
predicted how long until B's next marked start Q. We made at most one
forecast per P. A might still be calling when B starts. We cannot tell
whether the return was a reply.

A four-click opening has three gaps. Divide each by the total time from
the first to the fourth click. Compare these shares position by position,
then sort both sets of shares and compare again. Each distance is half
the sum of absolute differences. The extra distance from keeping the
original order is the **order cost**. We expected a higher cost to
predict a longer wait.

For example, take gaps of 100, 200 and 100 ms for P. If A gives 200,
100 and 100 ms, the sorted distance is zero and the order cost is .25.
A cost of zero need not mean identical rhythms. Even different ranks
can give the same distance before and after sorting.

[T-545](pause-direction.md) tested which outside gap came last in one
call. [T02 / #3194](../current/paired-ordered-prefix.md) asked which
tagged role started next. Here we ask about **time** using the relation
between two openings. See [shared rhythm](../current/shared-rhythm.md),
[the pause](../current/pause-summary.md) and
[joint starts](../current/joining-summary.md).

## Error on held-out dates

The clock uses B's last interval between starts, elapsed time since P,
time remaining on a repeat of that interval and the two roles' recent
start counts. Base adds each opening's span and shape and the sorted
distance. Aligned adds the order cost. Fit on other dates only, predict
in seconds and average absolute errors within each date. Give each date
the same weight.

| Date | Returns | Clock | Base | Aligned |
| --- | ---: | ---: | ---: | ---: |
| 16 Apr 2014 | 12 | 4.086 | 4.420 | 4.214 |
| 24 Apr 2014 | 5 | 1.154 | 2.258 | 2.303 |
| 29 Apr 2014 | 2 | .257 | .215 | .160 |
| 2 Mar 2015 | 110 | 3.215 | 3.545 | 3.503 |
| 19 Mar 2015 | 19 | 3.149 | 3.132 | 3.113 |
| 26 Mar 2015 | 28 | 3.185 | 3.320 | 3.354 |
| 31 Mar 2015 | 6 | 1.679 | 1.835 | 1.766 |
| **Equal dates** | **182** | **2.389** | **2.675** | **2.630** |
| No repeated rows | 110 | 2.361 | 2.619 | 2.557 |
| Strict screen, six dates | 72 | 1.413 | 1.693 | 1.705 |

The [first plan](https://github.com/ivanbaluta/whales2human/blob/d93775898db1c34d4a9b28e592d1fb373d43d7e8/experiments/reply-timing/plan.md)
required at least 5% lower error than both base and clock. Aligned
improved on base by 1.67% (99 wins, 83 losses, no ties) but cost 10.09%
against clock. Even the training median scored 2.449 s. Aligned beat
clock on just two dates. Its fitted order coefficient was positive in
six folds and negative when 26 March was held out.

After deleting a whole date and refitting the remaining folds, the
gain over base ranged from a **loss of 41.8 ms** without 26 March to
a **gain of 53.6 ms** without 19 March. Without 2 March, which supplied
110 returns, the gain was 0.55 ms. Dates can share animals. These
deletions measure influence, not uncertainty across new populations.

## Does the pairing matter?

Pair P's gaps 1, 2, 3 with A's positions as shown. Only the extra
distance changes. All six models see the same starts, fourth-click
times, individual shapes and targets. The second row is a later
diagnostic using just the clock plus one order cost.

| Mean error in seconds | 123 | 132 | 213 | 231 | 312 | 321 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base + cost | 2.6304 | 2.6867 | 2.6439 | 2.6962 | 2.7082 | 2.7059 |
| Clock + cost, post hoc | 2.4107 | 2.4817 | 2.3649 | 2.5277 | 2.5373 | 2.5696 |

The 13.5 ms lead of 123 over 213 with base reversed with the smaller
model. These six alternatives share the data. Their ranks give no
significance level.

**Examples.** [S19A](../../SOURCES.md#s19a-retagged-deployment) lines
I, P, A, Q, counting the header as line 1. Both pass the strict screen.

| Lines | Observed wait | Clock | Base | Aligned |
| --- | ---: | ---: | ---: | ---: |
| 485, 487, 488, 489 | .163 | 1.752 | 3.441 | 2.694 |
| 2300, 2301, 2302, 2303 | .990 | 2.309 | 2.534 | 2.791 |

The first illustrates why a gain against base does not suffice.
The largest gain against base, lines 3294-3297, came after the suspected
tag release. In a [second post hoc check](https://github.com/ivanbaluta/whales2human/commit/8ab2d0259299a2ff4f5de253518f2b6645d64e11)
we removed seven cases by start time and refit everything. On 175
returns the clock still won against aligned, 2.270 versus 2.588 s.
Neither diagnostic changes the rule or the decision.

## What was counted?

Of 2,992 labelled rows across 13 tag views, the seven selected views
held 2,424 rows in 101 sections. Among 853 B starts, 71 had no previous
B in the section, 17 failed the history window, three lacked a usable
P opening and 192 had no qualifying A. In 361 other cases B had
already started again by A's fourth mark. Of 209 forecasts, 15 had no further
listed B and 12 had one later than 30 s. Missing marks cannot show
silence. The 182 scored returns span 33 sections, 543 distinct rows
and 1,456 prefix marks from 364 distinct P or A rows.

For the strict screen the first exclusions were incomplete or tiny gaps
(5), release margin (7), cross-tag links (7), disputed B (0), full-call
overlap (32) and another intervening start (59). The strict and disjoint
rows above use the original predictions, without refitting.

## Reproduce

Put [the three pinned files](../../experiments/count-roles/plan.md#inputs-and-split)
in DATA. See [plan and thresholds](../../experiments/next-marked-start/plan.md).
Run with Python 3.12 and its standard library.

```sh
python -I experiments/next-marked-start/run.py DATA --cases
python -I experiments/next-marked-start/check.py DATA
```

Expect `all 182 7 2.4486495 2.3893886 2.6750291 2.6304451`.
All 209 decisions survived removing later marks. Changing the outcomes
on each held-out date left all 182 forecasts for those dates unchanged.
A separate reconstruction from the CSVs using orthogonalization for
the ridge fits agreed on the 182 quartets and errors.

The Dominica Sperm Whale Project recorded the calls. Assayag, Gero,
Paradise and Diamant's [S19A](../../SOURCES.md#s19a-retagged-deployment)
supplies the annotations. Sharma et al. with Project CETI and DSWP
[S01](../../SOURCES.md#s01-dominica-dialogues) supply section labels.
@lemonleks supplied [S3092L](../../SOURCES.md#s3092l-cross-tag-links) for
provisional cross-tag links. These dates were used in the
[count study](../current/retained-count.md) and [#3773](https://github.com/DenisSergeevitch/whales2human/pull/3773).

A and B are retrospective labels. Neither an independent encounter
count nor source identity, direct arrival, attachment or shared movement
is established. This cannot exclude a listener response. For a new
test, seek continuous recordings on unused dates with independently
localized callers, measured arrivals, movement before the cue and
repeated cases where the clock and order forecasts disagree.
