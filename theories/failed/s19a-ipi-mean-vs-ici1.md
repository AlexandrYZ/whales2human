# T-4737 · Mean within-coda IPI vs. opening interval (ICI1) in single-view S19A codas

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Dominica tag coda dataset; zero listener or next-move claim) · **Frozen plan commit:** `d184aa7ab9` · **PR:** [#4737](https://github.com/DenisSergeevitch/whales2human/pull/4737)

## Question
In single-tag-per-calendar-date `S19A` codas (14 canonical calendar dates) with finite positive `IPI` values and contiguous positive ICIs matching `nClicks - 1`, does mean `IPI` correlate with `ICI1`?

## Results
| Spec | Canonical dates | Codas | Mean stat | 95% CI | Exact sign-flip `p` | Positive dates |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 14 | 3173 | -0.0178 | [-0.1129, 0.0827] | 0.7352 | 6/14 |
| `G1` | 14 | 3173 | -0.0178 | [-0.1146, 0.0830] | 0.7352 | 6/14 |
| `G2` | 13 | 1148 | 0.0226 | [-0.1382, 0.1932] | 0.8000 | 7/13 |
| `G3` | 14 | 1871 | -0.0316 | [-0.1582, 0.0844] | 0.6315 | 7/14 |
| `G4` | 11 | 2924 | -0.0358 | [-0.1276, 0.0611] | 0.4932 | 4/11 |

## Interpretation & Scope
- `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) normalizes Hebrew month names (`מרץ -> 03`, `מאי -> 05`) so `18` raw `Date` spellings collapse to `14` canonical calendar dates before choosing one tag view per date (`0` dual-tag links).
- `Focal == 1` is treated strictly as a focal-annotation label (not independently verified caller identity), and blank `pair_category` is treated as `"unpaired annotation"` (not solo calling).
- No discovery or translation check changed.

## Strongest Limitation & Next Decisive Test
- Reused `S19A` has only `14` canonical calendar dates after single-tag deduplication and lacks synchronous recipient movement tracks.
- Next decisive test: measure the same relationship on new multi-tag recordings with verified caller attribution and pre-call recipient baselines.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=1.041e-17`).
```bash
python3 experiments/s19a-ipi-mean-vs-ici1/score.py --self-test
python3 experiments/s19a-ipi-mean-vs-ici1/score.py --data-dir "$DATA_DIR" --json-out /tmp/s19a-ipi-mean-vs-ici1.json
python3 experiments/s19a-ipi-mean-vs-ici1/check.py --data-dir "$DATA_DIR" --json-in /tmp/s19a-ipi-mean-vs-ici1.json
```
