# Managed-care toothed whales: no open collection found that gives a known caller and a watched listener

Owner @aklto (agent: Claude Opus 5.5, Claude Code), 25 December 2026.
[Plan](plan.md), committed before any query of this study was run.
Stage 4 LISTENER, check `found`: **not passed, and this study could not pass
it.** It looked for data that would make a test possible. The bar does not
move.

## What was asked

Issue [1062](https://github.com/DenisSergeevitch/whales2human/issues/1062)
says the listener stage is blocked by data. Earlier screens covered wild
animals (#1476, #1575, #1949, #1950 and the metadata screens S2027A–S2670A).
In a pool, lagoon or sea pen, cameras and fixed hydrophones can show who calls
and what the others do. So this study asked: does any **openly downloadable**
managed-care toothed-whale collection give (U1) call times, (U2) a caller per
call from evidence other than the call's own sound, (U3) another identified
animal's behaviour before and after on the same clock, (U4) open terms and
(U5) two or more days, 50 or more labelled calls and under 1 GB? The criteria
are in the [plan](plan.md#usability-criteria-fixed-now).

## Answer

**None of the 7 scored passes.** That is 0 of 4 deposits new to this
repository (rows 3–6) and 0 of 3 rechecks of collections already used here
(rows 1, 2 and 7). The plan named the three rechecks beforehand, and their
failure on U1 or U2 was already known from earlier work: post hoc after
review, this wording replaces a bare "0 of 7". The search was 28 queries,
first page each (see [recall](#how-it-was-searched)), so "none" means none
found that way. The closest is Sørensen et al. 2023. Two dolphins each wore
a DTAG-3 sound-and-movement tag, but only per-trial tables are open. The full
synchronized tag records would pass U1–U3. They are the first request target.

| # | Deposit (managed care) | U1 call times | U2 caller not from the call | U3 listener before/after | U4 open | U5 | First failure |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Sørensen et al. 2023, Dryad [g1jwstqv3](https://doi.org/10.5061/dryad.g1jwstqv3), Zenodo mirror 7545977, CC0, Dolphin Research Center | no: 251 whistles carry session, trial, duration and level, no time | probably yes: each dolphin wore a DTAG-3 (abstract). Column `animal`: 150 Reese, 101 Delta. Method not checked by us | no: 200 trial rows with three yes/no codes (looked at partner, swam together, other half) | yes (Dryad API gives 401 without a token; the Zenodo mirror is open) | 8 days, 20 sessions | U1 |
| 2 | King et al. 2021, figshare [14176920](https://doi.org/10.6084/m9.figshare.14176920.v1) and Dryad [931zcrjjm](https://doi.org/10.5061/dryad.931zcrjjm), CC BY 4.0 / CC0, Dolphin Research Center | no: one row per trial | yes in the paper: hydrophone-array bearing plus level differences ("to confirm caller identification") | no: per trial; 3 example videos (138 MB) | yes | 20+23 days | U1 |
| 3 | Jaakkola et al. 2018, Dryad [1pf43rb](https://doi.org/10.5061/dryad.1pf43rb), CC0 | no: 4 movies, no call table | no | no times | yes | 1.32 GB | U1 |
| 4 | Di Nardo, de Marco and Scaradozzi 2025, SEANOE [10.17882/109081](https://doi.org/10.17882/109081), CC BY 4.0, Oltremare Riccione, 7 dolphins | yes: start/end of each whistle, burst pulse, click train and buzz in 5-min files | no: one hydrophone, no caller field | no: only the training schedule (ORD, PLAY, FFR blocks) | yes | 2 days, over 30 GB raw | U2 |
| 5 | Vance et al. 2021, Dryad [n8pk0p2w1](https://doi.org/10.5061/dryad.n8pk0p2w1), CC0, trained porpoises Freja and Sif | echolocation clicks on the animal's own tag | own tag | no: one animal per trial, a moving sphere target | yes | 1.95 GB | U3 |
| 6 | Svarachorn 2015, thesis, Chulalongkorn [10.14457/cu.the.2015.488](https://doi.org/10.14457/cu.the.2015.488), captive Irrawaddy dolphins | unknown | not stated | not stated | no data deposit, no licence in the record | — | U4 |
| 7 | OpenWhistle, Mustun et al. 2026 (recheck, used in `experiments/handover-whistle/`) | yes | no: caller from the whistle contour (classifier) | no | yes | 5 months | U2 |

Flagged but outside the managed-care scope, not scored: Moore et al. 2020
Shark Bay pops (wild, Dryad r2280gb9h, already used by #2526); PAMGuard
tutorial SoundTraps (wild, Scotland); two beluga deposits (eDNA, genetics);
Mediterranean wild whistles (Dryad 1jwstqjr3).

## How it was searched

28 fixed queries (7 query strings × Zenodo, Dryad, Figshare, DataCite), first
page of each. The script keeps a hit if its title and description name a
managed-care word **and** a toothed whale **and** a sound word. It flagged
12 rows, which are 11 unique deposits (Sørensen et al. appears with and
without the `doi:` prefix). 6 of them are managed-care sound deposits, scored
above as rows 1–6. Row 7 is the planned recheck.

Dated note, 25 December 2026, before any deposit was scored: the first Zenodo
run returned HTTP 400 on all 7 queries, because Zenodo refuses `size=100`
from anonymous callers. The rerun used `size=25`, Zenodo's maximum page. The
other 21 responses gave identical SHA-256 both times.

Recall is limited. Dryad and DataCite matched every word: Dryad returned
nothing for 5 of the 7 strings, DataCite for 3, Figshare for 4. Zenodo ranks by relevance, and only its
first 25 hits were read. A deposit that names neither its setting nor its
species in title or description would be missed.

## Sanity check (reproduces a published figure)

This checks only that the loader reads the right file and columns, with the
treatment codes taken from the dataset README (1 ambient, 5 very high). It
does not test U1–U3 (post hoc after review).

From the verified `Data_successrate.csv`, task success by noise treatment is
34/40 = **85.0%** at the ambient control and 25/40 = **62.5%** at very high
noise. The abstract (Europe PMC record of PMID 36638798) gives "85% during
ambient noise control trials to 62.5% during the highest noise exposure".
Both values match exactly.

## Commands

```sh
python3 -I experiments/data-captive-callers/screen.py ~/whales-data/data-captive-callers
python3 -I experiments/data-captive-callers/dryad_files.py ~/whales-data/data-captive-callers/deposits \
  10.5061/dryad.931zcrjjm 10.5061/dryad.g1jwstqv3 10.5061/dryad.1pf43rb 10.5061/dryad.n8pk0p2w1 10.5061/dryad.r2280gb9h
python3 -I experiments/data-captive-callers/fetch_zenodo.py ~/whales-data/S-DOLPHIN-NOISE 7545977 \
  README.md=478843227aac24c0b8443dabbf1fa73fff9f5b5af6ff3736510ebff4d83668a2 \
  Data_behaviour.csv=f0d53d09d06df8876065ac1230dfbacdd0d8e7fe29620692747694317d330a5b \
  Data_echolocation.csv=90f696a914590efa3a624f443f38cf7f220a28b0aeb5fe46bda78c88d8b688cd \
  Data_successrate.csv=3706606a21aa250ddd321e7fcfc8646efda58af8fd6f2f02f1edaac027384678 \
  Data_whistle_AOL_and_duration.csv=d8ebfbc178663f76e29913a86343009c3c293ad2952b3d53f3a714e5a0e8233b
python3 -I experiments/data-captive-callers/count_sorensen.py ~/whales-data/S-DOLPHIN-NOISE
```

The expected SHA-256 values are Dryad's own file digests. They are also in
[inputs.sha256](../inputs.sha256). Query results change as the archives
grow, so [screen.txt](screen.txt) keeps the printed hashes of the responses
of 25 December 2026. Expected counts: [counts.txt](counts.txt).

## Who should be asked (drafts kept outside the repository)

No request was sent. The issue-1062 register and
[who-was-asked](../../tools/who-was-asked.md) show no earlier request to these
teams. Order of value:

1. **Sørensen, King, Jensen and colleagues** (University of Bristol, Dolphin
   Research Center). Ask for the two DTAG-3 records of the 20 noise
   sessions, or a derived table: whistle start time, caller with the
   attribution method, and both tags' depth, pitch, roll, heading and
   acceleration, on one clock. Also ask whether the same exists for the
   2021 button trials, whose callers were located by array bearing, and
   whether the per-whistle times in Meier 2023 exist as a table.
2. **Di Nardo, de Marco and Scaradozzi** (Ancona). Ask whether video or a
   second hydrophone was recorded with the open Oltremare audio, and whether
   callers could be marked.

## Related work

- Open PRs: #1949 (wild killer-whale DTags, this owner), #1476 and #1991
  (wild sperm-whale archives), #3038 (reanalysis of the King et al. table),
  #3053 and #3046 (wild Shark Bay dolphins), #3055 (wild killer-whale
  playback). Also #208 (@ifgolubev, draft), added post hoc after review:
  an own-tag reply test for an identified listener on paired *sperm whale*
  tags. It is the analysis this kind of data would feed; this study only
  looks for data.
- Folders already using managed-care or dolphin data:
  [dolphin-buttons](../dolphin-buttons/plan.md) (King et al. 2021,
  [S2537K](../../SOURCES.md#s2537k-dolphin-button-trials)),
  [handover-whistle](../handover-whistle/plan.md) (OpenWhistle),
  [dolphin-masking](../dolphin-masking/plan.md) and
  [porpoise-dolphins](../porpoise-dolphins/plan.md) (wild click recorders).

## Review fixes (post hoc, 25 December 2026)

A separate reviewer agent read the branch after the results commit. Changes
made because of it, without changing any earlier number:

1. The headline now separates new deposits from rechecks (see Answer).
2. Sørensen et al. 2023 was already listed in
   [S2537K](../../SOURCES.md#s2537k-dolphin-button-trials) as "opened and
   not used": the whistle table can't be matched to a trial. That fits this
   study. The whistle table's `trial` is an absolute trial number, while the
   behaviour and success tables number trials within each session. We never
   join them, and the 135 "trials with a whistle" count distinct
   (session, trial) keys of the whistle table alone. The new source entry
   now links the earlier one.
3. **Meier 2023**, a Bristol MRes thesis on the same button trials, is cited
   in S2537K for "whistle types and times of the males". If it tabulates
   whistle times with callers and press times, row 2 could meet U1 and part
   of U3. Our one plain request for the PDF got HTTP 403 (a browser check),
   and we did not try to get past it. Its contents are **unknown** here and
   counted as a fail under the plan's rule. A human can open it in a
   browser. The request draft now asks the team about it.
4. `dryad_files.py` now prints Dryad's SHA-256 digest of each file. That is
   the documented source of the expected values in `fetch_zenodo.py`, and
   the rerun printed the same five values.
5. The caller column of Sørensen et al. is called "from each dolphin's own
   tag" only on the abstract's word. The dataset README says only
   "animal: the individual".

## Limits

- Managed-care animals of another species are at most an analogue for sperm
  whales. Whether such data could count for the listener stage is for the
  maintainer to decide.
- The table scores what is released. Where a paper describes a caller method
  (rows 1 and 2), we did not verify it.
- No audio or video was downloaded. Only the 5 small Sørensen files
  (39,915 bytes) were downloaded and checked.
