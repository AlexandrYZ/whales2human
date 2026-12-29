# T-4851 · Edge vs. interior interval ratio in 6-click Mediterranean codas (S782M)

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Mediterranean coda catalogue; zero listener or next-move claim) · **Frozen plan commit:** `8237114bf9` · **PR:** [#4851](https://github.com/DenisSergeevitch/whales2human/pull/4851)

## Question
In clean 6-click Mediterranean codas (`nclicks == 6`, `len(icis) == 5`) in `S782M`, is `ln(((ICI1 + ICI5) / 2) / ((ICI2 + ICI3 + ICI4) / 3))` systematically nonzero across dates and basins (`BAL` vs. `HEL`)?

## Results
| Spec | Units | Codas | Mean stat | 95% CI | Two-sided sign-flip `p` | Positive units |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 18 | 195 | 0.1767 | [0.1346, 0.2317] | 0.0002 | 18/18 |
| `G1` | 3 | 67 | 0.2830 | [0.1410, 0.5495] | 0.2448 | 3/3 |
| `G2` | 18 | 195 | 0.1767 | [0.1351, 0.2337] | 0.0001 | 18/18 |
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
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=0.000e+00`).
```bash
python3 experiments/s782m-6click-edge-vs-interior/score.py --self-test
python3 experiments/s782m-6click-edge-vs-interior/score.py --data-dir "$DATA_DIR" --json-out /tmp/s782m-6click-edge-vs-interior.json
python3 experiments/s782m-6click-edge-vs-interior/check.py --data-dir "$DATA_DIR" --json-in /tmp/s782m-6click-edge-vs-interior.json
```
