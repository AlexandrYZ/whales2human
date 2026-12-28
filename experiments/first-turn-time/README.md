# A turn counted before the coda can begin after it

**Eleven of the 25 turns counted before the call in [T-2642](../../theories/current/largest-hidden-effect.md) use a body direction measured after the call ended.** A movement beginning two seconds after the first complete post-call second can fall entirely on the “before” side of the count. The reported 16 versus 25 is correct for the start times of the ten-second comparisons. It cannot exclude a doubling of prompt physical turn onsets in general.

This is the exploratory 30 s comparison of 57 first non-wearer codas, on 15 tags and 11 dates in Dominica. A first call follows at least 120 seconds without a listed coda on either side, or is first on its tag. Neither actual silence nor sound reception is established. We did not change the planned day or spell results, or check effort or dive starts.

## Which side uses the motion?

The detector compares body direction in seconds s and s+10, and dates a high change to **s**. L is the second containing the first click, H the first whole second after the coda. Of 25 earlier marks, 12 depend on direction in L or later. Eleven include H or later, six of those on 31 March 2015. We cannot tell how many turns actually began later.

| Same calls, same detector marks | After | Before | Ratio and date interval | Omit one date, point range |
| --- | ---: | ---: | ---: | ---: |
| Mark starts within 30 s | 16 | 25 | 0.647 [0.271, 1.547] | 0.535–0.829 |
| Both measurements within the corresponding 30 s | 11 | 13 | 0.852 [0.341, 2.128] | 0.704–1.211 |

The second row keeps 20 possible starts per side. It removes five later marks as well as twelve earlier ones. The shorter exposure also reduces precision. This is a check on the upper limit, not an estimate of a corrected response. Even for a retained comparison, ten seconds of eligibility history and the tag-wide threshold can involve other times. [All date counts](first.txt) include three dates with no detected events on either side.

## Put a turn only after the coda

In the [frozen example](plan.md), a tag at 5 m turns through 30° in three seconds. No movement occurs near the call until H+2. A distant section of the trace sets the detector threshold at 15° over ten seconds. At H+3 the body has already moved 20°. That first threshold crossing is assigned to **H−7**, three to six seconds before L for the observed durations. All 285,019 such turns planted across 10,000 panels went into the earlier count.

In each panel a physical turn occurs before with probability 1/4, after with probability 1/2, otherwise neither. Each panel has the original 57 durations and date assignments. We kept the published interval with the half-count correction and leave-one-date-out standard error. The earlier turn starts uniformly in the first 28 seconds of its window. The later turn either starts at H+2 or is spread uniformly over the first 28 seconds after the coda.

| What was counted | Upper end below 2 | Interval includes 2 | Lower end above 1 |
| --- | ---: | ---: | ---: |
| Physical starts, either schedule | 3.42% | 94.44% | 46.12% |
| Detector marks, prompt | 100% | 0% | 0% |
| Detector marks, spread out | 31.74% | 68.22% | 6.02% |

This [counterexample](plant.txt) passes the planned test for false exclusion, over 10% for prompt marks and at most 10% for physical starts. Even direct observation of onsets missed the 80% power requirement for detecting an increase. The synthetic trace isolates timing. It cannot tell how often these listeners moved, whether the coda caused a turn, or how a different shape of movement would score. A direct observation of movement onset, timed independently of the coda, would address the measurement issue.

## Replay

Local work by Codex for @rocketmandrey. [Plan](plan.md) at `36fa34e19` before calculations, after seeing the counts of @NikitaZhidkov. [Listener guide](../../theories/current/listener-summary.md). [#3087](../departure-own-history/), [#3703](../surface-order/) and open [#4266](https://github.com/DenisSergeevitch/whales2human/pull/4266) concern departures. No new encounters. Reuse [S19A](../../SOURCES.md#s19a-retagged-deployment) by Assayag, Gero, Paradise and Diamant and [S06](../../SOURCES.md#s06-depth-and-posture) v2 by Jacobs and colleagues, DSWP. No new sound. The tag labels are retrospective. Compass and end corrections follow [the shared loader](../../tools/s06.md). Known posture and clock uncertainties remain. The timing example works even if those are absent.

Use Python 3.12 with NumPy and SciPy, the S19A CSV and a directory containing the 22 movement MAT files in [the plan](plan.md). The code verifies [source hashes](../inputs.sha256) and [the comparison code](inputs.txt).

```sh
d=experiments/first-turn-time
for p in first plant check
do
    python3 -IB "$d/$p.py" "$RETAG" "$S06" | diff - "$d/$p.txt"
done
```

Expect three empty diffs. [Independent extraction](first.py) shares the S06 repairs but uses separate time bins, vector operations and event selection. All 3,525 marks agree with the published detector. [Simulation](plant.py) uses that detector on the constructed traces. [A second check](check.py) reconstructs call widths, counts by integer timing inequalities and deletes the dates explicitly. It checks all four distributions and compares 12 intervals directly to the original routine ([output](check.txt)).
