# T-4849 · Closing vs. opening interval ratio ln(ICI5 / ICI1) in 6-click Mediterranean codas (S782M)

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Mediterranean coda catalogue; zero listener or next-move claim) · **Frozen plan commit:** `c27d8b3d31` · **PR:** [#4849](https://github.com/DenisSergeevitch/whales2human/pull/4849)

## Question
In clean 6-click Mediterranean codas (`nclicks == 6`, `len(icis) == 5`) in `S782M`, is `ln(ICI5 / ICI1)` systematically nonzero across dates and basins (`BAL` vs. `HEL`)?

## Results
| Spec | Units | Codas | Mean stat | 95% CI | Two-sided sign-flip `p` | Positive units |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 18 | 195 | 1.1596 | [0.9316, 1.3895] | 0.0001 | 18/18 |
| `G1` | 3 | 67 | 1.0689 | [0.4917, 1.9776] | 0.2496 | 3/3 |
| `G2` | 18 | 195 | 1.1596 | [0.9258, 1.3876] | 0.0001 | 18/18 |
| `G3` | 0 | 0 | NA | NA | NA | 0/0 |
| `G4` | 0 | 0 | NA | NA | NA | 0/0 |

## Interpretation & Scope
- `S782M` (`med.csv`, SHA-256 `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71`) is filtered to `codacontam == 'clean'`, excludes `MED_DUPS`, and enforces `nclicks == len(icis) + 1`.
- Pooled dates in `P1`/`G1` combine `BAL` and `HEL` on `2006-07-23` and `2006-07-24`; `G2` separates `(basin, date)` explicitly, and `G3`/`G4` test `BAL` and `HEL` separately.
- No discovery or translation check changed. This is a within-coda structural measurement on a reused catalogue with no caller-identity or listener-response claim.

## Strongest Limitation & Next Decisive Test
- Reused `S782M` codas lack individual whale identity and synchronous recipient behavioral tracks.
- Next decisive test: measure the same interval pattern on newly collected, individually attributed Mediterranean multi-tag recordings with pre-call listener baselines.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=2.220e-16`).
```bash
python3 experiments/s782m-6click-last-vs-first-ici/score.py --self-test
python3 experiments/s782m-6click-last-vs-first-ici/score.py --data-dir "$DATA_DIR" --json-out /tmp/s782m-6click-last-vs-first-ici.json
python3 experiments/s782m-6click-last-vs-first-ici/check.py --data-dir "$DATA_DIR" --json-in /tmp/s782m-6click-last-vs-first-ici.json
```
