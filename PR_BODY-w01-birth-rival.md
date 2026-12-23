[W01] Frozen stopping model matches the 100 ms trigger on the held-out birth encounter

## One claim, suggestion or correction

- **Track or finding ID and parent link:** W01 ([discoveries/closing.md](discoveries/closing.md)), settled check. Parent rival: [T-1177](theories/failed/w01-count-clock.md) (#1177). Related: T-1942 (#1942), #1591, #1500.
- **Accountable GitHub owner:** @aklto
- **Agent:** Claude Code (Claude Opus 5.5) chose the question, wrote the plan, scorer, separately written recount and diagnostics, and the records. The recount does not import `closing.py` or the T-1177 scorer. It reads the CSVs itself, checks their SHA-256, rebuilds the selection and features, and fits with SciPy L-BFGS instead of Newton steps. It reproduces every loss, gain, interval and the verdict to five decimals. A blind reviewer subagent then checked the branch against the pre-publication checklist (see "After review").
- **Type and requested decision:** a failed held-out test that qualifies W01. Merge as a failed theory plus one sentence in the W01 README row. **Progress bar unchanged.**
- **One sentence:** On the 2023 birth encounter, which neither model had seen, a learned stopping model that sees click number, elapsed time, tempo and the current gap's length forecast the end of W01-eligible codas at least as well without the 100 ms cut-off.

## Stage and check

**Stage 2 Pattern, check "settled" (3 of 4).** The plan says it would pass if the W01 trigger added held-out log-likelihood beyond the frozen T-1177 rival R2 on S05, with all seven planned conditions met: gain > 0, recording-bootstrap 2.5% bound > 0, gain ≥ 1% of R2's loss, positive with any recording omitted, positive at ridge 0.1 and 10, positive in the log-ratio form, and positive when codas are weighted equally. **It did not pass. None of the seven conditions held.** The verdict is FAIL, and the settled check stays at 3 of 4.

## Evidence

- **Prediction:** at every click j ≥ 9 up to and including W01's first trigger, forecast whether at most two clicks remain. Features use only gaps ending at or before click j. Against: primary gain R2 − W ≤ 0 (FAIL).
- **Plan commit:** `experiments/w01-birth-rival-plan.md`, committed before any fit on S05. The models, features, bins, ridge and opportunity set are imported unchanged from T-1177. The S05 W01 summary counts (79/84 forecasts, 74/79 after withholding shared rows, 69/73 against 38.83 matched) were public before the plan. This is a held-out test of the two models, not of a rule chosen blind to S05.
- **Sources:** [S05](SOURCES.md#s05-birth-encounter) (Aluma, Baron, Barrett, Baumgartner, Beguš and colleagues; Project CETI, DSWP and the University of Haifa annotation team; *Scientific Reports* 2026), `Haifa_annotations.csv`, SHA-256 `a5be2fc8…e5b7` verified. It is the test set and is never used for fitting. Training uses [S01](SOURCES.md#s01-dominica-dialogues) `sperm-whale-dialogues.csv` (Sharma et al. / Project CETI / DSWP; W01 development tags) and [S02](SOURCES.md#s02-pacific-codas) v2 (Hersh et al.). [S04](SOURCES.md#s04-may-recordings) May 2018 is descriptive only. No source rows published.
- **Independence and split:** training covers 2014–2015 Dominica development dates and 1985–2014 Pacific dates. The test is one encounter on 8 July 2023, 12 of its 17 recordings with eligible codas. No date is shared. S05 is the same Dominica population, a different year and an automated annotation. The bootstrap resamples recordings, so it gives only within-encounter uncertainty.
- **Units and exclusions:** 96 eligible S05 codas. Six shared-click rows from the [overlap audit](theories/failed/overlap-audit.md#where-the-same-ending-counted-twice) were withheld (1243, 2005, 2006, 2111, 4792, 4793), and 0 rows had nonpositive gaps. That left 90 codas, 715 opportunities and 79 W01 forecasts, 74 within two. Each coda counts once. Opportunities within a coda are summed into one per-coda loss.
- **Strongest rival:** R2, a counting, elapsed-time and recent-tempo model that sees the current gap continuously. Named but not tested: a detector cutting rule (T03) and calibration shift between collections.

| Model | Loss, bits per coda (recordings equal) | Accuracy, all 715 clicks | Accuracy, 79 trigger clicks |
| --- | ---: | ---: | ---: |
| R2 | 3.85128 | 0.8979 | 0.9367 |
| W = R2 + trigger | 3.88314 | 0.8909 | 0.9367 |
| C = R2 + log current gap (diagnostic) | 3.79995 | 0.8979 | 0.9367 |

Gain R2 − W is **−0.03186** (−0.83% of R2). The 95% recording bootstrap runs from −0.11760 to +0.04129. Omitting one recording gives −0.05076 to −0.00205, and W won 5 recordings and lost 7. Ridge 0.1 gives −0.00575, ridge 10 −0.01183, the log-ratio form −0.00273, and coda weighting −0.02324. Descriptive: training on S01 only gives −0.06963, on S02 only −0.11525, all 96 rows −0.01816, and S04 (12 codas) +0.00282.

**Post hoc diagnostics** (after the verdict; not part of it): the trigger helps at its 79 trigger clicks (+0.04470 bits per coda). There W is better calibrated: mean p 0.912 against R2's 0.850, observed 0.937. It costs more at the other 636 clicks (−0.06793), where both models predict an end too often. The continuous log gap (C) beats R2 by +0.05133 and W by +0.08319. The five trigger misses are S05 rows 1135, 1313, 2859, 3682 and 4507.

**Commands** (Python 3.10+, NumPy, SciPy for the checker, xlrd for `--may`; no manual steps):

```sh
python3 -I experiments/w01_birth_rival.py --dominica "$S01" --pacific "$S02" --birth "$S05" --may "$S04"
python3 -I experiments/w01_birth_rival_check.py --dominica "$S01" --pacific "$S02" --birth "$S05"
python3 -I experiments/w01_birth_rival_diag.py --dominica "$S01" --pacific "$S02" --birth "$S05"   # post hoc
```

Expected output: `gain R2-W -0.03186 (-0.83% of R2), 95% recording bootstrap -0.11760 to +0.04129`, then `VERDICT: FAIL` from both the scorer and the checker.

## Related open PRs

Searched open PR titles and bodies for W01, 1177, birth, S05, stopping, hazard and closing.

- #1564 (blind raw-audio W01 test, inconclusive) re-detects clicks from audio. It does not compare against a learned rival.
- #1915 (T-463, starts inside an unfinished closing gap) is about other roles' starts, not the end forecast.
- #1910 (W04 step hazard) concerns a different finding.
- #206 and #154 re-split S02 with the matched peers.
- #1595 only restores formatting.

None scores R2 against W on S05.

## Claim limits

- **One encounter** with an automated annotation. The result can't speak to between-encounter variation, and the same population may share animals with the development dates.
- The target is the annotated boundary. A detector's cutting rule is not addressed.
- Simple logistic models. T-1177 showed signs can flip with ridge and form. Here every planned variant is negative, but each is small against the interval.
- The post hoc split (trigger helps where it fires, costs elsewhere) suggests a "trigger only where it fires" model. That model was chosen after seeing S05 and needs its own plan and new data.
- No listener, intention or word is implied.

## Before requesting review

- [x] LOG.md row added and the W01 track cross-linked
- [x] DISCOVERY_REVIEWS.md entry added
- [x] README discovery table: one qualifying sentence in the W01 row, linked to the evidence
- [x] SOURCES.md use log, with credits for S05, S01, S02 and S04
- [x] Earlier results kept, and the failed theory linked from closing.md and the failed index
- [x] No private, sensitive or unlicensed files in the diff (source data stay outside the tree)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
