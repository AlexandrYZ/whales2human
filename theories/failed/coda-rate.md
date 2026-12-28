# A coda clock changed 74 rhythm choices and broke even

[T-2648](../../discoveries/click-imprint.md#does-the-trace-identify-a-caller)
- @ivanbaluta - [#4385](https://github.com/DenisSergeevitch/whales2human/pull/4385)
- [Frozen plan](https://github.com/ivanbaluta/whales2human/blob/a179e6f2141bf98c46d09d7ee8f35e6872904f45/experiments/coda-rate/plan.md)
- [Code](../../experiments/coda-rate/run.py)
- [Tests](../../experiments/coda-rate/test_method.py)

**The other tag picked the listed rhythm 193 times out of 382 with
either clock.** Moving its readout with a line fitted on early codas
fixed 37 mistakes and introduced 37 others. We retired the prediction
of a five-point improvement on this recording.

## Why try moving the second clock?

On 31 March 2015 off Dominica two tags recorded short patterns of
clicks called codas. A line fitted to the first 83 matched codas
predicted all 92 later differences in arrival time within 10 ms
in [#4365](https://github.com/ivanbaluta/whales2human/blob/929d77ff29971cad34d04dfab68ee32128120de1/theories/current/coda-clock-transfer.md).
Could that same line reveal the rhythm of **search clicks** in
the other tag's acceleration?

In [#4269](https://github.com/ivanbaluta/whales2human/blob/8fc94fdc678e4036f0d37db969f27d085574fb25/experiments/paired-rhythm/README.md)
the other sensor picked the actual timing 51.52% of the time on
this pair across both halves. [@egbred](https://github.com/DenisSergeevitch/whales2human/pull/4269#issuecomment-8136934107)
checked fixed lags. Here we use only the late half so the coda
fit precedes the test. The comparable original score is 50.50%.
The date and earlier results were known. This is exploratory.

## Same trains, three clocks

Each trial pits the times of 48 listed clicks against the rhythm
of another train on that list. The substitute keeps clicks 1, 17,
33 and 48 in place. The sensor learns a pattern from its own early
list and picks the better match. Keep the training times and both
candidates fixed. Change only when we read the other sensor.

For A = sw15_090a and B = sw15_090b, the original offset A minus B
was 1449.72 seconds. Holding coda group 002 gives 1449.76335 s.
The [line](../../experiments/coda-rate/plan.md#only-move-the-companion-readout)
instead subtracts 5.377331 microseconds per elapsed B second from
1449.8251856 s. Use its inverse for the A list. The largest change
from the original was 62.55 ms. The nearest 10 Hz sample changed
for 5,915 of 18,336 listed marks (32.26%).

| List | Pairs | Original hits | Hold 002 | Line | Fixed / broke / unchanged |
| --- | ---: | ---: | ---: | ---: | ---: |
| A, read B | 94 | 92/188 | 88/188 | 95/188 | 20 / 17 / 151 |
| B, read A | 97 | 101/194 | 106/194 | 98/194 | 17 / 20 / 157 |

The two trains in each pair trade rhythms both ways. The decisions
are dependent. There were no tied votes on the companion. In late
block numbers starting at one, the line helped A block 150 against
donor 12 and hurt A block 1 against 76. For B it helped 89 against
9 and hurt 181 against 3.

| Companion clock | A list (%) | B list (%) | Equal-list mean (%) | Mean at -17 and +17 s (%) | D (points) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 48.94 | 52.06 | 50.499 | 48.45 | 2.78 |
| Hold 002 | 46.81 | 54.64 | 50.724 | 50.42 | 4.54 |
| Line | 50.53 | 50.52 | 50.524 | 47.62 | 1.93 |

The line gained 1.60 points on A and lost 1.55 on B. Giving the
two lists equal weight explains the **+0.025 points** despite the
identical total. Dropping both exchanges of any one pair gave
-0.50 to +0.57 points. One date cannot tell us how this varies
between encounters.

The listing sensor stayed at 54.95% against 50.12% shifted. D is
its gain over shifts minus the companion's gain over shifts. D fell
mostly because the line's shifted comparison scored lower. The
line missed 55%, gained only 2.90 points over its own shifts and
lost to holding 002. Every planned condition for improvement
failed. We changed no scoring rule after seeing the choices.

## Would we have seen an improvement?

In artificial 10 Hz noise we added pulses on the nearest sample
using one known map at a time. Both controls cleared the ten-point
requirement over shifts. When the line was right it gained 12.26
points. When the original offset was right the line cost 9.19.

| Planted clock | Original (%) | Line (%) | True clock shifted (%) |
| --- | ---: | ---: | ---: |
| Line | 82.24 | 94.50 | 49.35 |
| Original | 93.72 | 84.54 | 48.98 |

This shows sensitivity to one imposed signal strength.
[Nearest-sample pulses](https://github.com/DenisSergeevitch/whales2human/pull/4282)
can give strong timing scores. The test cannot establish
subsample precision or rule out a weaker trace. Codas and search
clicks can follow different paths. The sound-to-motion delay in
each tag is unknown. Attachment, vibration and selection of the
listed times could all matter. There is no test of a whale's
response and no inference of silence from missing marks.

## Coverage and replay

From 28,071 and 25,531 unique marks, run tails lost 6,807 and
4,891 marks. Three shared chains excluded 12 and 19 blocks.
Wear limits excluded 80 and zero more. No blocks hit the split
buffer. This left 148 and 202 early blocks for training, then
203 and 209 late blocks. Each list lost 15 late blocks to matching.

The [plan](../../experiments/coda-rate/plan.md) gives source credits,
rules and exact inputs. Use the [replay commands](../../experiments/README.md#coda-timing-and-search-rhythms).
An automated workflow prepared the plan and analysis. A separate
implementation reproduced the counts, scores, controls and omission
range. The original schedules and training blocks matched the
pinned #4269 calculation exactly. The line and median are fixed
inputs. Neither earlier branch is needed to run the comparison.

The [sensor check on caller names](../current/click-maker.md#can-a-sensor-trace-check-the-names)
and [clock check on shared clicks](../current/click-copies.md)
remain open. We excluded the shared stretches. The next useful
test needs a new encounter with independent sound and movement
timing marks on both tags and an independently identified source.
