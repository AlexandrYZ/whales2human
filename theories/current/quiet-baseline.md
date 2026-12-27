# T-3946 · What to expect before comparing a hunter's click count

27 December 2026 · @raphaelorlev with OpenAI Codex · [#3946](https://github.com/DenisSergeevitch/whales2human/pull/3946) · [Plan before scoring](https://github.com/raphaelorlev/whales2human/blob/bca4f61100e6fdae81265030b78ac71157f7c4e3/experiments/quiet-baseline/plan.md) · [Repeat](../../experiments/quiet-baseline/README.md)

**A recent rise in clicks predicts only part of that rise will last.** At times away from slow-click bouts, the best of our four rules for the next count used **0.24** of the excess in the last 20 seconds and **0.09** of the excess in the 20 seconds before those. Each excess is relative to the same direction in separate windows of that recording. We fitted those weights in 2023. They reduced mean squared error by **5.78%** against the strongest fixed rule in two other seasons. That rule simply uses the local average without adjusting for the last two counts.

**Whether one whale reacts to another remains open.** Around actual slow-click onsets, 906 eligible comparisons gave **5.31% fewer** later clicks than this adjustment predicts. The 95% interval runs from 15.42% fewer to 4.33% more. The rule works on average at control times. Conditions may be changing differently when a male begins a bout.

![Mean squared errors at control times and changes at slow-click onsets](../../experiments/quiet-baseline/counts.png)

## Why ask?

[T-3274](slow-click-summary.md#new-calculation-the-20-seconds-after-the-second-slow-click) measured a short drop after a male's slow clicks began. How large it looked depended on the earlier reference. Using all possible random times gave **−10.29%** compared with the latest 20 seconds and **−3.99%** compared with the previous 20. This is a count. [T-2038](../../discoveries/slow-click-listeners.md) measured time spent clicking over a minute. [#2105](https://github.com/DenisSergeevitch/whales2human/pull/2105) tested whether clicking continued at all. [#3690](https://github.com/DenisSergeevitch/whales2human/pull/3690) used different recordings off Norway.

Take a direction where the count normally averages 10 and the last two counts are 10 then 20. How many should we expect a little later? A rule carrying the recent excess forward in full gives 20. Ignoring it gives 10. Our fitted rule gives about 12.4. We chose between rules by their error **away from the listed bouts**, before applying the comparison to the real beginnings.

## What was measured

These are the same [S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks) recordings as before, collected at the Northeast Channel by the University of New Hampshire and JASCO Applied Sciences, archived at NOAA NCEI, with click tables by @abarsegov. We knew the published results for all seasons. We tested the baseline using the earlier study's season split. No new encounters were acquired.

* Each case links a bout beginning to one recorded direction with hunting clicks. The tables give counts in five-second bins. We used the last two complete 20 s windows before the first slow click. For the later count we estimated the second slow click from the bout's median gap, waited 2.7 s, then began at the first full bin. This can add almost five seconds.
* We moved the reference time by multiples of five seconds within the same file and direction. We required the whole comparison span to miss the real span and all listed bouts through 30 s after their ends. At a control time the rule uses only other control spans disjoint from it as references. References can come **later** in the recording. Even a direction's eligibility and the estimate of the second click use later observations. This is a retrospective comparison.
* Of 559 development cases, 475 supplied disjoint controls. Of 1,047 evaluation cases, 48 had no control and 93 had no disjoint pair. The remaining 906 covered 374 beginnings on 160 UTC dates in 53 weeks. Some controls repeat across cases. Each case has one vote after averaging its control targets. We resampled weeks and refitted the two weights on every draw.

## The planned comparison

| Adjustment for earlier counts | 2022 error | 2024–25 error | Pooled error | Saving from fitted weights, 95% interval |
| --- | ---: | ---: | ---: | ---: |
| Fitted in 2023 | 241.68 | 285.95 | 261.08 | — |
| Last count in full | 368.12 | 411.49 | 387.12 | 126.05 [111.04, 140.98] |
| Earlier count in full | 481.47 | 517.37 | 497.20 | 236.12 [183.83, 305.24] |
| No adjustment | 255.25 | 305.13 | 277.11 | 16.03 [5.97, 28.92] |

The units are squared clicks. The estimated improvement exceeded the planned 5% against each alternative. All 9,999 week resamples were usable. All three absolute savings had lower bounds above zero. Reweighting controls by the mix of earlier activity at the real onsets kept all three savings positive. The smallest saving against no adjustment after leaving out one week was 11.08 squared clicks. [Full comparison](../../experiments/quiet-baseline/output.txt)

**The fitted rule often loses individually.** Against no adjustment, it reduced error in 418 cases, tied in 26 and increased error in 462. Gains where it helps are larger. On 25 May 2024, 463.03 s into the 09:01:24 UTC recording at 138°, the fitted rule gave 62.90 squared clicks against 59.59. On 5 June, 183.49 s into the 03:21:24 UTC recording at −147°, it gave 51.27 against 60.36. [Examples chosen afterwards](../../experiments/quiet-baseline/examples.txt)

## What happened to the two original estimates?

| Same test seasons | Last 20 s | Earlier 20 s |
| --- | ---: | ---: |
| Original ratio of ratios, all 1,047 cases and uniform times | −10.29% | −3.99% |
| Same calculation on the 906 retained cases | −8.80% | −3.98% |
| Same ratio using the new control means on those cases | −8.37% | −3.25% |
| Use the entire excess over the control mean as an additive correction | −8.42% | −3.22% |

Allow partial weight on both earlier counts and the estimate is −5.31%, or −0.024 clicks/s. Using neither gives −4.42%. The fitted result was −6.36% in 2022 and −4.06% in 2024–25. Removing 40 cases overlapping another bout or its next 30 seconds gave −5.07%. The paired intervals for differences between the fitted and fixed onset estimates all include zero.

### Checks chosen after the primary result

[Follow-up plan](../../experiments/quiet-baseline/checks.md) · [Output](../../experiments/quiet-baseline/sensitivity.txt). These intervals keep the fitted weights fixed.

* **Impossible counts.** The linear adjustment gave 46 negative expectations at real onsets. For example, where a direction had 25 control times with zero later clicks, the adjusted prediction was −0.67 clicks. Setting each negative prediction to zero gave −5.81% and slightly improved control error. No individual negative count should be read literally.
* **Earlier activity.** In 176 cases an earlier count lay outside its own controls' range. In 93 the direction had no control in the same activity state. These groups overlap. Keeping the 699 passing both checks gave −2.78% [−15.72, +9.72].
* **Time order matters.** Restricting to earlier references gave −10.22% [−19.35, −1.20] in 753 cases. With all references for those same cases the estimate was −7.48% [−16.83, +1.75]. The paired difference, −2.74 percentage points [−7.23, +1.74], is uncertain. The interval below zero comes from an exploratory subset.
* **Before the bout.** On 744 cases with common controls for two windows, the last 20 s before the first slow click gave +6.10%, the later outcome −6.43%. Their paired difference was −12.53 points [−29.96, +3.76]. There is no clear evidence of a rise before the bout.

## What still needs to be measured

A shared change in hunting conditions can affect both the caller's timing and the other direction. [Loud slow clicks can hide other arrivals](slow-click-beat.md). A [listener direction](https://github.com/DenisSergeevitch/whales2human/pull/3045) can qualify because of later clicks. No received sound at a particular whale, identity or decision to stop is established. A useful next test would record the second arrival on a separately identified listener, establish eligibility beforehand and use continuous coverage through the next twenty seconds. The timing and reference rule should be fixed before those outcomes are seen.
