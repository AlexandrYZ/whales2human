# A second quiet after sunset?

Programs and outputs of [T-NNNN](../../theories/failed/dusk.md). The [plan](plan.md) was public before any sound around sunset was read, its dated note before any of it was counted. [Plan 2](plan-2.md) was public before its hours were laid beside the sun.

| File | What it does |
| --- | --- |
| [evening.py](evening.py), with [listen.py](listen.py) and [piece.py](piece.py) of T-2802 | reads eight pieces of sound around each sunset of a deployment |
| [pieces/](pieces/) | our counts for every piece: clicks of sperm whales and others, levels of noise |
| [vote.py](vote.py) | the vote, the test of each side, each place, other limits: [output](results/vote.txt) |
| [recount.py](recount.py) | second count, no shared code, Python alone: [output](results/recount.txt) |
| [crowds.py](crowds.py) | plan 2 on the Atlantic table: [output](results/crowds.txt) |

Anyone can repeat the vote in a minute from our counts:

```sh
python3 vote.py pieces           # needs NumPy
python3 -I recount.py pieces     # Python alone
```

From the start, with NumPy, SciPy and `ffmpeg` (some hours for each deployment, the sound is read as a stream and not kept):

```sh
python3 evening.py dep01_s6 pieces/dep01_s6.csv 4
python3 crowds.py SpermWhale_5minBin.csv --real
```

Inputs, none republished: [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings), [S397G](../../SOURCES.md#s397g-gulf-click-classes) and the Atlantic table of Rebecca E. Cohen, Kaitlin E. Frasier, Simone Baumann-Pickering and John A. Hildebrand (2023), [Spatial and temporal separation of toothed whales in the western North Atlantic](https://doi.org/10.6076/D1WS32), Dryad, CC0 1.0.
