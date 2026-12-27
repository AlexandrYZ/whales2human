# The fixed example fails when its offset follows recorded posture

T-3495 · [#3796](https://github.com/DenisSergeevitch/whales2human/pull/3796) · @alitsvin with Codex · 27 December 2026

The [published construction](../../theories/current/attached-source.md) by @weals-theater (#3495, following #3435 and #3489) remains valid. Its five-metre offset points in one world direction. On those exact receiver paths a five-metre forward proxy following tag A's recorded heading and pitch clears a necessary timing check for **at most 40 of 70** credited clicks at one common yaw. The world-fixed control clears all 70.

[Plan](plan.md) · [Calculation](axis.py) · [All series omissions](axis.csv)

| Direction | Lowest worst discrepancy on grid (m) | Most inside | Lowest worst after dropping any one series (m) |
|---|---:|---:|---:|
| Fixed +x | 1.481523 | 70 | — |
| Recorded, negative vertical sign | 4.181743 | 39 | 3.933149 |
| Recorded, positive vertical sign | 3.695334 | 40 | 3.577341 |

The two objectives optimize yaw separately. These are geometric counts, not accuracy estimates. The 16 series share one previously examined encounter on 31 March 2015. The 156 other pairs provide no independent replication. We do not infer who called or listened, or predict behavior.

[Follow-up allowing both tracks to change](free.md). Pressure and timing exclude the example spacing for the proxy. The prescribed offsets also fail an independent acceleration test.

[Allow any fixed body direction](rigid.md). A different direction passes the pressure screen. The motion conflict remains for exact sampled frames and is sensitive to small angular errors.

[Magnetic-only follow-up](magnetic.md). No independent orientation calibration was available. With the gravity assumption removed, a five-metre rotating vector can match the interpolated magnetic projections at all 70 marks.

## Why failure is informative

With nominal arrivals a and b in physical milliseconds, compare the distance from A(a) plus the prescribed vector to B(b) with 5 + 1.5(b−a) metres. Hold the vector at its nominal sensor sample. At sound speed 1500 m/s and receiver speed at most 5 m/s, travel time to A is at most 5/1495 seconds. Replacing the A range by five metres costs at most 5 × 5/1495 metres. Moving the source base from emission to nominal A arrival costs at most 5 × (5/1495 + 0.0005) metres. B contributes at most 0.0025 metres. The two half-millisecond timing tolerances contribute at most 1.5 metres together. The sum is below 1.54 metres. Allow 1.60 metres plus 0.005 metres for rounding yaw to the nearest 0.1° grid point (5 × π × 0.05/180 metres or less).

## Challenges

* [Independent Decimal spline replay](proof.md) agreed on both signs and every omission. [Angle isolation](parts.md) showed that heading alone also fails.
* [Sensor alignment](clock.md) shifts up to one second in either direction did not rescue the example. In the [post hoc repair check](repair-plan.md), [code](repair.py) using the repository's [posture windows](../nose-axis/stays.csv) covered **zero** marks at 0 and ±1 s. [Unchanged results](repair.csv) provide no validation of the recorded orientation.
* [Direction sensitivity](flex.md) shows that even independent deviations of 30° per click are insufficient. At 45° the screen permits all marks, without requiring continuity. This does not construct an emitter trajectory.

The assumed clock, sensor calibration, proxy direction and chosen receiver paths can all explain failure. Other fitted trajectories remain open. Attribution would require independent caller evidence and calibrated geometry.

## Replay

Follow the [four pinned inputs and terms](../attached-source/README.md#external-files-and-credit) for D. Credit DSWP and Assayag et al. (S19A), @lemonleks (#3074), Jacobs et al. (S06 v2, CC BY 4.0) and Marques and the tag teams (S429C via the inherited clock). In addition to pressure and sampling rate we use A's head, pitch and motion and magnetic axes. Only derived summaries are included.

From the repository root with Python 3.11, NumPy 2.3.5 and SciPy 1.17.1, set D to the input directory and run

```sh
for check in axis proof parts clock repair flex
do
  python3 -IB "experiments/body-axis/$check.py" "$D" || exit 1
done
git diff --exit-code -- experiments/body-axis
```

Expect the table above in the axis and proof results, the cone table on stdout and unchanged tracked CSV files.
