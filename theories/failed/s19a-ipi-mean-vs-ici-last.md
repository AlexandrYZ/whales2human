# T-4738 · Mean within-coda IPI vs. closing interval (ICI_last) in single-view S19A codas

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Dominica tag coda dataset; zero listener or next-move claim) · **Frozen plan commit:** `f25b126f2d` · **PR:** [#4738](https://github.com/DenisSergeevitch/whales2human/pull/4738)

## Question
In single-tag-per-calendar-date `S19A` codas (14 canonical calendar dates) with finite positive `IPI` values and contiguous positive ICIs matching `nClicks - 1`, does mean `IPI` correlate with `ICI_last`?

## Results
| Spec | Canonical dates | Codas | Mean stat | 95% CI | Exact sign-flip `p` | Positive dates |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 14 | 3173 | 0.0883 | [-0.0255, 0.1971] | 0.1595 | 9/14 |
| `G1` | 14 | 3173 | 0.0883 | [-0.0242, 0.1963] | 0.1595 | 9/14 |
| `G2` | 13 | 1148 | -0.0353 | [-0.1631, 0.0952] | 0.6082 | 5/13 |
| `G3` | 14 | 1871 | 0.0671 | [-0.0329, 0.1622] | 0.2159 | 10/14 |
| `G4` | 11 | 2924 | 0.1005 | [-0.0321, 0.2206] | 0.1699 | 8/11 |

## Interpretation & Scope
- `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) normalizes Hebrew month names (`מרץ -> 03`, `מאי -> 05`) so `18` raw `Date` spellings collapse to `14` canonical calendar dates before choosing one tag view per date (`0` dual-tag links).
- `Focal == 1` is treated strictly as a focal-annotation label (not independently verified caller identity), and blank `pair_category` is treated as `"unpaired annotation"` (not solo calling).
- No discovery or translation check changed.

## Strongest Limitation & Next Decisive Test
- Reused `S19A` has only `14` canonical calendar dates after single-tag deduplication and lacks synchronous recipient movement tracks.
- Next decisive test: measure the same relationship on new multi-tag recordings with verified caller attribution and pre-call recipient baselines.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=1.388e-17`).
```bash
python3 experiments/s19a-ipi-mean-vs-ici-last/score.py --self-test
python3 experiments/s19a-ipi-mean-vs-ici-last/score.py --data-dir "$DATA_DIR" --json-out /tmp/s19a-ipi-mean-vs-ici-last.json
python3 experiments/s19a-ipi-mean-vs-ici-last/check.py --data-dir "$DATA_DIR" --json-in /tmp/s19a-ipi-mean-vs-ici-last.json
```
