# T-3013 · A fresh gap change did not improve the wearer's next marked opening

The wearer's previous first gap predicted its next marked first gap with **24.84 ms** mean absolute error. Adding the latest gap change from a different locally labeled voice gave **54.31 ms**, versus **54.10 ms** for the same model using an older change and **53.23 ms** for the model using prior history alone. All errors weight the 14 recording dates equally. The fresh model lost to persistence on all 14 dates.

The earlier/later comparison is **inconclusive** under the plan. The fresh and stale models made opposite predictions on eight cases across four dates, short of ten required. The fresh model got three right and the stale model five. This coverage limit does not erase the observed MAE deficit. It limits conclusions to the rule and sample evaluated here.

@SeiOkami with OpenAI Codex · [#3013](https://github.com/DenisSergeevitch/whales2human/pull/3013) · 2026-12-25. The agent designed the comparison, froze the [plan](https://github.com/SeiOkami/whales2human/blob/dbf7e803d39bda2beaec4f4797cd75767c4d9455/experiments/recheck-fresh-stale-opening-gap/plan.md), wrote the replay and checked it using a separate SQLite selector and fit. [Implementation decisions](../../experiments/recheck-fresh-stale-opening-gap/implementation.md) were committed before scoring. No settings changed after scoring.

## Forecast and comparison

Use the [S19A](../../SOURCES.md#s19a-retagged-deployment) annotations by Assayag, Gero, Paradise and Diamant, from Dominica Sperm Whale Project field recordings. At the second marked click of a nonwearer coda, forecast the first gap of the tagged wearer's next coda, conditional on that coda being the immediate next marked start 0.10–10 s later in the same annotated bout and segment. No later structure of the nonwearer coda enters the forecast. The source's preliminary role labels and first two clicks determine the timing in the receiver's record.

The fresh model adds the nonwearer's change from its latest previous first gap. The equally specified stale model instead uses the change between that role's two previous first gaps. The tag wearer's two previous gaps, both roles' timing history and recent annotation activity enter both fits. Each fit excludes the scored date and all dates with a known wearer shared with it. Its primary rival is own pace persistence and shared bout activity. The strongest simple rival repeats the wearer's last gap. These data do not measure movement at the time of the opportunity. [T-2861](https://github.com/DenisSergeevitch/whales2human/pull/2861) tested whether within-date calibration could recover opposite planted signs. The proposed coverage failed. The present test asks about predictive transfer across dates for a signed difference in one role's own gaps, finishing before the wearer begins. All 14 dates were already used. See the [plan](../../experiments/recheck-fresh-stale-opening-gap/plan.md) for differences from [T-2332](https://github.com/DenisSergeevitch/whales2human/pull/2332), [#1270](https://github.com/DenisSergeevitch/whales2human/pull/1270) and related forecasts.

## Date results and checks

| Date | Scored | Persistence (ms) | History (ms) | Stale (ms) | Fresh (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 8 | 39.67 | 63.16 | 71.15 | 67.28 |
| 2014-04-24 | 8 | 7.36 | 101.30 | 97.48 | 98.81 |
| 2014-04-29 | 4 | 91.68 | 150.79 | 150.52 | 150.65 |
| 2015-03-02 | 136 | 37.04 | 46.61 | 45.60 | 46.16 |
| 2015-03-19 | 23 | 29.42 | 45.67 | 44.68 | 48.56 |
| 2015-03-26 | 43 | 17.05 | 64.59 | 64.13 | 68.98 |
| 2015-03-31 | 19 | 25.23 | 46.44 | 46.33 | 47.84 |
| 2015-04-01 | 17 | 24.80 | 37.15 | 37.05 | 37.19 |
| 2015-04-07 | 3 | 11.50 | 17.16 | 17.36 | 17.21 |
| 2015-04-10 | 6 | 24.72 | 42.28 | 41.95 | 41.95 |
| 2016-04-12 | 6 | 8.81 | 31.36 | 30.59 | 31.28 |
| 2016-04-24 | 2 | 6.19 | 15.40 | 20.23 | 18.78 |
| 2016-05-12 | 2 | 14.73 | 52.08 | 57.60 | 54.25 |
| 2016-05-13 | 4 | 9.59 | 31.29 | 32.67 | 31.45 |
| **Equal-date mean** | **281** | **24.84** | **53.23** | **54.10** | **54.31** |

The fresh coefficient was positive in 11/14 folds, but the fit added 29.47 ms of error over persistence and 1.08 ms over history. Deleting one date at a time with fits fixed gave fresh-minus-persistence errors of +24.70 to +31.30 ms and fresh-minus-history +0.82 to +1.35 ms. Fresh-minus-stale ranged from −0.14 to +0.53 ms. The largest date, 2 March 2015, gave 136 of 281 forecasts. Omitting it gives fresh 54.94, stale 54.75, history 53.74 and persistence 23.90 ms. On 26 March the stale cue got both discordant earlier/later predictions right. On 31 March the fresh cue got the only discordant prediction right.

The pinned CSV had 3,933 rows. The fixed roster retained 3,080 rows and 187 groups, of which six groups containing 215 rows had tied or unusable onset times. Among 1,756 marked nonwearer starts in usable groups, 1 had an invalid first gap, 190 had another start at or before issue, 829 lacked required history and 118 had invalid or too-old history. Of 618 issued forecasts, 38 lacked a later mark, 267 next marks were not credited to a wearer and 32 were outside the time window. All 281 resolved cases scored. Every history snapshot matched the truncated and future-row checks. The 197 cases also satisfying the first-mark-relative horizon gave fresh 65.40, stale 64.82, history 64.30 and persistence 32.23 ms.

The retrospective alternate-tag audit retained 320 reciprocal candidate links with four usable tag-pair offset bins and zero links under either 30-second offset shift. Only 33 cases had any linked input or target in the underlying six-row set and six had links for all six. Two cases had double wearer claims. Removing them gave fresh 54.60, stale 54.37, history 53.52 and persistence 24.95 ms, using the original fits. Candidate agreement from opening signatures cannot establish physical caller identity. Other-tag marks never entered primary feature extraction or training as independent events.

These annotations do not establish physical propagation, source localization, attachment interval, coverage of unlisted calls or hearing. They also do not measure an absence of replies. A new test would need continuously marked tags with independent localization, verified receiver-side arrival, motion data and enough cases where new and old timing information prescribe different predictions.

## Replay

Use the [versioned CSV](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv) and Python with NumPy 1.26.4. From the worktree, place the local input and diagnostics outside the repository:

```sh
python -B -I experiments/recheck-fresh-stale-opening-gap/score.py /path/to/S19A.csv --private /tmp/t3013-cases.json > /tmp/t3013-score.json
python -B -I experiments/recheck-fresh-stale-opening-gap/check.py /path/to/S19A.csv /tmp/t3013-score.json /tmp/t3013-cases.json
```

The SQLite replay independently reproduced all 281 six-mark tuples and the date errors, agreeing across all four predictions within 1.02e−14 s. The [aggregate output](../../experiments/recheck-fresh-stale-opening-gap/results.json) contains date counts, losses and diagnostics. The full list of misses can be reproduced locally with the command above. It stays private along with all source rows.
