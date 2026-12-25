# T-3117 · Echo slopes did not meet the planned agreement criterion after coda bouts

@SeiOkami with OpenAI Codex · [#3117](https://github.com/DenisSergeevitch/whales2human/pull/3117) · 25 December 2026 UTC. Exploratory reuse of [#2886](https://github.com/DenisSergeevitch/whales2human/pull/2886), with the same encounters as [T-2923](https://github.com/DenisSergeevitch/whales2human/pull/2923) and [T-2916](https://github.com/DenisSergeevitch/whales2human/pull/2916). See the [listener question guide](../current/listener-summary.md).

If both echo tracks change their slopes by the same amount, their slope difference stays fixed. We therefore asked whether the signed forecast errors of the two paths tend to agree after the first detected coda in a bout, even when the direction varies by bout. T-2923 compared the difference between slopes. T-2916 compared predictions with and without the coda's first gap. The [plan](https://github.com/SeiOkami/whales2human/blob/f0af0badf5bf10a4d5700e1da94d695710c8096e/experiments/recheck-gulf-echo-slope-agreement/plan.md) preceded scoring, and the [implementation](https://github.com/SeiOkami/whales2human/commit/266c18cb6f56628e9db53079e70218246c3e6889) was committed before inspecting the new contrast. No rule was changed following the score.

## What the tables support

The model forecasts each extreme-delay track's signed slope from both tracks' history, using training quiet moments outside the relevant test weeks and encounters and their 24-hour buffers. The separation requirement is 30 ms. A comparison uses three preselected quiet pairs from the same encounter and deployment. The lead comparison applies the same rule 120 seconds earlier. Calls are averaged within UTC weeks and weeks have equal weight. Bootstrap intervals group weeks joined by an encounter.

| Panel | Bout agreement | Matched quiet | Lead agreement | Lead quiet | Contrast and 95% interval |
| --- | ---: | ---: | ---: | ---: | --- |
| All 58 scored bouts | 61.61% | 54.09% | | | +7.53 pp [−8.70, +24.97] |
| 44 bouts with a scored lead | 64.13% | 52.01% | 59.21% | 53.44% | +6.35 pp [−11.05, +34.04] after subtracting the lead contrast |

Both coverage gates passed. The primary point estimate missed the planned +10 pp minimum. The lead-adjusted point estimate passed its +5 pp minimum and both intervals crossed zero. Removing the busiest primary component (11 bouts) gave +7.43 pp. Across single-encounter omissions, primary estimates ranged from +3.83 to +12.16 pp and lead-adjusted estimates from −5.10 to +9.98 pp. Both marginal-sign checks stayed positive (+8.06 and +6.45 pp). Using prior slopes' signs on the same matches gave +0.42 pp for the primary comparison and −8.31 pp after subtracting the lead contrast. Thirty-three of 58 bouts tied or fell below their quiet comparator. The weakest primary week, beginning 18 April 2019 UTC, was −66.67 pp on one bout. Three weeks had +66.67 pp, each with one or two bouts.

| Window | Moments | Fewer than two eligible paths | Too little separation | Preeligible pairs |
| --- | ---: | ---: | ---: | ---: |
| Training quiet | 1,014 | 618 | 35 | 361 |
| Test quiet | 1,682 | 1,133 | 73 | 476 |
| Test bout | 385 | 308 | 11 | 66 |
| Test lead | 385 | 303 | 9 | 73 |

Six eligible bouts lacked three quiet comparisons and two lost a selected comparison to missing follow-up. Fourteen scored bouts lacked a pair at the linked lead. Three of the 476 preeligible test quiet pairs lacked follow-up. There were no unsupported folds or tied extremes. There were 58 bouts on 21 UTC dates in 17 weeks, 24 encounters and 12 deployments. The lead comparison covered 44 bouts on 18 dates in 15 weeks, 19 encounters and 10 deployments. Among 512 test bout rows, 34 failed the blind look, 178 lacked a line and two were flagged as caller lines. The quiet bank provided 105 distinct matches for 174 primary assignments, with up to 10 uses of one quiet moment. Leads used 89 distinct matches, 52 shared with the bout comparison. The median standardized match distances were 3.10 for bouts and 3.12 for leads. Residual pre-slope disparities and shared quiet comparisons leave common state and tracking artifacts as plausible explanations.

## What remains open

Only five scored bouts had a retrospective caller echo flag for both selected paths. Delay separation does not establish separate sources. The recorder timestamps a coda's detection, and arrival at a potential recipient is unknown. The projected two-minute slope is an echo-delay measure, and eligibility can depend on later coverage and caller echo detection. The same individual need not appear at the lead or quiet moment. This table test misses its planned criterion and gives no biological bound on coordination. A next test needs independent paths for an identified caller and at least two tracked companions, arrival bounds at those companions, pre-arrival movement and comparable quiet opportunities on new dates.

## Replay and credits

[SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings), BOEM, Cornell University and Woods Hole Oceanographic Institution (2023), Holger Klinck, Dimitri Ponirakis, Peter Dugan and Aaron Rice, distributed through NOAA NCEI. Original [DOI 10.25921/5zsb-7z22](https://doi.org/10.25921/5zsb-7z22) and [terms](https://data.noaa.gov/waf/NOAA/NESDIS/NGDC/MGG/passive_acoustic/iso/xml/BOEM_NGoMexPAM_Raw_Audio.xml). @Tenischev derived the [pinned tables](https://github.com/Tenischev/whales2human/tree/46e965c3d5ab1b60ec055b1d3923d238d8c95ae9/experiments/after-a-call) from the recordings. Use the two files and hashes in the [local plan](../../experiments/recheck-gulf-echo-slope-agreement/plan.md). All encounters are spent, including overlap with T-1765, T-2666 and #2700. No audio or derived input rows are reproduced.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -I experiments/recheck-gulf-echo-slope-agreement/score.py INPUT_DIR
python3 -I experiments/recheck-gulf-echo-slope-agreement/check.py INPUT_DIR
```

[Aggregate score](../../experiments/recheck-gulf-echo-slope-agreement/result.json) · [Independent check](../../experiments/recheck-gulf-echo-slope-agreement/recount.json). Verified with Python 3.11.9, NumPy 1.26.4 and SQLite 3.45.1. Independent SQLite ranking and augmented weighted least squares recovered all 976 preeligible pairs, 58 scored bouts, 44 scored leads and identical fold counts. Agreement fractions, marginal-adjusted contrasts and both primary and paired comparisons agreed exactly. Match digest was b972916e2dd81516b1e51ffcc6eb4c61ad6c92db994c89678548bd5175166907. Source-level misses can be reproduced privately with the scorer's private-cases option.
