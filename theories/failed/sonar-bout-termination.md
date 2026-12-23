# T-1945 · Does a marked sonar onset forecast a tagged whale ending its active feeding bout?

**Inconclusive under the frozen coverage rule.** In the already examined 2019 Norwegian S160W records, only three active-at-onset sonar sessions found a same-tag control pause matched on recent buzz count, the immediately previous state and time of day. Their mean experiment-weighted risk difference was **−0.148** (one-sided exact group sign-flip `p = 1.000`; experiment bootstrap 95% lower limit −0.444). These three sessions came from only three of the nine experiment groups, below the six-group floor. This does not show that sonar prevents a break; the planned test could not distinguish an event effect from the whale's own bout history.

The plan was committed before this score in [T-1945/#1945](https://github.com/DenisSergeevitch/whales2human/pull/1945): [public plan revision](https://github.com/DenisSergeevitch/whales2human/blob/030f8bb1c1b6996db85eb825f0d8ced3ea0371c8/experiments/sonar-bout-termination/plan.md). It reuses only S160W `SON` sessions previously scored in [T-478/#478](sonar-rate.md), not new or reserved sessions. This is exploratory, with no independent holdout.

## Fixed comparison

The prediction was made at the first marked sonar minute. Among sessions with at least one buzz-present minute in the preceding five complete minutes, the outcome was a five-minute run of observed buzz-free minutes beginning in the next ten minutes. A gap or missing annotation was never counted as silence. The strongest alternative was the tag's own pause tendency. Each event was compared with same-tag, pre-exposure baseline moments having the same exact count of buzz-present minutes in the previous five, the same preceding-row state, and a time of day within one hour. Experiment, rather than tag or minute, was the inference group because tagged whales shared sessions.

The S160W table's pinned digest was verified. The installed `rdata` 1.0.0 parser returned the POSIXct source column as epoch seconds: 1567067631.2 and 1567067691.2 round to the same integer seconds used by the earlier T-478 parser and are 60 seconds apart. The plan's initial `fitBool_exposures` baseline-label mistake produced no episodes or scores and was corrected before outcome scoring. A later scorer guard mistakenly required the 14-minute observation window after the whole exposure episode; the independent recount caught it. That first score is withdrawn. The corrected onset-relative scorer and independently written recount agree.

| Experiment | Matched sessions | Event breaks | Control breaks / controls | Mean risk difference |
| --- | ---: | ---: | ---: | ---: |
| 241 | 1 | 1 | 4 / 4 | 0.000 |
| 244–245 | 1 | 0 | 4 / 9 | −0.444 |
| 255 | 1 | 0 | 0 / 1 | 0.000 |

Thirteen of the 26 previously scored sessions met the active-state and follow-up criteria; ten of those had no baseline pause meeting every matching rule. The 13 eligible sessions had three breaks. Only three matched sessions were scorable. The frozen pass rule needed six groups and a mean risk difference of at least 0.20; neither was met. Leave-one-group-out means ranged from −0.222 to 0.000. The comparison is too sparse to tell whether the mark adds anything beyond own history.

## Reproduce

The scorer reports all 13 eligible episodes, the matched controls and group summaries. The second implementation reconstructs them independently from source rows.

```sh
python -I experiments/sonar-bout-termination/score.py "$D/S160W/Supplementary_data.Rdata"
python -I experiments/sonar-bout-termination/check.py "$D/S160W/Supplementary_data.Rdata"
```

These are derived outcomes and episode locators only; no source rows are redistributed. The article is CC BY 4.0; the ledger identifies no separate license for the study repository. Next, use continuous same-tag records with matched baseline pauses and enough active event onsets in at least six independent experiments. Do not treat more sessions from these same nine experiments as replication.
