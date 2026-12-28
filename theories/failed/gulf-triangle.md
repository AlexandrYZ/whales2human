# The Gulf click lists did not select a common clock

T-996 follow-up - @ivanbaluta - [#4388](https://github.com/DenisSergeevitch/whales2human/pull/4388)
- [Plan before matching](https://github.com/ivanbaluta/whales2human/blob/851bafcd5b739581e849f28916eb2c420ec291a8/experiments/gulf-triangle/plan.md)
- [Replay](../../experiments/gulf-triangle/README.md)

**A shifted comparison beat all four proposed timings on every
early pair.** No pair of estimates qualified to predict the third.
We also found that the late lists could never have cleared our
coverage requirement on two pairs. We retire this selection rule.
We did not measure the error of a transferred clock.

## Why use the third tag?

Three tags recorded one encounter on 11 September 2002 in the Gulf
of Mexico. The published start times disagree. Even the two close
sets of times changed [145 of 1,840 windows](coda-1393.md).
[Matching depth to a plot](gulf-tag-depth-clock.md) favoured a
later origin for A. That fit is used in the
[seven Gulf starts](../current/first-click-cue.md#seven-gulf-starts-on-the-depth-plot).
Can the listed clicks support that alignment without using depth?

The [earlier search for copies](thirty-checks.md) needed eight
consecutive matching gaps. A lost or extra click can break a run.
Here we ask whether ten clicks within a 20 s block agree on the
delay to within a total width of 10 ms. Other marks can intervene.
This offline check never uses an absence of marks as silence.

The [plan](../../experiments/gulf-triangle/plan.md) gives the sources,
schedules and limits. For AB, subtract a time on B from a time on A.
If A and B recorded the same event, sound propagation can still
shift that difference. If the delays behaved like fixed differences
of file origins, early AC minus early AB should predict late BC.
Test each choice of omitted pair. The three tests share all three
lists. This is one reused encounter and the earlier results were known.

## Which timings found repeated matches?

Each cell counts ten-minute intervals with at least one matching
block. Use the same eligible blocks for every choice within a row.
Search within 3 s of each candidate and repeat after moving the
centre by -45, -15, +15 and +45 s. Require at least three intervals
and a strict win over all other distinct centres.

| Period and pair | Field | Article | Later A | Depth fit | Best shifted | Eligible blocks | Outside extent / too few X marks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Early AB | 5 | 5 | 5 | 5 | 9 | 425 | 264 / 211 |
| Early AC | 10 | 10 | 9 | 10 | 12 | 481 | 182 / 237 |
| Early BC | 11 | 12 | 12 | 12 | 14 | 560 | 91 / 249 |
| Late AB | 0 | 0 | 0 | 0 | 1 | 180 | 174 / 396 |
| Late AC | 2 | 2 | 0 | 1 | 3 | 180 | 174 / 396 |
| Late BC | 0 | 0 | 0 | 0 | 1 | 33 | 21 / 696 |

For example, the first early AB match around the depth fit came in
native block 296 on A, counting from zero. There were seven such
blocks in five intervals. Moving the article's AB offset from 900
to 915 s gave twelve blocks in nine intervals, starting at block
161. The other early winners were 1155 s on AC and 369 s on BC.
Dropping one occupied interval leaves 8, 11 and 13 respectively
before any comparison with rivals.

The shifted alternatives have more chances to win. AB has four
distinct proposed centres and 14 shifted ones, AC four and 16,
BC three and 10. Article and later A give the same BC offset.
Some search bands overlap. A shifted win rules out a unique win
for the proposed timings under this test. It gives no evidence
that the winning offset is the true one. Taking the best of many
nearby alignments can reward similar rhythms on unrelated trains.

At 30 ms the early maxima were ties on AB and BC. A shift still
won on AC (20 intervals against 19). All late maxima were ties.
Neither width gave a prediction for any of the three rotations.

## Could the late test have passed?

After scoring, the 33 eligible late BC blocks prompted a separate
[coverage check](https://github.com/ivanbaluta/whales2human/blob/381f52c0f112fd7ef3b343077ae1d8f8734d3d1f/experiments/gulf-triangle/README.md#coverage-check-added-after-scoring-28-december-2026).
For each eligible X block we counted whether the whole translated
26 s window on Y even contained ten retained marks. Each hit needs
that many since the retained marks are at least 200 ms apart.
Count ten-minute intervals containing any such opportunity. These
are **upper bounds**, before testing agreement on a delay.

| Period and pair | Field | Article | Later A | Depth fit | Shifted range |
| --- | ---: | ---: | ---: | ---: | ---: |
| Early AB | 17 | 17 | 18 | 18 | 17-18 |
| Early AC | 20 | 19 | 21 | 21 | 19-22 |
| Early BC | 22 | 22 | 22 | 22 | 22 |
| Late AB | 0 | 0 | 2 | 2 | 0-2 |
| Late AC | 4 | 4 | 3 | 3 | 3-4 |
| Late BC | 2 | 2 | 2 | 2 | 2 |

Our initial minimum of 30 blocks did not guarantee three usable
intervals. Even perfect matches could not pass on late AB or BC
within this split. All early comparisons did have room to pass.
No block, score or rule changed. We did not choose another split.
Check this ceiling before reserving any future encounter.

## Checks and limits

- [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales),
  Marques supplement and SWSS field teams. A, B and C supplied
  48,449, 35,533 and 44,602 rows. Removing repeats left 48,448,
  35,509 and 44,602. Thinning left 48,409, 35,453 and 44,560.
  No source rows included.
- All four schedules were recovered on dense artificial trains
  with every fourth mark missing per tag and extra marks added.
  This does not measure power for sparse copies.
- An automated workflow prepared the plan and analysis. A separate
  implementation reproduced the four controls and all 204 real
  comparisons across centres, portions and widths, including the
  bin counts, block counts, first blocks and median delays.
  A second count using the tenth mark verified the coverage bounds.
- The clock alternatives use the same encounter. Tags, detections
  and [plot distances](measured-companion.md) do not independently
  establish a source. The period includes an airgun experiment.
  Its direct arrival times are unavailable in this table. We cannot
  infer a hardware offset, clock drift, caller, hearing or a response.
  The next check needs separated external timing events with known
  paths, clock logs and recording coverage on each tag.
