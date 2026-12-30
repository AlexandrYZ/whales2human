# T-4792 · Log interval ratio ln(ICI3 / ICI2) vs. duration in single-view 5-click S19A codas

**Verdict:** `SUPPORTED` · **Stage:** Stage 3 (reused Dominica tag coda dataset; zero listener or next-move claim) · **Frozen plan commit:** `7b22df0ce5` · **PR:** [#4792](https://github.com/DenisSergeevitch/whales2human/pull/4792)

## Question
In single-tag-per-calendar-date 5-click `S19A` codas (`nClicks == 5`, contiguous ICIs matching `nClicks - 1`, 14 canonical calendar dates), does scale-invariant `ln(ICI3 / ICI2)` correlate with total coda duration?

## Results
| Spec | Canonical dates | Codas | Mean stat | 95% CI | Exact sign-flip `p` | Positive dates |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `P1` | 14 | 2382 | -0.5668 | [-0.6841, -0.4447] | 0.0001 | 0/14 |
| `G1` | 14 | 2382 | -0.5668 | [-0.6857, -0.4476] | 0.0001 | 0/14 |
| `G2` | 12 | 930 | -0.5437 | [-0.6492, -0.4271] | 0.0005 | 0/12 |
| `G3` | 14 | 1380 | -0.6230 | [-0.7236, -0.5072] | 0.0001 | 0/14 |
| `G4` | 11 | 2202 | -0.5642 | [-0.7016, -0.4309] | 0.0010 | 0/11 |

## Interpretation & Scope
- `S19A` (`S19A.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) normalizes Hebrew month names (`מרץ -> 03`, `מאי -> 05`) so `18` raw `Date` spellings collapse to `14` canonical calendar dates before choosing one tag view per date (`0` dual-tag links).
- `Focal == 1` is treated strictly as a focal-annotation label (not independently verified caller identity), and blank `pair_category` is treated as `"unpaired annotation"` (not solo calling).
- Independent peer check & coda-type mixture caveat (@raphaelorlev): an independent recount confirmed `P1` (`2,382` codas across `14` dates). Because `P1` pools 5-click coda types (`1,799` `1+1+3` codas vs. `368` `5R1` codas) that differ in both duration and rhythm, roughly 40% of the pooled correlation arises from coda-type mixture. Holding `guy_coda_type` constant reduces the correlation to the same sign (type-demeaned: `-0.334` / `p = 0.001` on `#4792`, `+0.308` / `p = 0.013` on `#4794`, `-0.322` / `p = 0.003` on `#4866`), with the remaining within-type signal driven by `1+1+3` (`-0.438` / `p = 0.005`, `+0.418` / `p = 0.009`, `-0.359` / `p = 0.021`; all other types combined near zero) because the first two gaps of `1+1+3` stretch faster than total duration.
- No discovery or translation check changed.

## Strongest Limitation & Next Decisive Test
- Reused `S19A` has only `14` canonical calendar dates after single-tag deduplication and lacks synchronous recipient movement tracks.
- Next decisive test: measure the same relationship on new multi-tag recordings with verified caller attribution and pre-call recipient baselines.

## Reproduction
- `score.py` uses NumPy; `check.py` is pure Python standard library (`CHECK_PASS max_diff=1.110e-16).
```bash
D=$(mktemp -d)
python3 experiments/s19a-5click-ici32-vs-dur/score.py --self-test
python3 experiments/s19a-5click-ici32-vs-dur/score.py --data-dir "$DATA_DIR" --json-out "$D/s19a-5click-ici32-vs-dur.json"
python3 experiments/s19a-5click-ici32-vs-dur/check.py --data-dir "$DATA_DIR" --json-in "$D/s19a-5click-ici32-vs-dur.json"
```
