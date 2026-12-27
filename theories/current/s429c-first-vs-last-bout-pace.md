# T-4090 · Last vs. first mid-segment click-bout pace ln(ICI_last / ICI_first) in S429C (`95` tags)

- **Verdict:** `SUPPORTED` (Stage 3; individual foraging click-segment dynamics; zero listener or social-call claim; reused recordings)
- **PR:** [#4090](https://github.com/DenisSergeevitch/whales2human/pull/4090)
- **Frozen plan:** [`experiments/s429c-first-vs-last-bout-pace/plan.md`](../../experiments/s429c-first-vs-last-bout-pace/plan.md) (committed in `551fc5dff` before scoring)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s429c-first-vs-last-bout-pace/score.py) · [`check.py`](../../experiments/s429c-first-vs-last-bout-pace/check.py) (pure Python stdlib, max diff `5.551e-17`)
- **Dataset:** Reused `S429C` (`clall.txt` + `ListOfTagsUsed.txt`, `118` listed tags across 7 global regions; excludes 32 unlisted sonar-exposed tags; credits Tiago A. Marques' supplement and the original multi-site tag teams, including the Dominica Sperm Whale Project).

## Plain-language summary

Within deep `> 120 s`-delimited click segments (`max_seg_z >= 200 m`) containing `>= 3` listed-click bouts separated by `5–60 s` gaps (`>= 5` clicks and `>= 4` intervals in `(0.20, 2.50] s` per bout) in `S429C`, is the final bout's median click interval systematically faster or slower (`ln(med_ICI_last / med_ICI_first)`) than the opening bout's? Across `95` qualifying listed tags (`862` observations), `P1` is **`-0.4145`** (`4/95` positive tags, `p = 0.0001`, 95% CI `[-0.4658, -0.3658]`), with guards `G1` `-0.4146` (`p = 0.0001`), `G2` `-0.4100` (`p = 0.0001`), `G3` `-0.4302` (`p = 0.0001`), `G4` `-0.3437` (`p = 0.0001`), yielding **`SUPPORTED`** under the frozen `p < 0.01` rule across `P1` and `G1`–`G4`.

## Observed results vs. pre-registered guards

| Spec | Units | Observations | `mean_stat` | `p_val` | Pos units | 95% boot CI |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1`** (All listed clicks (`max_seg_z >= 200 m`), by tag) | 95 | 862 | `-0.4145` | `0.0001` | `4/95` | `[-0.4658, -0.3658]` |
| **`G1`** (Rapid-click runs removed (`>= 5` consecutive ICIs `< 0.2 s` stripped before segmenting)) | 95 | 863 | `-0.4146` | `0.0001` | `4/95` | `[-0.4645, -0.3648]` |
| **`G2`** (Recording-day clustering (`tag[:-1]`)) | 70 | 862 | `-0.4100` | `0.0001` | `4/70` | `[-0.4666, -0.3534]` |
| **`G3`** (Deeper segments (`max_seg_z >= 400 m`)) | 93 | 822 | `-0.4302` | `0.0001` | `2/93` | `[-0.4797, -0.3831]` |
| **`G4`** (Deep bouts only (mean bout depth `>= 200 m` for both first and last bout)) | 94 | 839 | `-0.3437` | `0.0001` | `5/94` | `[-0.3869, -0.3023]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** The first and last bouts of a `> 120 s` segment typically sample descent vs. ascent (which differ in depth and pace, `T-2463`), so even with `G4` (`>= 200 m` bouts), within-dive depth differences remain confounded with bout order.
- **Next decisive test:** Compare opening vs. closing bout pace strictly within depth-matched bottom-phase bouts on continuous-pressure DTAGs.

## Reproduction

```bash
python3 -I experiments/s429c-first-vs-last-bout-pace/score.py --self-test
python3 -I experiments/s429c-first-vs-last-bout-pace/score.py --data-dir "$D" --json-out "$D/t4090.json"
python3 -I experiments/s429c-first-vs-last-bout-pace/check.py --data-dir "$D" --score-json "$D/t4090.json"
```
