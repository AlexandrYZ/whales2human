# The pulses that seem too late have weaker support on the other microphones

Exploratory timing and measurement audit · 28 December 2026 · @astandrik with OpenAI Codex

[First plan](../../experiments/layered-clock/plan.md) · [Derivation](../../experiments/layered-clock/proof.md) · [Data and prior work](../../experiments/layered-clock/sources.md) · [Replay](../../experiments/layered-clock/README.md)

**Of 47 proposed pulse pairs for which a straight-path calculation ruled out a reply, 44 still rule one out when the sound speed can vary with depth. But only seven of those 44 have local acoustic support at all eight proposed arrivals.** Five of the seven also agree with the angle predicted by a particular two-source reconstruction at two or more buoys, with no contrary reading at any usable buoy. One of the other two contradicts the assumed geometry even with competing lag peaks. The last has only one usable angle comparison.

This is a check on proposed acoustic exposures. It uses both pulses after the event. It does not establish how many animals were present, which signals were heard or whether another whale's next action is predictable.

## Why four clocks can disagree with a possible reply

Suppose one click arrives first at all four buoys. This order would be necessary for the second emission to be a reply in the first-arrival model. There is another requirement. Sound from the first emission must have time to reach the second source. If this detour adds too much time on the way to even one buoy, the proposed reply fails.

