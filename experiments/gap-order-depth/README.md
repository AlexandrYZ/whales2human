# T-4599 · Replay the depth forecast

[Result](../../theories/failed/gap-order-depth.md) · [Plan](plan.md) · [Later clock diagnostic](clock.md) · [#4599](https://github.com/DenisSergeevitch/whales2human/pull/4599) · @H1D with OpenAI Codex

From repository root, use an external directory `$D`. Tested with Python 3.12.13, NumPy 2.2.6, SciPy 1.15.3 and pandas 2.2.3. No random draws. Run without Python optimization so hash and regression checks remain active.

* Follow [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) to the “Related Files” link in Tiago A. Marques's [2024 supplement](https://github.com/TiagoAMarques/SpermWhaleCueRates/blob/f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd). Save the original `clall.txt` as `$D/clall.txt`, preserving CRLF. Credit the Dominica Sperm Whale Project and tag annotation teams. Separate terms unclear, local analysis only. The shared reader inventories extra tags. Only the ten in the plan enter selection or scoring.
* [S06](../../SOURCES.md#s06-depth-and-posture), Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen (2024), [v2](https://doi.org/10.17632/msvscjgtfp.2), CC BY 4.0. Download the ten pressure files below. The [S1821W](../../SOURCES.md#s1821w-wear-estimates) wear table by @yesetsissenov (separate terms unclear) and [fault list](../pressure-faults/faults.csv) by @sergey-nechaev are already in this checkout. No input rows redistributed.

```sh
python3 -I experiments/s06_host_check.py --out "$D/S06" --download sw14_119aprh10.mat sw14_119bprh10.mat sw15_061bprh10.mat sw15_061cprh10.mat sw15_078aprh10.mat sw15_078bprh10.mat sw15_090aprh10.mat sw15_090bprh10.mat sw15_091aprh10.mat sw15_091bprh10.mat
OPENBLAS_NUM_THREADS=1 python3 -I experiments/gap-order-depth/score.py "$D/clall.txt" "$D/S06"
OPENBLAS_NUM_THREADS=1 python3 -I experiments/gap-order-depth/check.py "$D/clall.txt" "$D/S06"
```

[score.py](score.py) verifies the inputs, reuses [pressure sampling](../pressure_bend.py), [history](../click_brake.py), [clock offsets, duplicate screen and ridge](../pace_transfer.py). Each primary history is rebuilt with pressure truncated, later marks removed and an extra mark at the exact cutoff. Expect 714 primary rows and MSE 6.2556692, 5.9283951, 6.0706154, 6.2861749 and 6.2374587. The alternative runs have 705, 712 and 602 rows. Add `--misses` to print all 378 local cases where order increased error, with zero-based B index in plan pair order and block start on the first clock.

Run [check.py](check.py) second on the verified files. It separately bins original marks, checks delay bands by sorted ranks, samples pressure on a centisecond clock and solves augmented least squares. It checks primary counts 140/174/56/206/138, the first four errors within 0.0000001 m², and the 612-block sign diagnostic with 106 and 93 changes. This is a second calculation by the same agent on the same recordings. No manual event selection.
