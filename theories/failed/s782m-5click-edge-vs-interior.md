# T-4711 · Edge vs. interior interval ratio in 5-click Mediterranean codas (S782M)

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Mediterranean coda catalogue; zero listener or next-move claim) · **Frozen plan commit:** `95c051fae6` · **PR:** [#4711](https://github.com/DenisSergeevitch/whales2human/pull/4711)

## Question
In clean 5-click Mediterranean codas (`nclicks == 5`, `len(icis) == 4`) in `S782M`, is `ln(((ICI1 + ICI4) / 2) / ((ICI2 + ICI3) / 2))` systematically nonzero across dates and basins (`BAL` vs. `HEL`)?

## Results
| Spec | Units | Codas | Mean stat | 95% CI | Two-sided sign-flip `p` | Positive units |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 29 | 450 | 0.1646 | [0.1338, 0.2007] | 0.0001 | 29/29 |
| `G1` | 9 | 246 | 0.1640 | [0.1053, 0.2373] | 0.0035 | 9/9 |
| `G2` | 29 | 450 | 0.1646 | [0.1330, 0.2000] | 0.0001 | 29/29 |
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
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=2.776e-17`).
```bash
python3 experiments/s782m-5click-edge-vs-interior/score.py --self-test
python3 experiments/s782m-5click-edge-vs-interior/score.py --data-dir "$DATA_DIR" --json-out /tmp/s782m-5click-edge-vs-interior.json
python3 experiments/s782m-5click-edge-vs-interior/check.py --data-dir "$DATA_DIR" --json-in /tmp/s782m-5click-edge-vs-interior.json
```
