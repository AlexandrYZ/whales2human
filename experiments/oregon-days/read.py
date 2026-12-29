"""Is a sperm whale in a recording of grid.csv, and could it have been heard? The rule of ../oregon-pair (T-1778) for hydrophone 105 as in ../oregon-seasons

python3 read.py run RAW OUT [K N]       one small table for each recording. Prints no result. RAW as ../oregon-seasons/fetch.py leaves it, OUT a folder outside the repository. With K and N a worker takes the K-th of every N
python3 read.py table OUT BUOY          recordings.csv, days.csv and months.csv, once every recording is there. BUOY holds the wind of the years 2015 to 2024, see ../oregon-seasons/weather.py for where it comes from
"""

import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "oregon-seasons"))
import measure  # noqa: E402
import pilot  # noqa: E402
from fetch import outside, pinned, same  # noqa: E402

pilot.MEND = True  # one sample in 476 is false from 27 January to 10 February 2022, ../oregon-seasons/mend.py
pilot.PINGS |= {("2015-08-03", "2016-07-21"): 2.1500, ("2018-06-25", "2019-06-19"): 1.8808, ("2024-08-22", "2024-12-31"): 1.8808}  # ../oregon-summers/period.txt and period.txt
INSTRUMENTS = {  # first day: serial number, by OOI's list of deployments
    "2015-08-03": "ATOSU-58324-00013",
    "2016-07-22": "ATOSU-58324-00015",
    "2017-08-10": "ATOSU-58324-00013",
    "2018-06-25": "ATOSU-58324-00014",
    "2021-08-23": "ATOSU-58324-00013",
    "2022-08-20": "ATOSU-58324-00015",
    "2023-08-29": "ATOSU-58324-00013",
    "2024-08-22": "ATOSU-58324-00015",
}
MOST = 300.01  # seconds of sound in a file
OTHER = "other or more sound than five minutes of this hydrophone"


def streams(path):
    """What the file holds: stations and channels, rates, and seconds of sound"""
    import obspy

    parts = obspy.read(str(path), headonly=True)
    return sorted({f"{q.stats.station} {q.stats.channel}" for q in parts}), sorted({q.stats.sampling_rate for q in parts}), sum(q.stats.npts for q in parts) / pilot.FS


def alone(who, rate, seconds):
    return who == ["HYEA1 YDH"] and rate == [float(pilot.FS)] and seconds <= MOST


def state(row):
    """What can be said of a recording of five minutes of this hydrophone. row: as measure.one gives it"""
    return "short" if row["seconds"] < pilot.WHOLE else "ping not found" if np.isnan(row["ping_s"]) else "knocking" if row["knocks"] else "usable"


def run(raw, out, k=0, n=1, name="grid.csv"):
    q, pins, out = pd.read_csv(HERE / name), pinned(HERE / name), outside(out)
    out.mkdir(parents=True, exist_ok=True)
    for r in q.iloc[int(k) :: int(n)].itertuples():
        stem = f"{r.date}T{r.time[:5].replace(':', '')}"
        path = out / f"{stem}.csv"
        if path.exists():
            continue
        sound = same(raw / r.file.replace(":", ""), pins[r.file])
        who, rate, seconds = streams(sound)
        row = dict(streams="+".join(who), seconds=round(seconds, 2))
        if not alone(who, rate, seconds):
            row |= dict(state=OTHER)
        else:
            row |= measure.one(sound, out, stem)
            row["state"] = state(row)
        pd.DataFrame([row | dict(sha256=pins[r.file])]).to_csv(path.with_suffix(".part"), index=False)
        path.with_suffix(".part").rename(path)
        print(stem, flush=True)


if __name__ == "__main__":
    {"run": run}[sys.argv[1]](*map(pathlib.Path, sys.argv[2:4]), *sys.argv[4:])
