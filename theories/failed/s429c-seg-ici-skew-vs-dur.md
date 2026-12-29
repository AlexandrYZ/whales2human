# T-4873 · Within-segment Bowley ICI skewness vs. segment duration in deep segments (S429C)

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused multi-site tagged-whale click-time dataset; zero listener or next-move claim) · **Frozen plan commit:** `74d35b4955` · **PR:** [#4873](https://github.com/DenisSergeevitch/whales2human/pull/4873)

## Question
Within qualifying deep segments (`z >= 200 m` per click, `>= 30` clicks, `>= 300 s`) in `S429C`, does Bowley ICI skewness (`(Q3 + Q1 - 2*Q2) / (Q3 - Q1)`) correlate with segment duration across tags?

## Results
| Spec | Tags | Segments | Mean stat | 95% CI | Two-sided sign-flip `p` | Positive tags |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 96 | 1170 | 0.0267 | [-0.0608, 0.1093] | 0.5219 | 53/96 |
| `G1` | 53 | 844 | 0.0662 | [-0.0412, 0.1744] | 0.2541 | 32/53 |
| `G2` | 87 | 973 | 0.0367 | [-0.0460, 0.1169] | 0.3833 | 46/87 |
| `G3` | 23 | 301 | -0.0626 | [-0.1841, 0.0629] | 0.3352 | 9/23 |
| `G4` | 73 | 869 | 0.0548 | [-0.0449, 0.1540] | 0.2865 | 44/73 |

## Interpretation & Scope
- `S429C` (`clall.txt` SHA-256 `266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2`, `ListOfTagsUsed.txt` SHA-256 `4756564011fa6dbadb4ede563cff1a285bfb3eccf4001f0fda25c4308ad58eb6`) filters every click strictly to `z >= 200 m` (`z >= 400 m` in `G2`) before segmenting at gaps `>= 300 s` and retaining segments with `>= 30` clicks and `>= 300 s` duration.
- No discovery or translation check changed. This is a single-tag foraging-click measurement with no listener-response claim.

## Strongest Limitation & Next Decisive Test
- Reused `S429C` click tables contain single-tag click times and depths without synchronous neighbor tracks, so foraging-segment correlations cannot test inter-whale communication.
- Next decisive test: measure whether deep-segment click patterns predict an independently tagged neighbor's foraging or dive change after controlling for the neighbor's prior trajectory.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=1.388e-17`).
```bash
python3 experiments/s429c-seg-ici-skew-vs-dur/score.py --self-test
python3 experiments/s429c-seg-ici-skew-vs-dur/score.py --data-dir "$DATA_DIR" --json-out /tmp/s429c-seg-ici-skew-vs-dur.json
python3 experiments/s429c-seg-ici-skew-vs-dur/check.py --data-dir "$DATA_DIR" --json-in /tmp/s429c-seg-ici-skew-vs-dur.json
```
