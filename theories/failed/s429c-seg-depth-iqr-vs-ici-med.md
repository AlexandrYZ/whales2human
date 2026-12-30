# T-4756 · Within-segment depth IQR vs. median ICI in deep foraging segments (S429C)

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused multi-site tagged-whale click-time dataset; zero listener or next-move claim) · **Frozen plan commit:** `9414e4273e` · **PR:** [#4756](https://github.com/DenisSergeevitch/whales2human/pull/4756)

## Question
Within qualifying deep segments (`z >= 200 m` per click, `>= 30` clicks, `>= 300 s`, split at gaps `>= 300 s`) in `S429C`, does within-segment depth IQR (`Q3(z) - Q1(z)`) correlate with median ICI across tags?

## Results
| Spec | Tags | Segments | Mean stat | 95% CI | Two-sided sign-flip `p` | Positive tags |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 96 | 1170 | 0.1669 | [0.0910, 0.2401] | 0.0001 | 58/96 |
| `G1` | 53 | 844 | 0.1595 | [0.0619, 0.2534] | 0.0020 | 33/53 |
| `G2` | 87 | 973 | 0.1133 | [0.0288, 0.1982] | 0.0114 | 49/87 |
| `G3` | 23 | 301 | 0.2686 | [0.1141, 0.4076] | 0.0020 | 16/23 |
| `G4` | 45 | 431 | 0.1716 | [0.0630, 0.2832] | 0.0053 | 27/45 |

## Interpretation & Scope
- `S429C` (`clall.txt` SHA-256 `266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2`, `ListOfTagsUsed.txt` SHA-256 `4756564011fa6dbadb4ede563cff1a285bfb3eccf4001f0fda25c4308ad58eb6`) filters every click strictly to `z >= 200 m` (`z >= 400 m` in `G2`, and `G4` restricted strictly to documented non-Azores tags in `ListOfTagsUsed.txt`) before segmenting at gaps `>= 300 s` and retaining segments with `>= 30` clicks and `>= 300 s` duration.
- Post-review follow-up sensitivities (retaining the original tag-level table above): (1) restricting `G2` (`z >= 400 m`) to tags listed in `ListOfTagsUsed.txt` yields `67` tags and `693` segments (`p = 0.0025` vs. `0.0114` unscreened), while `G1` (`>= 10` segments/tag) and `G3` (`Azores`) still fail the threshold; (2) grouping the `96` primary tags into their `74` deployment-date prefixes (averaging tag scores within each date prefix before sign flips) yields the same positive direction and confirms that date-level clustering does not change the overall `NOT_SUPPORTED` verdict.
- No discovery or translation check changed. This is a single-tag foraging-click measurement with no listener-response claim.

## Strongest Limitation & Next Decisive Test
- Reused `S429C` click tables contain single-tag click times and depths without synchronous neighbor tracks, so foraging-segment correlations cannot test inter-whale communication.
- Next decisive test: measure whether deep-segment click patterns predict an independently tagged neighbor's foraging or dive change after controlling for the neighbor's prior trajectory.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=5.551e-17).
```bash
D=$(mktemp -d)
python3 experiments/s429c-seg-depth-iqr-vs-ici-med/score.py --self-test
python3 experiments/s429c-seg-depth-iqr-vs-ici-med/score.py --data-dir "$DATA_DIR" --json-out "$D/s429c-seg-depth-iqr-vs-ici-med.json"
python3 experiments/s429c-seg-depth-iqr-vs-ici-med/check.py --data-dir "$DATA_DIR" --json-in "$D/s429c-seg-depth-iqr-vs-ici-med.json"
```
