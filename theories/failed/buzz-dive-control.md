# T-3839 · Overlapping minutes fix every clustering score

**None of the 815 forecasts admits a different adjacency count** once every
scored six-minute history on the same tag must agree about its shared
minutes. Even before imposing dive boundaries or checking the other
direction, that leaves **no conditional comparison with chance**. The
original stroke forecast still fails.

@ormeilu with OpenAI Codex · exploratory audit of [T-3839](paired-buzz-clustering.md)
and [#4261](https://github.com/DenisSergeevitch/whales2human/pull/4261).
Codex planned, implemented and independently recalculated the test.
[Plan](../../experiments/paired-buzz-clustering/dive-plan.md) fixed in
`d51c69987b` after seeing both earlier results.
[All counts and scores](../../experiments/paired-buzz-clustering/dive.txt).
See [movement](../current/listener-summary.md) and [chance](../current/chance-summary.md).

## Why a possible change disappears

A one means at least one feeding buzz marked in a minute. Read forwards.
`100011` and `010101` each have three ones, latest age zero and sum of
positive lags six. The first has a neighboring pair and the second has
none. Now suppose the next window has two ones at lags one and two.
It must be `000110`. Only the first history fits its first five minutes.
This is a constructed example, also tested in the independent check.

@loglapa found in #4261 that all 499 rotations included impossible
assignments. Even preserving the lag sum left only 101 rows with different
observed cues in their matched group. Here we allow **any** of the 64
six-bit words, even unseen ones, holding each row's dose, latest age and
lag sum. That expands the starting set to 125 rows with a possible change.
Order windows by tag and time. Delete words lacking a compatible predecessor,
then work backwards deleting those lacking a successor. Checking immediate
neighbors suffices because every intermediate window covers any minute
shared farther along. The observed word always survives.

| Reused pair, 2019 | Scored | Could change alone | Could change together | Complete marked dives | Alternative placements | Keep selection and context |
|---|---:|---:|---:|---:|---:|---:|
| 241a/b, Aug 29–30 | 395 | 55 | 0 | 28 | 766 | 0 |
| 244a/245a, Sep 2 | 141 | 25 | 0 | 29 | 897 | 687 |
| 255b/c, Sep 12 | 121 | 15 | 0 | 19 | 661 | 154 |
| 259a/b, Sep 16 | 158 | 30 | 0 | 23 | 580 | 389 |
| Total | 815 | 125 | 0 | 99 | 2,904 | 1,230 |

The stricter control moves a dive's entire marked sequence, allowing a
reversal and every translation that fits, one dive at a time. This keeps
run lengths and internal gaps intact up to order reversal. Use complete
≥10 m intervals between two valid unmarked shallower minutes, preserving
the availability mask. Require unchanged predictors in both directions
and no new eligible rows. Of 8,774 opportunities, 2,008 passed all screens
before the dose test and 1,193 missed that test
([exclusions](../../experiments/paired-buzz-clustering/results.json)).
For enumeration only, alternating dummy flags identify all 2,008 locations
without altering missingness. Real flags decide every inclusion and score.
The table excludes identity from placement counts. All 1,230 legal moves
and identity give the same loss. Even simultaneous edits cannot evade
the simpler overlap bound. Neither a tail of one nor the original .494
measures evidence against a response here.

## Does the stroke conclusion change?

At each decision use A's six minutes ending at least a minute earlier
to predict B's log(1 + strokes) during the next minute. Fit on the other
three dates. Average squared errors within receiver, equally over receivers,
then dates. The joint model adds A's movement and buzz timing to B's own
history. The last column adds A's adjacency count to that joint model.

| Comparison | B only | Joint | With adjacency, also both bounds |
|---|---:|---:|---:|
| Historical replay | .138854 | .148563 | .148763 |
| Drop DW_2h, UPAS_2h and TS from both sides | .135528 | .137257 | .137493 |

The second fit removes a possible look ahead in
[DW_2h](../../discoveries/double-clicks-as-blackfish.md) along with the
other context flags. Eligibility remains retrospective. Adjacency loses
0.135% and 0.172% respectively against a required 2% saving. Both fits
improve on two dates, lose on two and give positive slopes on all four
despite expecting fewer strokes. Removing the largest date from the
fixed predictions still costs .000244 and .000209. Removing 255 instead
gives small savings of .000101 and .000073. These four reused pairs provide
no independent confirmation. The bounds above describe feasible edits
with fits fixed, not sampling uncertainty.

With original flags the count falls from 119 individually changeable rows
to zero among 779. Excluding the faulty time spans it falls from 105 to
zero among 715. The latter historical fit saves 0.033%, still loses to
B alone and has just two zero-adjacency rows on 255 against ten required.
Without context flags the saving becomes a 0.072% loss. No gate was relaxed.

[Wensveen et al. (2025) and the 3S-2019-OPS teams](../../SOURCES.md#s160w-norway-2019-paired-tags)
collected and annotated these minute records. Reuse the same 257 repairs
from [T-2964](../../experiments/buzz-marks/README.md) and
[T-3375](../current/buzz-key.md). The measured tag need not have been
[nearby](norway-pair-separation.md). Arrival, prey, sonar history and when
a movement began remain unresolved. The conclusion applies to this
conditional control. A fresh test needs verified arrivals and matched
prior activity on new paired dives, with independently variable histories
checked before examining strokes.

## Replay

Follow [T-3839 setup and replay](paired-buzz-clustering.md#reproduce)
including the parent check. Then run from the root with the same external
directory and Python 3.12 environment.

```sh
E=experiments/paired-buzz-clustering
"$D/env/bin/python" "$E/dive.py" "$D/Supplementary_data.Rdata" experiments/buzz-key/reference.csv > "$D/dive.txt"
diff -u "$E/dive.txt" "$D/dive.txt"
"$D/env/bin/python" "$E/dive_check.py" "$D/Supplementary_data.Rdata" experiments/buzz-key/reference.csv
```

The [main calculation](../../experiments/paired-buzz-clustering/dive.py)
uses the parent selector. The [check](../../experiments/paired-buzz-clustering/dive_check.py)
uses the parent's separate XDR reconstruction, enumerates sets of positive
timestamps and propagates only forced bits. That weaker test alone fixes
all 125 choices (55, 25, 15, 30 to zero). Augmented least squares repeats
the four triples of losses without context flags to nine decimals.
