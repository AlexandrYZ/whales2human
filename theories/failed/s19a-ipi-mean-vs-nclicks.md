# T-4870 · Mean within-coda IPI vs. click count in single-view S19A codas

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Dominica tag coda dataset; zero listener or next-move claim) · **Frozen plan commit:** `99ef16e497` · **PR:** [#4870](https://github.com/DenisSergeevitch/whales2human/pull/4870)

## Question
In single-tag-per-calendar-date `S19A` codas (14 canonical calendar dates) with finite positive `IPI` values, does mean `IPI` correlate with `nClicks`?

## Results
| Spec | Canonical dates | Codas | Mean stat | 95% CI | Exact sign-flip `p` | Positive dates |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 14 | 3185 | 0.0516 | [-0.0364, 0.1379] | 0.2816 | 8/14 |
| `G1` | 14 | 3185 | 0.0516 | [-0.0360, 0.1370] | 0.2816 | 8/14 |
| `G2` | 12 | 1143 | 0.1048 | [-0.0186, 0.2208] | 0.1279 | 7/12 |
| `G3` | 14 | 1880 | 0.0863 | [-0.0590, 0.2126] | 0.2478 | 9/14 |
| `G4` | 11 | 2935 | 0.0378 | [-0.0534, 0.1204] | 0.4307 | 6/11 |

## Interpretation & Scope
- `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) normalizes Hebrew month names (`מרץ -> 03`, `מאי -> 05`) so `18` raw `Date` spellings collapse to `14` canonical calendar dates before choosing one tag view per date (`0` dual-tag links).
- `Focal == 1` is treated strictly as a focal-annotation label (not independently verified caller identity), and blank `pair_category` is treated as `"unpaired annotation"` (not solo calling).
- No discovery or translation check changed.

## Strongest Limitation & Next Decisive Test
- Reused `S19A` has only `14` canonical calendar dates after single-tag deduplication and lacks synchronous recipient movement tracks.
- Next decisive test: measure the same relationship on new multi-tag recordings with verified caller attribution and pre-call recipient baselines.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=6.939e-18`).
```bash
python3 experiments/s19a-ipi-mean-vs-nclicks/score.py --self-test
python3 experiments/s19a-ipi-mean-vs-nclicks/score.py --data-dir "$DATA_DIR" --json-out /tmp/s19a-ipi-mean-vs-nclicks.json
python3 experiments/s19a-ipi-mean-vs-nclicks/check.py --data-dir "$DATA_DIR" --json-in /tmp/s19a-ipi-mean-vs-nclicks.json
```
