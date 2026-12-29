# T-4712 · Second vs. first interval ratio ln(ICI2 / ICI1) in 4-click Mediterranean codas (S782M)

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Mediterranean coda catalogue; zero listener or next-move claim) · **Frozen plan commit:** `6c5ec58ada` · **PR:** [#4712](https://github.com/DenisSergeevitch/whales2human/pull/4712)

## Question
In clean 4-click Mediterranean codas (`nclicks == 4`, `len(icis) == 3`) in `S782M`, is `ln(ICI2 / ICI1)` systematically nonzero across dates and basins (`BAL` vs. `HEL`)?

## Results
| Spec | Units | Codas | Mean stat | 95% CI | Two-sided sign-flip `p` | Positive units |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 77 | 2842 | 0.0412 | [0.0155, 0.0666] | 0.0024 | 47/77 |
| `G1` | 59 | 2659 | 0.0397 | [0.0138, 0.0657] | 0.0051 | 36/59 |
| `G2` | 77 | 2842 | 0.0412 | [0.0156, 0.0668] | 0.0015 | 47/77 |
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
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=6.939e-18`).
```bash
python3 experiments/s782m-4click-ici2-vs-ici1-ratio/score.py --self-test
python3 experiments/s782m-4click-ici2-vs-ici1-ratio/score.py --data-dir "$DATA_DIR" --json-out /tmp/s782m-4click-ici2-vs-ici1-ratio.json
python3 experiments/s782m-4click-ici2-vs-ici1-ratio/check.py --data-dir "$DATA_DIR" --json-in /tmp/s782m-4click-ici2-vs-ici1-ratio.json
```
