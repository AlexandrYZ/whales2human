# T-4795 · Within-coda IPI range vs. coda duration in single-view S19A codas

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Dominica tag coda dataset; zero listener or next-move claim) · **Frozen plan commit:** `42f261600c` · **PR:** [#4795](https://github.com/DenisSergeevitch/whales2human/pull/4795)

## Question
In single-tag-per-calendar-date `S19A` codas (14 canonical calendar dates) with `>= 3` contiguous positive `IPI` values, does `max(IPI) - min(IPI)` correlate with coda `Duration`?

## Results
| Spec | Canonical dates | Codas | Mean stat | 95% CI | Exact sign-flip `p` | Positive dates |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 14 | 3185 | 0.0364 | [-0.0455, 0.1274] | 0.4592 | 8/14 |
| `G1` | 14 | 3185 | 0.0364 | [-0.0470, 0.1277] | 0.4592 | 8/14 |
| `G2` | 13 | 1150 | 0.1389 | [0.0155, 0.2651] | 0.0605 | 9/13 |
| `G3` | 14 | 1880 | 0.0210 | [-0.0615, 0.1130] | 0.6699 | 8/14 |
| `G4` | 11 | 2935 | 0.0180 | [-0.0584, 0.1010] | 0.6982 | 6/11 |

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
python3 experiments/s19a-ipi-range-vs-duration/score.py --self-test
python3 experiments/s19a-ipi-range-vs-duration/score.py --data-dir "$DATA_DIR" --json-out /tmp/s19a-ipi-range-vs-duration.json
python3 experiments/s19a-ipi-range-vs-duration/check.py --data-dir "$DATA_DIR" --json-in /tmp/s19a-ipi-range-vs-duration.json
```
