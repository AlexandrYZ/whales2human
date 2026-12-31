# Can the nearer outside area predict a Pacific coda form's tempo?

T-1298 · @SeiOkami with OpenAI Codex · 2026-12-31 · [#5288](https://github.com/DenisSergeevitch/whales2human/pull/5288) · [Frozen plan](../../experiments/recheck-pacific-outside-tempo/plan.md)

The farther same-clan donor gave smaller tempo errors than the nearer other-clan donor on the matched archive panel. Both donors came from outside the target's named area. Across **34 comparisons on 27 dates**, errors were **0.130558** for the same-clan donor, **0.284199** for the nearer donor and **0.174504** for their midpoint, in absolute log seconds. The paired gain of 0.153641 for the farther same-clan donor passed the plan's cutoff and omissions.

[#1719](pacific-clan-area-tempo.md) compared the same-clan library elsewhere with other clans inside the target's named area. Here each donor pair is from the same earlier year and within 30 days of each other. Both donors contain the target's exact archived form at its click count, have comparable call counts and satisfy the overlap exclusions. The nearer donor is at least 50 km and 10% closer by the recorded positions. The quoted errors weight donor years within a cell, cells within a date, dates within a target year and then target years equally.

| Comparison | Strata | Dates | Nearer other clan | Farther same clan | Midpoint |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primary | 34 | 27 | 0.284199 | 0.130558 | 0.174504 |
| Omit donor year 2000 | 9 | 8 | 0.174958 | 0.099233 | 0.128689 |
| Retain exact repeats | 34 | 27 | 0.284199 | 0.130558 | 0.174504 |
| Require the absolute nearest same-clan donor within each donor year | 14 | 13 | 0.237388 | 0.169643 | 0.172972 |

The conditional target-year bootstrap interval for the primary same-clan gain was **[0.066301, 0.238394]**. Donor year 2000 supplied 25 comparisons. After omitting it the gain was **0.075725** across five target years. Omitting Galápagos targets gave a gain of 0.183690 on 13 dates in eight years. All planned omissions preserved the direction. The stricter nearest-same-clan comparison fell below the coverage floor, with an interval from −0.043897 to 0.153577 for the same-clan gain.

The geographical forecast had smaller error on 10 of 34 comparisons and on five of 27 date means. The date-level reversals were 19 February 2013 and 11, 14, 16 and 17 May 2014. On 17 May 2014 the errors were 0.033244 for the nearer donor and 0.629082 for the same-clan donor. There were no tied strata.

The [S02](../../SOURCES.md#s02-pacific-codas) v2 archive contains 24,237 codas. Screening excluded 37 invalid or conflicting dates, 2,602 rows from the 21 coarse-measurement dates, 1,392 rows with unusable labels and 48 exact repeated vectors. Position, click count and gap validation excluded no further rows. The 20,158 retained codas formed 1,357 singleton cells and 2,002 cells with two or more codas. Of those 2,002, 1,968 had no eligible crossed pair. The scored cells span six exact forms, eight target areas, ten target years and four donor years.

Hersh, Gero, Rendell, Cantor, Weilgart and the Pacific field and archive teams supplied the data. Donors can be reused across targets, so the bootstrap interval is conditional on the chosen historical libraries. Outside donor regions and recording practices can differ, and clan and form labels can depend on the same repertoire used to measure tempo. The result applies to reused catalogue records with adequate overlap. A rare-form screen found only one eligible stratum with a form on at most 20 historical dates. The next test needs independently assigned clan and form labels and more matched recordings from multiple donor campaigns.

## Replay

Save the [pinned S02 v2 CSV](https://osf.io/download/9hwmj/?version=2) off-tree. Run these standard library commands from the worktree. Both programs verify the source digest. The audit is private because it contains source row locators and measured distances.

```sh
python -I -B experiments/recheck-pacific-outside-tempo/score.py --planted
python -I -B experiments/recheck-pacific-outside-tempo/score.py ../private/pacific_coda_data.csv --audit ../private/pacific-outside-tempo.json
python -I -B experiments/recheck-pacific-outside-tempo/check.py ../private/pacific_coda_data.csv ../private/pacific-outside-tempo.json
```

The [independent checker](../../experiments/recheck-pacific-outside-tempo/check.py) used a positional CSV reader, spherical chord distances and direct stratum weights. It matched all 34 primary comparisons, the two sensitivity panels and all omission errors. Expect `verdict=FAR_SAME_CLAN` for the primary panel and `INDEPENDENT_CHECK_PASS primary: 34 strata and all reported omissions`.
