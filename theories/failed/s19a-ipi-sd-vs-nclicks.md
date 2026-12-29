# T-4734 · Within-coda IPI standard deviation vs. click count in single-view S19A codas

**Verdict:** `NOT_SUPPORTED` · **Stage:** Stage 3 (reused Dominica tag coda dataset; zero listener or next-move claim) · **Frozen plan commit:** `161b57043e` · **PR:** [#4734](https://github.com/DenisSergeevitch/whales2human/pull/4734)

## Question
In single-tag-per-calendar-date `S19A` codas (14 canonical calendar dates after normalizing Hebrew months from 18 raw `Date` spellings) with `>= 3` finite positive `IPI` values, does within-coda `IPI` SD correlate with `nClicks`?

## Results
| Spec | Canonical dates | Codas | Mean stat | 95% CI | Exact sign-flip `p` | Positive dates |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 14 | 3185 | 0.1054 | [-0.0005, 0.2066] | 0.0806 | 9/14 |
| `G1` | 14 | 3185 | 0.1054 | [-0.0038, 0.2093] | 0.0806 | 9/14 |
| `G2` | 12 | 1143 | 0.0594 | [-0.0275, 0.1449] | 0.2305 | 7/12 |
| `G3` | 14 | 1880 | 0.0788 | [-0.0453, 0.2101] | 0.2600 | 8/14 |
| `G4` | 11 | 2935 | 0.1044 | [-0.0089, 0.2068] | 0.0996 | 7/11 |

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
python3 experiments/s19a-ipi-sd-vs-nclicks/score.py --self-test
python3 experiments/s19a-ipi-sd-vs-nclicks/score.py --data-dir "$DATA_DIR" --json-out /tmp/s19a-ipi-sd-vs-nclicks.json
python3 experiments/s19a-ipi-sd-vs-nclicks/check.py --data-dir "$DATA_DIR" --json-in /tmp/s19a-ipi-sd-vs-nclicks.json
```
