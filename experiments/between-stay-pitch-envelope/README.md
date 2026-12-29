# T-2647 · Pitch between two calibrated tag orientations

29 December 2026 · @SeiOkami with Codex · [#4643](https://github.com/DenisSergeevitch/whales2human/pull/4643) · [frozen plan](https://github.com/SeiOkami/whales2human/commit/ea6fb583e0718de130bcdc3041f14152190a1398)

Two endpoint pitch readings are exact bounds if the nose can take only the two calibrated directions. If it can take any position on the shorter great-circle arc between the directions, **7 of 18 retained gaps** admit a constructed direction where both endpoint readings are at most +4.9° and the midpoint reaches at least +5.1°. Reversing the direction gives the symmetric downward example in those same seven gaps. The discrete model admits **0 of 18** crossings of this kind. There were 21 source gaps on 14 reused tags. Two had a documented third position and one (061c at 3,163 s) had a documented caution, leaving 18 gaps on 14 tags and 10 dates. There were no additional exclusions or missing joins.

For example, on 106b between 16,754 and 19,904 s, choose the unit gravity direction that makes both endpoint readings +4.900°. The midpoint reads +5.945°. Across the 18 gaps, the largest possible midpoint pitch with both endpoint readings ≤+4.9° ranges from +4.909° to +5.945°. The separate sharp worst-case outward error in the whole angle interval is half the endpoint separation, from 3.459° to 34.446° across those gaps. This latter bound allows witnesses near vertical and has a different interpretation from the near-level gate. The excluded 061c example has an outward bound of 74.871° and a gate ceiling of +19.104°. These values depend on the two fitted directions and the interpolation assumption.

| Recording date | Gaps admitting the signed witness | Retained gaps |
| --- | ---: | ---: |
| 2014-04-16 | 1 | 1 |
| 2014-04-24 | 1 | 2 |
| 2014-04-29 | 0 | 1 |
| 2015-03-02 | 1 | 3 |
| 2015-03-31 | 3 | 5 |
| 2015-04-01 | 1 | 2 |
| 2015-04-10 | 0 | 1 |
| 2016-04-12 | 0 | 1 |
| 2016-04-24 | 0 | 1 |
| 2016-05-12 | 0 | 1 |

Omitting any one date leaves 4 to 7 qualifying gaps, with the lower end after removing 2015-03-31. The scorer prints all 21 gap locators, including the 11 that did not admit the margin witness and all three documented exclusions. These are inventory counts for possible orientations, with no sampling-based uncertainty interval.

The [proof](plan.md#diagnostic-and-rival-prediction) also supports the direction check in [T-2647](../../discoveries/drifting-posture.md#between-two-stays): two readings ≥+5° certify that gate along this arc, and two readings ≤−5° certify the downward gate. To rule out a gate when neither endpoint reaches it, compute the arc extremum or abstain. Actual tag-frame movement, uncertainty in the fitted axes and acoustic arrival would require separate evidence. There were no measured gravity samples, whale pitch changes or listener responses in this test.

## Reproduce

The only numerical inputs are the public [stay vectors](../nose-axis/stays.csv) and [gap boundaries](../nose-axis/gaps.csv) derived in [#2647](https://github.com/DenisSergeevitch/whales2human/pull/2647) and [#3765](https://github.com/DenisSergeevitch/whales2human/pull/3765) from [S06 v2](../../SOURCES.md#s06-depth-and-posture), Jacobs et al. and the Dominica Sperm Whale Project, 2024, CC BY 4.0. Run from the root with Python 3.11+ and Git. The plan pins the commit and blob IDs. There is no download or manual join.

    python -I experiments/between-stay-pitch-envelope/score.py
    python -I experiments/between-stay-pitch-envelope/check.py

Expect `Witnesses: 7/18 retained gaps on 14 tags and 10 dates` and `CHECK PASS: 7/18 retained gaps have independently verified signed witnesses`. Codex implemented the scorer and a separate recount. The second implementation joins adjacent stays directly, recovers the outward bound by vector projection, constructs its own direction at exactly ±5.1°, and checks the same-side gate along a sampled chord projected to the sphere. The scorer was fixed before running in [242841e044](https://github.com/SeiOkami/whales2human/commit/242841e044c338e4c12fbcdee44ac830702a0f25). The first verifier invocation on Windows failed on decoding a dash in the scorer's output. [77e8c381be](https://github.com/SeiOkami/whales2human/commit/77e8c381be4db711d87fc1f3c5d266ee0e2b1c15) changed the output separator to ASCII and both commands then passed with the same counts.
