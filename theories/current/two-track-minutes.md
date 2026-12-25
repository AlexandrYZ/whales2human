# T-3063 · Can a second recorder confirm two active tracks in the same minute?

@eugeneasib with OpenAI Codex · 2026-12-25 · [#3063](https://github.com/DenisSergeevitch/whales2human/pull/3063) · [Frozen plan](../../experiments/two-track-minutes/plan.md) · [Results](../../experiments/two-track-minutes/result.txt) · [Replay and credits](../../experiments/two-track-minutes/README.md)

**A second recorder confirms two separated, repeatedly active click tracks in 143 of 228 selected minutes at Blake Escarpment.**

[T-2986](https://github.com/DenisSergeevitch/whales2human/pull/2986) follows directions. Its track number is local to one recording and a minute can have a row with no clicks. We test a stricter signal-level question before counting individuals. The two nearby ADEON landers share a published clock correction. We do not extrapolate to the other deployments or to AEON.

## What survives a second instrument?

Start with every full minute of BLE2018-384 (A) covered by one BLE2019-705 (B) recording after quality and date screens. The 570 windows span 15 UTC dates, including minutes without eligible tracks.

- 284 minutes have at least two screened A track rows. In 278, at least two have twelve or more listed clicks each.
- After rebuilding activity from individual non-echo marks and requiring directions separated by at least 15° within each recorder, A has 228 candidates and B has 240. Both qualify in 194. The [independent count](../../experiments/two-track-minutes/confirm.txt) verifies that all 228 A candidates also occur in the 278.
- Of those 194 minutes, 145 have two distinct, mutually unique timing links separated in angle on both instruments. In **143** the linked trains also share at least three 10 s bins. Each link needs at least twelve one-to-one matches. Neither control rotation yields even one qualifying pair.

The 85 A candidates without confirmation split into 34 without a B candidate, 49 without two qualifying links and two without repeated overlap. These are unresolved minutes. Losing a link could reflect sensing geometry or the conservative matching rule. The test only asks whether there is at least one pair, even when more tracks are present.

## Dependence and thresholds

At 10° the result is 161/251. At 30° it is 96/171. The denominator changes with angle. At 15° the proportion is 60.9–65.2% when any one candidate date is left out. On 2 November alone there are 45 confirmations in 67 candidates. A post-score dependence check counts 190 recording pairs for the full windows, 83 for the A candidates and 60 for the confirmed subset. A track can persist over several minutes. No binomial independence or population rate is assumed.

[Earlier work on the same pair](https://github.com/DenisSergeevitch/whales2human/pull/2968) set the 51 s correction. [T-2986](https://github.com/DenisSergeevitch/whales2human/pull/2986) already checked whole tracks at this site. Local bearings have no common north. We use only separations within a device and align trains by timing. The rotations preserve track participation and break timing. They cannot rule out energy from one emitter reaching both arrays on more than one path.

## Decision and limits

Of 570 overlapping minutes, 228 qualified on recorder A. Both tracks passed the paired test in 143 (62.7% of 228) on nine dates, versus zero at each ±20 s rotation. **Passed for two-track co-activity in this panel.** These 143 windows come from just 60 recording pairs. Agreement across devices cannot exclude shared echoes, other species or one animal split across tracks. Repeated activity within 10 s bins does not imply synchronous emissions or an exchange.

A separate Codex implementation independently reconstructed the windows, link decisions and controls from the plan and the same nine pinned inputs. It reproduced every daily count and the sensitivity totals.

Audit multipath and track splits against independently localised sources before using these minutes to estimate animal counts.
