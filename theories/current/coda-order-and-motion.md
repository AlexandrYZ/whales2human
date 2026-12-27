# T-3809 · Both sets of coda starts line up with changes on one tag

**The actual order of gaps between call starts fits the changing sensor
pattern better than the reverse order.** This holds on average both for
calls credited to the wearer and for calls credited elsewhere. The
difference survives removing the samples nearest every listed click.
It does not tell us who moved, whether the movement was a tail beat
or whether one animal reacted to the other.

27 December 2026 · Exploratory on reused Dominica dates · [#3809](https://github.com/DenisSergeevitch/whales2human/pull/3809)
Performed by: @weals-theater with OpenAI Codex
[Plans, proof and replay](../../experiments/stroke-clock/README.md) · [First score](../../experiments/stroke-clock/result.txt) · [Controls](../../experiments/stroke-clock/verify.txt) · [Removing samples](../../experiments/stroke-clock/mask.txt)

## Why run the same calls backwards?

[T-1335](../failed/swim-rhythm.md) by @boris-timofeenko found no
reliable preference for the same point of a stroke from one bout to
the next. Within a bout, calls still lined up better than shifted
controls. Could that just be two regular rhythms falling into step
for a while?

Take four calls at 0, 3, 7 and 12 seconds. Reverse the order of the
gaps and they fall at 0, 5, 9 and 12. Both lists give precisely the
same six distances between pairs. A steady cycle fits both equally
well. If the cycle changes speed, the order can matter. We adapted
the reversal in [@gulldan's search-click study](../../discoveries/click-imprint.md)
to whole social calls and asked whether the **same local motion
pattern recurs** at their starts.

For each pair we scored similarity from −1 to 1 in a 20-second
window around each start, concentrating on cycles near five seconds.
The instrument's three axes enter together. The score needs no
estimate of which way the whale faced. We averaged over pairs, then
bouts within date, then dates equally. D is the actual score minus
the reversed score, calculated before rounding.

| Credit on the same 11 dates | Bouts | Starts | Acceleration, actual | Reversed | D | Magnetic sensor D |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Wearer | 96 | 815 | .31651 | .25006 | +.06644 | +.09803 |
| Others pooled | 110 | 1,183 | .24652 | .18362 | +.06291 | +.06681 |

The wearer passed the [first plan](../../experiments/stroke-clock/plan.md).
D exceeded .03 and the mean at offsets of ±17 seconds (+.02253).
Dropping one date gave +.05101 to +.08706. Of 2,048 ways of changing
whole-date signs, 69 reached this result. That comparison assumes
independent, sign-symmetric dates. Treating 31 March and 1 April 2015
as one gave **57/1,024**, above the .05 cutoff. On 16 April 2014
wearer D was −.140 while other D was +.251.

## The slight wearer lead is unreliable

The [follow-up](../../experiments/stroke-clock/local-plan.md) found
that the gap of +.00354 ranged from −.01808 to +.04293 across date
omissions (sign comparison 972/2,048). Grouping by the nine wearer
labels reversed it. So did dropping the three dates with possible
tag movement (+.039 vs +.080), or matching 58 overlapping bouts per
role (+.085 vs +.109). Dropping pairs involving a bout endpoint
still gave +.043 and +.058.

For both roles, shifting all starts **two seconds earlier** gave
higher D on acceleration than using the recorded times. Zero beat
the mean at ±5 s on every date omission. With overlapping 20-second
windows even an exact planted alignment can give a broad peak.
The earlier placement includes later movement. Compare the separate
[check using only earlier movement](../failed/return-clock-profile.md).
This analysis cannot order a sound and a movement.

## Could a click shake the sensor?

Give an empty sensor one pulse at each wearer start. On the **other**
schedule alone D then reaches +.07354, without any second source of
movement. Timing shared between schedules can carry an artifact
across roles. The example sets no plausible amplitude.

In a [further test prompted by this example](../../experiments/stroke-clock/mask-plan.md),
we removed the nearest sample and one on either side of **every**
listed click. For each pair, the real and reversed windows lost
exactly the same offsets. The two columns below use the same pair
eligibility, assigning zero to the rest.

| Credit | Pairs used / total | D before removal | D after | Date omission range |
| --- | ---: | ---: | ---: | ---: |
| Wearer | 3,888 / 4,315 | +.06561 | +.06863 | +.04698 to +.08156 |
| Others | 7,299 / 8,830 | +.06074 | +.05606 | +.04077 to +.06182 |

All three wearer criteria in that exploratory check held (52/2,048
signs, others 2/2,048). Removing two samples either side gave +.05801
and +.03988. The magnetic comparison weakened with removal. A
disturbance confined to discarded samples cannot supply the remaining
score. Longer ringing, clock error and missed clicks remain possible.

## What new observation could settle it?

The [S19A](../../SOURCES.md#s19a-retagged-deployment) labels of
Assayag et al. and the [S06](../../SOURCES.md#s06-depth-and-posture)
sensors of Jacobs et al. come from the same DSWP encounters.
Shared activity, surface motion, changing attachment, selection of
calls when movement is easier to measure and mistaken credits could
all matter. A tag records its own motion. It supplies no independent
measure of the tail or the origin of each sound.

On new paired encounters identify callers acoustically and measure
tail motion separately on each animal. Compare **the same schedule**
on both independently synchronized movement records, especially when
the two stroke rates diverge. A preference following the caller
should give a larger excess against its own changing rhythm in
both directions. If both schedules track only one sensor, investigate
that attachment and local activity first. A listener test would
also need a verified arrival and a forecast using only prior movement.
[Movement and hunting](listener-summary.md) and [joint starts](joining-summary.md)
retain their limits.
