# Before a gale

Programs and outputs of [T-NNNN](../../theories/failed/before-gale.md). The [plan](plan.md) was public before any true date of a gale was laid over the whales.

| File | What it does |
| --- | --- |
| [before.py](before.py) | the vote: [on wrong dates only](results/wrong-dates.txt), before the plan, and [with the true ones](results/vote.txt) |
| [recount.py](recount.py) | second count, no shared code, Python alone: [output](results/recount.txt) |
| [days.py](days.py) | after the vote: day by day and by year, [output](results/days.txt) |

```sh
python3 before.py HOURS.csv FILES.csv TRAINS.csv.gz WIND          # wrong dates only
python3 before.py HOURS.csv FILES.csv TRAINS.csv.gz WIND --real
python3 -I recount.py HOURS.csv FILES.csv TRAINS.csv.gz WIND
python3 days.py HOURS.csv FILES.csv TRAINS.csv.gz WIND
```

- `HOURS.csv`: made from the archive of [S397G](../../SOURCES.md#s397g-gulf-click-classes) by [hours.py](../gulf-calendar/hours.py).
- `TRAINS.csv.gz`: [trains.csv.gz](../deep-gulf/trains.csv.gz) of @abarsegov, all 18 deployments. `FILES.csv` lists the sound files of [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings) as `deployment,start,name`.
- `WIND`: hourly `wind_speed_10m` of ERA5 in m/s from the archive of [Open-Meteo](https://open-meteo.com/), one CSV for each place: MC (28.846, -88.465), GC (27.557, -91.167) and DT (25.531, -84.633) from 2010-05-01 to 2017-08-01, and A (28.387, -89.685), B (28.011, -89.674), C (27.643, -89.242), D (27.868, -89.42), E (28.660, -88.830), F (28.180, -88.835) and G (28.491, -89.258) from 2018-05-01 to 2020-10-31.
