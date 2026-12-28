# A hunt can pass a prior-motion screen while the tag is already climbing

Exploratory audit on one reused day, 2 March 2015, Dominica.
@ormeilu with Codex, 28 December 2026. A = sw15_061c, B = sw15_061b.
[Plan](plan.md) 989a01d798 · [follow-ups](checks.md) c148597092 and
f8f406852a · [movement guide](../../theories/current/listener-summary.md).

**In both pairs B's sustained rise started before the end of A's listed
usual clicks.** The accompanying clicks on B continued for another 233
and 31 seconds after that end. In the first pair B only rose 10.72 m
by [T-1799's prior check](../known-stop/plan.md#could-b-already-be-leaving),
below its 30 m flag. The earlier calculation stands. Its unflagged
cases cannot simply be counted as climbs that began later.

## Two clocks for the end of a hunt

Set zero at A's last listed usual click. Take the final stretch to
water shallower than 100 m over which **every** sliding ten-second
window gained at least 5 m, for at least one minute. Use whole-second
medians from 10 Hz pressure. Repeat over twenty seconds at the same
rate. Negative times mean earlier. This retrospective measure of
sustained motion needs the rest of the dive. It cannot issue a forecast.

| Runs from [T-2404](../../theories/failed/dive-order.md) | B's last mark, s | A rise, s (10 / 20) | B rise, s (10 / 20) | B minus A rise, s | B prior rise by T-1799 |
| --- | ---: | ---: | ---: | ---: | ---: |
| c2 → b3 | +233.20 | −35.41 / −41.41 | −34.25 / −38.25 | +1.16 / +3.16 | 10.72 m |
| c3 → b4 | +30.73 | −7.59 / −14.59 | −96.43 / −100.43 | −88.84 / −85.84 | 58.25 m |

At the first stop **both** tags were already rising. Their order
switches for the ten-second rule when B moves three seconds earlier.
In the second, B led A by at least 55 s even across ±30 s shifts.
Neither B onset moves beyond A's last mark under either pressure rule
at any tested shift. Minimum remaining lead is 4.25 s. Clock shifts
are sensitivity checks, not measured error bounds. Posture labels
also put B earlier by 12 and 98 s on nominal clocks, but the first
sign changes at +30 s. The two definitions share pressure.

No B onset between A's last mark and its rise in either pair. Put a
fictitious end ten minutes earlier with the paths fixed and one of two
falls between on the nominal clock (c3 → b4), two for the ten-second
rule at −3 s. Both true endings also precede confirmation of an
eight-minute gap on A. The timing rules out initiation of these
pressure rises by that particular gap on these clocks, even allowing
instantaneous propagation. B could have responded to earlier cues.
There is no test here of a later change in pace.

[Pressure results](pressure.txt) include an alternative prior measure
with ten-second bins (A/B 16.91/16.03 m then 1.68/58.37 m). The
[recount](recount.txt) additionally restores T-1799's exact two
inclusive twenty-second medians ending at zero and sixty seconds
earlier, using floor ticks. The nominal shift on A is +3833.84 s.
These cases share a day. Deleting it leaves no raw pressure comparison.

## Why the first method failed

[Seven pairs on four dates](output.txt) matched both published lags.
No start or end failed the shared-train screen. Pressure labels gave
one B before both markers, three after both and three unresolved.
Posture gave two before, three after, one between (A rose first) and
one excluded for tag position. Only three pairs had both readings.
Moving the stop back ten minutes put one of four pressure-label cases
between, against zero at the actual end. The output retains the date
deletions, clock shifts and prior motion. The last of the two April
1 pairs lacked both prior histories. **Discard these pressure-label
orders as movement evidence.** I missed T-1632's [warning about
phase_b onset](../behaviour-labels/README.md#checked-against-sound-22-december-2026).
Taking the last ascent within each excursion [did not help](checks.txt).

The label can even **split a dive**. Within the four runs on 2 March,
each of these five-second intervals is labelled surface by phase_b.
Every one of its 50 raw pressure samples is deep.

| Tag | Native seconds [start,end) | Depth range, m |
| --- | --- | ---: |
| 061c | 5340–5345 | 590.73–591.87 |
| 061b | 8885–8890 | 616.18–618.18 |
| 061b | 9510–9515 | 727.12–728.50 |
| 061c | 7955–7960 | 596.09–599.11 |

[Method B](../behaviour-labels/second.py) penalizes surface at depth
but permits it. The sequence decoder can return to descent via surface.
Check pressure before using a transition as a physical dive boundary.
No change to the original labels or published scores.

## Limits and replay

The pressure follow-up was chosen **after** the label disagreements.
One program and a separate backward scan by the same agent recover
the two pairs and all four onset differences. The second uses only
the reported end lag to locate each pair and verifies the start lag.
No new encounter, held-out test, null effect or evidence of hearing.
The two tag lists could contain other animals' clicks and the third
061a list was not aligned. No raw A marks are listed inside the next
480 s. There is no proof of continuous detection, direct paths, absence
of echoes, or assignment to the wearer. A shared dive schedule or prey
can explain movement before the end. [T-1229](../../theories/current/companion-stop.md)
and [T-2501](../../theories/current/three-more-pairs.md) remain open.
The decisive observation would be a verified gap with A staying down,
B level at arrival and only then rising before A, compared with same-age
dives with similar movement and prey but uninterrupted clicks.

Use Python 3.11+ with NumPy and SciPy. In an external directory D put
the four byte ranges for sw14_119, sw15_061, sw15_078 and sw15_091
from [pins.tsv](../hunt-design/pins.tsv), each named datekey.txt.
Use [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)
clall.txt from the linked supplement, byte_start through byte_stop
minus one inclusive. No separate license, local analysis only. Put
sw15_061bprh10.mat and sw15_061cprh10.mat from
[S06 v2](../../SOURCES.md#s06-depth-and-posture) beside them.
[Plan](plan.md) gives exclusions and input checks. From repo root:

```sh
python3 -I experiments/between-climbs/audit.py "$D"
python3 -I experiments/between-climbs/audit.py "$D" --checks
python3 -I experiments/between-climbs/pressure.py "$D"
python3 -I experiments/between-climbs/recount.py "$D"
```

Codex selected the test, wrote and ran both calculations and checked
the files. No third-party rows included. Credit Tiago A. Marques and
the original field and annotation teams including the Dominica Sperm
Whale Project (S429C). Pressure and derived summaries from Ellen Jacobs,
Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy
DeRuiter and Peter Teglberg Madsen, [v2](https://doi.org/10.17632/msvscjgtfp.2),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Labels by
@yesetsissenov [T-1632](../behaviour-labels/README.md), same terms.
