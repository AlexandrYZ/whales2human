# Replay: surface coda type and the wearer's activity across units

[Plan](plan.md) · [Result page](../../theories/failed/surface-activity-type.md). The folder keeps the name of the first design (arriving and leaving windows), dropped for lack of codas before any type was seen; the plan says why.

Inputs: S19A `retag.csv` (SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) and the S06 `sw*prh*.mat` files (check with the S06 `expected.sha256`). Python 3.13 with NumPy, SciPy, pandas. No manual step. Each run takes about a minute.

```sh
D="$HOME/whales-data"
python3 -I experiments/arrive-leave/windows.py "$D/S01/retag.csv" "$D/S06" --counts            # feasibility, no types
python3 -I experiments/arrive-leave/windows.py "$D/S01/retag.csv" "$D/S06" --stay-counts       # feasibility, no types
python3 -I experiments/arrive-leave/windows.py "$D/S01/retag.csv" "$D/S06" --stay-counts --any
python3 -I experiments/arrive-leave/score.py "$D/S01/retag.csv" "$D/S06"                       # planned verdict -> results/score.txt
python3 -I experiments/arrive-leave/score.py "$D/S01/retag.csv" "$D/S06" --halves              # results/halves.txt
python3 -I experiments/arrive-leave/score.py "$D/S01/retag.csv" "$D/S06" --any                 # results/secondary-and-posthoc.txt
python3 -I experiments/arrive-leave/score.py "$D/S01/retag.csv" "$D/S06" --type 1+1+3          # post hoc, same file
python3 -I experiments/arrive-leave/check.py "$D/S01/retag.csv" "$D/S06"                       # independent recount -> results/check.txt
```

Expected: `RULE: T* = 10i, direction commoner when QUIET, log OR -1.851; gate p = 0.1574 -> FAILED (not found)`; recount `T* 10i, log OR -1.851, gate p 0.1469 -> FAILED; test codas of T* in active/quiet: 0 of 63`. The stderr lines of `s06.py` name the repairs made.
