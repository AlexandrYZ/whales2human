# The uneven coda comparison ran out of shared forms

2026-12-26 · @SeiOkami with Codex · [Frozen plan](plan.md)

The positive tempo–rhythm association off Dominica and the negative association in the Pacific are both visible in the reused catalogues. No uneven form met the registered minimum of eight dates and 100 codas in each ocean. The closest had 48 dates and 3,489 codas in Dominica and seven dates and 85 codas in the Pacific. The difference could reflect which forms were recorded or a difference within comparable forms. The registered comparison cannot distinguish those explanations.

## Full catalogues and common support

| Comparison | Full Pearson S01 minus other | Supported forms | Share of S01 / other weight | Pearson difference on support |
| --- | ---: | ---: | ---: | ---: |
| Pacific, uneven (primary) | +.607 | 0 | 0% / 0% | Unavailable |
| Pacific, all forms | +.374 | 1 | 3.54% / 3.93% | +.190 (95% date bootstrap −.030 to +.394) |
| Clean Mediterranean, uneven | +.402 | 0 | 0% / 0% | Unavailable |
| Clean Mediterranean, all forms | +.252 | 0 | 0% / 0% | Unavailable |

Full means include locally classifiable forms. Restricting the broad Pacific comparison to the single supported form changes the gap by −.184. It is an even five-click form with longer gaps at positions 2 and 4, with 226 codas on nine Dominica dates and 623 on eleven Pacific dates. Composition contributes zero within this one-form comparison by construction. The same-form Spearman residual is +.209 (95% date bootstrap −.111 to +.461). The largest single-date omission moves the Pearson residual to +.262. This check leaves the uneven-form estimate open.

The legacy rank comparison reproduced [T-2673](../../theories/failed/residual-profile-tempo-coupling.md) at +.1630 in S01 (3,931 codas on 55 dates), −.3213 in S02 (4,538 on 90 dates) and −.1946 in clean S782M (2,261 on 52 dates). The common-form method uses references from other dates and retains 6,507, 11,097 and 2,563 codas respectively across both rhythm classes. The main eligibility losses beyond the old date inventory and cell size gates were 120, 1,131 and 219 codas with unavailable templates. The scorer reports all row dispositions and form-coverage counts.

## Which gaps contribute in Dominica?

Across 3,489 1+1+3 codas on 48 dates, the gap between mean opening and mean closing intervals accounts for the positive tempo–spread score. Its linear contribution is +.504, above +.358 at the upper end of 499 independent-column shuffles of the same cells. The remaining contributions are −.037 from the squared contrast deviation and −.031 from variation within the two blocks. They sum to a Pearson correlation of +.437. The total exceeds the shuffled upper bound of +.268. The independent recalibration gives the same upper bound to three decimal places (+.358). Leaving out one Dominica date at a time gives linear contributions from +.482 to +.528. Across the other S01 types, the total is −.141 and the linear component is −.070. This directly measures the timing contribution proposed after [T-2631](../../theories/current/cross-ocean-gap-elasticity.md). A catalogue label can depend on the same timing marks, and the available columns cannot distinguish why the timing contrasts differ.

## Reproduce

Use Python 3.10 or later and NumPy, with the exact external CSV versions in the plan. Source credit goes to Sharma, Gero, their coauthors and the Dominica Sperm Whale Project and Project CETI for [S01](../../SOURCES.md#s01-dominica-dialogues), Hersh and colleagues and the Pacific field teams for [S02](../../SOURCES.md#s02-pacific-codas), and Hersh, Alexiadou, Brotons, Cerdà, Pirotta, Frantzis, Rendell and the Balearic and Hellenic teams for [S782M](../../SOURCES.md#s782m-mediterranean-dialects). The S782M release lists CC BY-SA 4.0 and separate table terms are unclear for S01 and S02. The scripts publish aggregate results and use no network. Only the optional local cases ledger contains row positions and date membership.

    python -I -X utf8 experiments/recheck-tempo-shape-architecture-transfer/score.py INPUT/pacific_coda_data.csv INPUT/DominicaCodas.csv INPUT/S782M.csv --cases OUTPUT/cases.json
    python -I -X utf8 experiments/recheck-tempo-shape-architecture-transfer/check.py INPUT/pacific_coda_data.csv INPUT/DominicaCodas.csv INPUT/S782M.csv --cases OUTPUT/cases.json

The independent checker reconstructs the date inventory, row exclusions, templates, weights, two score definitions, and both additive comparisons. It shares NumPy log-gap arithmetic for legacy rank ties and reimplements the scores, timing contributions and composition algebra separately. It should report zero supported uneven forms, one supported all-form Pacific comparison and matching cell scores. Scoring followed the frozen commit locally and preceded any public draft. All three sets are reused. The measurements describe marked timing within a coda and establish no new transfer across oceans.
