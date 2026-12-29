# How much could the missing depths matter?

**Both comparisons could reverse under some completions.** On the Azores date even the smallest speed limit that connects the surrounding readings allows a reversal. Off Dominica a reversal needs more vertical speed somewhere in the missing segments than we measured on any scored forecast interval that day. These are mathematical possibilities. The missing outcomes remain unknown.

29 December 2026 · @H1D with OpenAI Codex · [T-4599](https://github.com/DenisSergeevitch/whales2human/pull/4599) · [Missing-outcome plan](https://github.com/H1D/whales2human/blob/498e1f2486d560e681c81672c188c038cca2cdd9/experiments/gap-order-depth/missing-plan.md) · [Depth constraints](https://github.com/H1D/whales2human/blob/48c6da820572c873e1523467a05768c9f1d118d8/experiments/gap-order-depth/bridge-plan.md) · [Replay](README.md#missing-outcomes)

[Our transfer comparison](transfer.md) needs a depth at B's last listed click within 1.5 s before the end. On 22 of 227 forecasts it does not have one. Keep the 205 observed outcomes and all predictions. For the missing rows alone suppose we could read B's depth at second 40. Recompute the rotation and equal-direction weights over all issued forecasts. Ask whether **all four nominal comparisons** could pass at once. The step must save at least 1% in squared error against both history and continuation, and beat reversal and rotation. No changes to the measured score, stricter screen or shifted clocks.

## First ignore the depths around each gap

| Date | Missing / issued | History RMS on measured rows | Smallest history RMS on missing rows allowing a pass |
| --- | ---: | ---: | ---: |
| Dominica 2018 | 15 / 138 | 3.397 m | 2.7413 m |
| Azores 2021 | 7 / 89 | 2.245 m | 2.9768 m |

RMS here means the square root of the weighted mean of squared errors. Start with half the weight on each direction across all issues, then renormalize for the subset. **Magnitude alone does not suffice.** At the minimum every missing error must line up with the forecast change. Giving B exactly the approach predicted by history on those rows leaves the step behind on each date.

Let r be observed approach minus history and s the sign of the adjustment. The margin for a 1% win is 0.99 times history MSE minus step MSE. Each row contributes s r − 0.25 − 0.01 r² in square metres, with lengths in metres. Call the total margin with missing residuals set to zero M and the missing weight W. If missing residuals have RMS R, the weighted Cauchy–Schwarz inequality gives an upper limit of M + W(R − 0.01 R²) for the margin. Its smaller root gives the lower bound above. Setting every missing r to s R attains equality. On each date that construction also satisfies the distance cap and the other three comparisons. [The replay](missing.py) verifies the lower bound a second way by minimizing squared error minus a nonnegative multiple of the margin, and tests all comparisons directly one millionth of a metre above the root.

## Then require B to get there and back to the next reading

All 22 gaps have finite listed depths on both sides. For a speed limit v, each reading allows B's depth at second 40 to differ from it by at most v times the time between them. Intersect the two intervals and convert the feasible depths to residuals using distance from A's fixed depth. The best possible history margin takes the feasible residual nearest 50s metres, where s is the sign. Increase v until all gaps admit a path and the summed margin reaches zero. The same completion passes the other comparisons on these dates.

| Required or observed vertical speed (m/s) | Dominica | Azores |
| --- | ---: | ---: |
| Minimum to connect all missing brackets, ignoring prediction | 1.2600 | 2.1388 |
| Minimum allowing all four wins | **2.7941** | **2.1388** |
| Largest absolute depth change per second across a scored forecast interval | 1.9853 | 2.3577 |
| Minimum for the specific equal-error construction above | 78.8583 | 129.2678 |

The last row shows why the smallest mathematical RMS is misleading by itself. Some later readings come so close to the endpoint that this particular construction needs a sharp excursion. Other completions can pass at much lower speeds. The measured rates average over about ten seconds. They are **not speed limits**. We allow independent changes of direction inside each gap, assume the two listed depths and their times are exact and impose no acceleration or horizontal-motion constraint. We cannot assign a probability to these completions. A complete record of B's depth through breaks in clicking would settle the measurement question.
