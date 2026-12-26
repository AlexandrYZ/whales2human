# Three substitute links disappear when the calls must stay in order

[T-3651](https://github.com/DenisSergeevitch/whales2human/pull/3651) · @Serouce · 26 December 2026 · exploratory measurement audit

**On three dates, the order of calls resolved all three alternatives
that passed a one-millisecond timing test.** Of 366 pairs on the
[reference list](../../tools/coda-pairs.md), only 274 passed that test.
Order kept all 274. It cannot bring back the other 92. At two milliseconds
one missing row could force a substitute.

[Plan](../../experiments/coda-sequence-links/plan.md) ·
[Results](../../experiments/coda-sequence-links/result.txt) ·
[Recount](../../experiments/coda-sequence-links/recount.txt) ·
[Replay and credit](../../experiments/coda-sequence-links/README.md)

## The same call or a similar one?

Two recorders can pick up the same coda, a short series of clicks.
[T-3447](https://github.com/DenisSergeevitch/whales2human/pull/3447)
matched five-click codas while hiding the middle click.
[T-3464](https://github.com/DenisSergeevitch/whales2human/pull/3464)
asked how often another coda could take the missing one's place.
In a [follow-up suggestion](https://github.com/DenisSergeevitch/whales2human/pull/3464#issuecomment-8098924384),
@sergey-nechaev required all four gaps to agree within 1 ms.

I reproduced the suggested test. With the original two choices per
question, it kept 130 of 136 links and took no substitute after removal.
Allow all eligible five-click rows on the other recorder that day and
the nearest choice still keeps 130, but now takes a different row once
with the reference present and twice with it removed. These numbers
were known before the order test. The first panel had already passed
a screen on the outer gaps.

## Use order without synchronizing the clocks

Take every eligible five-click row from both devices, including those
without a reference. Find the largest number of pairs whose four gaps
meet the tolerance and whose starts are in strictly increasing order
on both devices. Report a pair only if **every** such maximum solution
contains it. The decision uses no time difference between clocks.
Recompute after hiding the partner of each reference in turn.

| 1 ms, all 366 queries in each direction | Reference retained A→B / B→A | Other choice with partner present | Substitute after one loss |
| --- | ---: | ---: | ---: |
| Unique nearest by largest gap error | 274 / 274 | 1 / 0 | 3 / 3 |
| Unique nearest both ways | 274 / 274 | 0 / 0 | 0 / 1 |
| Mandatory in a largest one-to-one pairing | 271 / 271 | 0 / 0 | 0 / 1 |
| Mandatory with the same order too | **274 / 274** | **0 / 0** | **0 / 0** |

Without order, a substitute remained *possible* after three single
losses in each direction. With order none did. Removing the rival's
own partner as well forced all three substitutions under the first
three rules, none under order. Reversing just one device's order
retained zero mandatory references and forced two other links.
No eligible row had a gap shorter than 15 ms.

| Date | Eligible A / B rows | Reference links | Within 1 ms and retained | Other allowed edges |
| --- | ---: | ---: | ---: | ---: |
| 29 April 2014 | 89 / 86 | 86 | 65 | 0 |
| 31 March 2015 | 294 / 245 | 216 | 155 | 0 |
| 1 April 2015 | 98 / 118 | 64 | 54 | 3 |

The last two dates form one encounter. Leave 2014 out and the rule
retains 209/280 with three alternatives ruled out. Leave 2015 out and
it retains 65/86 with **no alternative to test it against**. The three
challenges arise on just one day. Two are opposite cross-links between
the same two references, 18.641 seconds apart on B in the same recording
section. The third is across sections, about 119 minutes apart.

## How much missing context matters?

After seeing the above result I [specified a stronger check](../../experiments/coda-sequence-links/loss-plan.md).
The table gives **minimum numbers of whole rows** deleted anywhere
on either device, with both ends of the rival kept. Ties permit a
rival. Only a forced rival would be issued.

| Largest gap difference of rival | Best count if included on 1 April | First possible | First forced |
| ---: | ---: | ---: | ---: |
| 0.8750 ms | 47 | 7 | 8 |
| 0.9417 ms | 47 | 7 | 8 |
| 0.9250 ms | 35 | 19 | 20 |

On 1 April at least 48 of the 54 original pairs survive any six
row deletions. The best solution using either close rival
has at most 47, and deletions cannot increase it. Seven deletions
can at most produce a tie for those rivals. Eight can force one.
There are six intervening links as well as the two incident links
in each close case. [Explicit deletions](../../experiments/coda-sequence-links/loss.py)
attain [all six bounds](../../experiments/coda-sequence-links/loss.txt).
This says nothing about insertions, changed click marks or natural
rates of missing calls.

## Where the protection ends

At **2 ms** the same rule kept 284 of 286 eligible references.
Two unlisted alternatives can also belong to an optimal assignment.
Deleting one A row forces the 1.4975 ms alternative on 31 March
(12.026 seconds apart). Deleting one B row forces the 1.7778 ms
alternative on 1 April (about 4.14 hours apart). A one-to-one
assignment can appear unambiguous precisely because a row is missing.

The labels use clocks and click agreement. They are imperfect and
partly related to the test. No emitter, hearing, echo path or listener
behavior is identified. [T-3074](../../tools/coda-pairs.md) remains
the broader reference for these data. To test the rule elsewhere,
use independently marked events on synchronized recordings, hide
the common clock, and retain overlaps, omissions and reversed arrivals.
