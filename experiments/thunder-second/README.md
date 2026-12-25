# Thunder by the second

Programs and outputs of [T-NNNN](../../theories/failed/thunder-second.md). The [plan](plan.md) was public before any sound of a stormy hour was read.

| File | What it does |
| --- | --- |
| [glm.py](glm.py), [glmfull.py](glmfull.py) | flashes of the satellite near S6: a sample of every 30th file, then whole hours |
| [pick.py](pick.py) | which hours to fetch, by the rule of the plan |
| [hour.py](hour.py) | reads an hour of raw sound as a stream, keeps click times and levels |
| [score.py](score.py) | the checks and the vote: [heard](results/heard.txt), [planted](results/planted.txt), [clicks](results/clicks.txt) |
| [recount.py](recount.py) | second count, no shared code: [output](results/recount.txt) |
| [flashes.csv](flashes.csv) | our counts for every flash within 15 km: clicks 20 s before and after, change of level. Made by [table.py](table.py) |
| [from_table.py](from_table.py) | the vote and the two hints from that table alone: [output](results/from_table.txt) |

Anyone can repeat the vote in seconds, with Python alone:

```sh
python3 -I from_table.py flashes.csv
```

From the start, with NumPy, SciPy, h5py and `ffmpeg` (26 hours of sound, about 1.3 GB each, read one by one and not kept):

```sh
python3 glm.py scan 20180822               # each of the 30 days
python3 pick.py scans SCANS files.csv trains.csv.gz > hours.txt
python3 glmfull.py hours.txt FLASHES
python3 pick.py sound FLASHES files.csv trains.csv.gz positions.csv
python3 hour.py KEY SIZE HOURS/dep01_s6__20180822_111604Z.npz
python3 score.py HOURS FLASHES positions.csv --heard
python3 score.py HOURS FLASHES positions.csv --plant 0.1
python3 score.py HOURS FLASHES positions.csv --clicks
python3 recount.py HOURS FLASHES
```

`trains.csv.gz` and `positions.csv` are of [deep-gulf](../deep-gulf/) by @abarsegov. `positions.csv` puts one deployment of S7 at 82.257 W, a slip for 89.258 W, which the programs correct.

Inputs, none republished: [GOES-16 GLM](../../SOURCES.md#snnnng-lightning-seen-by-goes-16), [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings), [S2732L](../../SOURCES.md#s2732l-daily-lightning-counts).