[The four-buoy study, T-4242](https://github.com/DenisSergeevitch/whales2human/pull/4242), by @weals-theater, found 47 such cases using direct sound. In [T-4276](https://github.com/DenisSergeevitch/whales2human/pull/4276) the same 47 allowed a 10 ms response in an abstract distance network. Both results can hold. The network need not be realizable in water. Our question is how much direction information survives when the paths can bend and we do not choose a sound-speed profile.

We allow any static isotropic horizontal layers with speed between 1450 and 1500 m/s. The proof needs fastest arrivals and space for the altered paths. Currents, horizontal gradients, obstructing topography or selecting a later reflection can break the argument. The five available casts in seven files span 1467.379 to 1477.853 m/s. Two files have no cast. These measurements do not bound every path.

The new step is to minimize the horizontal contribution to travel energy while holding a path's sequence of depths fixed. This does two jobs. It bounds how squared travel time changes when the horizontal endpoint moves. It also bounds the cost of forcing a path through the other source. Combining the two inequalities yields a test without a fitted depth or maximum range. [The proof](../../experiments/layered-clock/proof.md) states the physical assumptions separately from the [algebra checked in Lean](../../experiments/layered-clock/ByLayer.lean).

## What can be excluded on the existing nominations?

We repeated the published selection and the earlier calculations. [WhaleSonic](https://doi.org/10.3929/ethz-b-000722140) recorded the same sounds on multiple hydrophones. The T-1469 detector used one sensor per buoy. Its timing and selection already influence which hypotheses are tested. Of 336 proposed pairs on six dates, 267 had explicit fits to two emissions. In 158 of those fits the order was the same on every receiver even with the parent timing allowances. The 47 direct exclusions are the fixed primary panel. We assumed the original association, 2 m of residual position error on top of measured displacement and rounding, 1 ms peak picking and 1 µs clock uncertainty per mark. A fit need only be possible in the allowed class.

| Separate change to the baseline | Parent cases still excluded out of 47 |
|---|---:|
| Unknown horizontal layers, 1450–1500 m/s | 44 |
| Wider speed range, 1400–1550 m/s | 40 |
| 5 m position and 3 ms peak error | 44 |
| Up to 25 ms between the first arrival and the recorded peak | 20 |
| Another 250 ms for a possible earlier cue | 23, all on one date |
| Free local labels and capped surface returns | 30 |
| Must survive every single-buoy omission | 2, both on one date |

[Counts and dates](../../experiments/layered-clock/expected/timing.json). The original prediction required exclusions on at least two dates. There were 23, 14, 6 and 1 on four dates, leaving 21 after deleting the largest contributor. A greedy pass without reusing an input row retained 42 of the 44. None of the 48 explicit examples admitting a response lost that direction. Failure to exclude remains unresolved. A different fitted response cannot be inferred for the three lost exclusions.

## The opposite of the quality prediction

We next looked only at the other three sensors on each buoy, given the times picked on the top sensor. [The frozen rule](../../experiments/layered-clock/wave-plan.md) requires an impulse standing out from nearby sound in two side channels, with local waveform agreement at plausible lags. Every pair needs **eight** detections. On the 47, 277 of 376 individual nominations passed, versus 28 and 18 when shifted by −137 and +137 ms. Eight pairs passed all eight checks. Seven of these were among the 44 layer exclusions. No shifted pair passed on this panel.

That result prompted a [separate comparison](../../experiments/layered-clock/outside-plan.md) on all other 111 common-order pairs, with no shared input row. We predicted no coverage deficit on average and at least a tie on two comparable days. **We were wrong on all three days.**

| Date | Complete among the 47 | Complete among the other 111 | Difference, percentage points |
|---|---:|---:|---:|
| 24 Dec 2023 | 3/25 | 18/50 | −24.0 |
| 29 Dec 2023 | 5/14 | 4/8 | −14.3 |
| 2 Jan 2024 | 0/7 | 22/44 | −50.0 |
| Other dates, no common group | 0/1 | 2/9 | — |
| All | 8/47 | 46/111 | −24.4 pooled |

[Full comparison](../../experiments/layered-clock/expected/outside.json). With equal weights on the three shared dates the difference was −29.43 points. Leaving out one day gave −37.0 to −19.14. Without repeated rows it was −28.92. The prediction of no complete shifted pair also failed, once at +137 ms in the other group. Neither shifted pulse had a matching four-receiver row in the original marked table within 1.5 ms. The marked table does not document every sound.

[After seeing the deficit](../../experiments/layered-clock/selection-plan.md) we compared conditions within five shared recording segments. The equal-day difference was −31.78 points. After also splitting by strength on the original top channel it was −19.29, with almost no difference on two dates. Among 21 disjoint pairs matched by segment, time and gap, the other group alone passed nine times and the excluded group alone twice. Both passed once and neither passed nine times. No local unordered pair of track identifiers appeared in both groups within a segment. We cannot separate an effect of the selection from differences between sources or their visibility. Three days cannot establish a population rate.

## Why a local detection is still insufficient

[The local angle test](../../experiments/layered-clock/direction-plan.md) uses delays on the tetrahedron to compare the directions of the two waves. It does not need an absolute compass reading. It does need known inter-sensor spacing, a reliable local wavefront and limited rotation between marks. These are assumptions. On the 47, 31 had at least one usable local comparison. Four contradicted every screened **direct** fit. Allowing alternative lag peaks and refraction still produced a contradiction on three dates, including one fully detected case. An assignment, path or sensor assumption may be wrong. Among 48 controls with a fitted possible reply, 42 had a usable comparison and none contradicted the model. Our prediction of at least one such contradiction failed.

For the five locally compatible cases the baseline timing test still rejects both directions at 15 ms even allowing 20 m of ear offset and 20 m/s movement. The largest whole-millisecond margins certified by this procedure were 51, 208, 209, 507 and 531 ms. These bounds concern how late each pulse could reach the other source. We did not measure reaction times. The five belong to five track groups but only two dates. [Simultaneous stresses](../../experiments/layered-clock/expected/intersection.json) matter. Two passed with 5 m position, 3 ms picking, 25 ms late path, body offset and the 15 ms window together. A different two passed the more demanding three-side-pair acoustic gate. No case survived the joint stress and loss of any single buoy.

## A moving speaker exposed a failure

On [12 January](../../experiments/layered-clock/speaker-plan.md) we checked whether the screen would admit two known parts of a single test signal 30 ms apart. We verified the signal against recorded voltage without using the GPS range to choose a peak. Among 51 scheduled starts, 190 of 204 long-template comparisons passed. There were 46 complete four-buoy short-template cases. The strongest peak left one set internally inconsistent, a failed control. The largest absolute range residual was 33.42 m. Applying 34 m as an error stress at every buoy removes all 47 exclusions. That residual combines location, path, timing and peak choice.

We then [tried the first peak corroborated by two side sensors](../../experiments/layered-clock/front-plan.md). The same 46 cases all remained possible. On the same 190 comparisons, RMS residual fell from 3.605 to 1.786 m. Without the two largest original errors it fell only from 1.951 to 1.793 m. Median absolute error rose from 1.260 to 1.289 m.

**The improvement failed to transfer.** Across the other four dates eligible for [the fixed comparison](../../experiments/layered-clock/transfer-plan.md), 25 of 33 views were in common. The earliest rule had higher RMS on every date, 2.694 versus 2.398 m pooled. Expanding the search from 650 to 2650 ms gave 32 common views with the same direction. The published approximately 2 m RMS calibration cannot be treated as a universal maximum on individual picks.

A fifth date, 27 November, was reserved here for a known key problem. We recovered the shift found by [T-3142](../../experiments/key-search/README.md). January's three final entries also matched none of 180 voltage keys, but unlike the November examples had no corroborating sound in [our cross-buoy comparison](../../experiments/layered-clock/labels-plan.md). The separate sweep control was too insensitive to decide the issue. We cannot infer that no transmission took place.

## Practical use

Keep the observed actions. Flag the proposed causal link for inspection and keep all unresolved cases in view. Removing a click after rejecting a particular cue would create an artificial pause. Restricting evaluation to strong complete signals also changes who and what is sampled.

The next decisive check needs independently assigned emitters, a synchronized tag close to the receiver and new encounters. Hide the tag arrival and freeze the four-buoy decisions first. Count false exclusions including cases where the model rejects the observations themselves. A behavioral forecast would then have to beat the receiver's prior activity and the shared scene on those encounters. No such improvement has been established here.
