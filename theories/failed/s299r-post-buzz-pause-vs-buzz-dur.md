# T-2981 · Foraging buzz duration does not predict post-buzz silent pause duration in baseline `S299R` dives

- **Verdict:** `NOT_SUPPORTED` (Stage 3; zero listener claim)
- **PR:** [#2981](https://github.com/DenisSergeevitch/whales2human/pull/2981)
- **Frozen plan:** [`experiments/s299r-post-buzz-pause-vs-buzz-dur/plan.md`](../../experiments/s299r-post-buzz-pause-vs-buzz-dur/plan.md)
- **Scorer & independent verifier:** [`score.py`](../../experiments/s299r-post-buzz-pause-vs-buzz-dur/score.py) · [`check.py`](../../experiments/s299r-post-buzz-pause-vs-buzz-dur/check.py) (pure Python stdlib, max diff `6.467e-15`)
- **Dataset:** `S299R` (`s299r_supplement.csv`, strictly pre-exposure deduplicated baseline `Focal == TRUE`, `ExposureType == BP`, `label == BUZZ`, `pausedur > 0`, `7` qualifying day-clusters, `365` buzzes; SHA-256 verified at runtime; Isojunno et al. / 3S northern Norway DTAG archive cited in [`SOURCES.md`](../../SOURCES.md))

## Plain-language summary

After a sperm whale finishes a prey-capture buzz, it pauses silently before resuming regular clicking. Do longer buzzes lead to longer post-buzz recovery or prey-handling pauses? Across `7` strictly pre-exposure baseline day-clusters (`365` buzzes) in `S299R`, after controlling for depth (`depth_km`), vertical speed (`vspeed_mean`), body pitch (`pitch_mean`), and dynamic body acceleration (`odba_rms`), buzz duration (`ln(duration)`) shows no systematic effect on post-buzz pause duration (`ln(pausedur)`): **`b_cluster = -0.0201`** (`2/7` clusters positive, exact `2^7` `p_cluster = 0.9219`, `500`-shift `p_shift = 0.9042`, 95% cluster-bootstrap CI `[-0.4956, +0.4667]`). The null holds when restricting to deep buzzes (`depth_first >= 200 m`, `G1`: `+0.1093`, `p_cluster = 0.7500`), excluding long surface/inter-dive breaks (`pausedur <= 60.0 s`, `G2`: `+0.0113`, `p_cluster = 0.9375`), fitting bivariate OLS (`G3`: `-0.2800`, `p_cluster = 0.2969`), and pooling all-`BP` rows (`G4`: `+0.0006`, `p_cluster = 1.0000`).

## Observed results vs. guards

All rows are deduplicated on `(ind, sfromtot)` (keeping first), restricted to `Focal == TRUE`, `ExposureType == BP`, `label == BUZZ`, `duration > 0`, `pausedur > 0`, and (except `G4`) cut strictly before each tag's first `CAS`/`HPS`/`MPS` sonar row.

| Spec | Model & cohort | Clusters | Buzzes | `b_cluster` | `p_cluster` | `p_shift` | Pos clusters | 95% boot CI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`P1` (primary)** | Partial OLS (given depth, vspeed, pitch, ODBA), pre-exposure | 7 | 365 | `-0.0201` | `0.9219` | `0.9042` | `2/7` | `[-0.4956, +0.4667]` |
| **`G1` (deep >= 200 m)** | Partial OLS, pre-exposure, `depth_first >= 200 m` | 4 | 277 | `+0.1093` | `0.7500` | `0.5689` | `2/4` | `[-0.3646, +0.6251]` |
| **`G2` (pause <= 60 s)** | Partial OLS, pre-exposure, `pausedur <= 60.0 s` | 7 | 355 | `+0.0113` | `0.9375` | `0.9481` | `2/7` | `[-0.3810, +0.4442]` |
| **`G3` (bivariate)** | Bivariate `ln(pausedur) ~ ln(duration)`, pre-exposure | 7 | 365 | `-0.2800` | `0.2969` | `0.0399` | `2/7` | `[-0.7051, +0.1986]` |
| **`G4` (all-`BP`)** | Partial OLS, all deduplicated `BP` buzzes | 8 | 566 | `+0.0006` | `1.0000` | `0.9980` | `3/8` | `[-0.2576, +0.3583]` |

## Strongest limitation & next decisive test

- **Strongest limitation:** Only `7` pre-exposure day-clusters (`365` buzzes; `4` clusters at `>= 200 m`) meet the `>= 10` buzz threshold in `S299R`, producing wide cluster-level confidence intervals (`[-0.496, +0.467]`) that cannot exclude moderate effects (`|b| ~ 0.2`).
- **Next decisive test:** Pool a larger multi-region archive of annotated foraging buzzes with prey-capture kinematic markers (e.g., jerk spikes distinguishing capture success vs. aborted chases) to test whether post-buzz silence scales with capture outcome rather than raw buzz duration.

## Reproduction

```bash
python experiments/s299r-post-buzz-pause-vs-buzz-dur/score.py --self-test
python experiments/s299r-post-buzz-pause-vs-buzz-dur/score.py --data-dir /path/to/s299r --json-out t2981.json
python experiments/s299r-post-buzz-pause-vs-buzz-dur/check.py --data-dir /path/to/s299r --score-json t2981.json
```
