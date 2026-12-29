"""Is a sperm whale in a recording of grid.csv, and could it have been heard? The rule of ../oregon-pair (T-1778) for hydrophone 105 as in ../oregon-seasons

python3 read.py run RAW OUT [K N]       one small table for each recording. Prints no result. RAW as ../oregon-seasons/fetch.py leaves it, OUT a folder outside the repository. With K and N a worker takes the K-th of every N
python3 read.py table OUT BUOY          recordings.csv, days.csv and months.csv, once every recording is there. BUOY holds the wind of the years 2015 to 2024 of two buoys, WIND says of which files
python3 read.py draw RAW OUT BLIND      pictures of all recordings with a whale that no reviewer has seen yet, mixed with 48 without. From recordings.csv in this folder. The key goes to OUT/key-days.csv
python3 read.py judged OUT A.csv B.csv  their answers, in days-judged.csv. With it in this folder, table fills the columns of the reviewers
"""

import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "oregon-seasons"))
import judges  # noqa: E402
import measure  # noqa: E402
import pilot  # noqa: E402
import weather  # noqa: E402
from fetch import outside, pinned, same, save  # noqa: E402

pilot.MEND = True  # one sample in 476 is false on the days of FAULT, ../oregon-seasons/mend.py
FAULT = "2022-01-27", "2022-02-10"
pilot.PINGS |= {("2015-08-03", "2016-07-21"): 2.1500, ("2018-06-25", "2019-06-19"): 1.8808, ("2024-08-22", "2024-12-31"): 1.8808}  # ../oregon-summers/period.txt and period.txt
DEPLOYMENTS = {  # first day, number and serial number of the hydrophone, by OOI's list of deployments
    "2015-08-03": (2, "ATOSU-58324-00013"),
    "2016-07-22": (3, "ATOSU-58324-00015"),
    "2017-08-10": (4, "ATOSU-58324-00013"),
    "2018-06-25": (5, "ATOSU-58324-00014"),
    "2021-08-23": (8, "ATOSU-58324-00013"),
    "2022-08-20": (9, "ATOSU-58324-00015"),
    "2023-08-29": (10, "ATOSU-58324-00013"),
    "2024-08-22": (11, "ATOSU-58324-00015"),
}
MOST = 300.01  # seconds of sound in a file
WIND = {  # https://www.ndbc.noaa.gov/data/historical/stdmet/BUOYhYEAR.txt.gz. 46050 is Stonewall Bank, 46 km away. 46098 lies about 1 km from the station, has no wind before October 2016 and gaps after it
    46050: {
        2015: "bf9974d21456b45c1af12c42a4cccf014b642026961d367205b1f284e66cb1d8",
        2016: "233dc196f08f3376a6320fab5668b2e46a602e067e31187de64d6a9b5035763d",
        2017: "63a615a917df4db51bb84fd133c44d28311a5b9dd078d5eb1934720d49110c58",
        2018: "b4fc80bb9a833311c1dbf5442986afc9e8e72ca695750817aa805089bf331420",
        2019: "f5e7b9332f0023142a7c358e3eb9803b234c4cad24db2abe4ae82010a86dafc6",
        2021: "c1683c3f449da0fc08b2615d7b2ecf93603f48e419e33a19888c2452b8f0877b",
        2022: "69c48ea8fb00d4f2c5964b0d9d115e7698ebecc0b1d1c961ad356fb4da95ae45",
        2023: "2c037515dda1c2ce2eccd2495afeeff324943cda5b9880465ebb6e2b8e824f55",
        2024: "31f64cb2254ee207960676006774259be331a63ee38669d70aa509a73bb5e1fd",
    },
    46098: weather.PINS | {2018: "e67b948c0745b54096560a8d3eb7ba242fa37fcc027f6c3fa62928e1e8eb6016", 2019: "9daa9fb670724e98659c323c3b08cc166a4663b323453b777070115d263b71f0", 2024: "d3590489c987ef40c12f981477870ba8115597a6f1bc2f5fdc01e33eb1cb89fc"},
}
OTHER = "other or more sound than five minutes of this hydrophone"
STATION = 44.3695, -124.9537  # degrees north and east, OOI's list of deployments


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


def sun(utc):
    """Degrees of the sun above the horizon at the station, by the short formula of the Astronomical Almanac, good to 0.01 degree. No bending of the light by the air"""
    days = (utc - pd.Timestamp("2000-01-01 12:00", tz="UTC")).dt.total_seconds() / 86400
    mean, anomaly = np.radians(280.460 + 0.9856474 * days), np.radians(357.528 + 0.9856003 * days)
    along, tilt = mean + np.radians(1.915 * np.sin(anomaly) + 0.020 * np.sin(2 * anomaly)), np.radians(23.439 - 0.0000004 * days)
    north, east = np.arcsin(np.sin(tilt) * np.sin(along)), np.arctan2(np.cos(tilt) * np.sin(along), np.cos(along))
    turn = np.radians(15 * (18.697374558 + 24.06570982441908 * days) + STATION[1]) - east
    here = np.radians(STATION[0])
    return np.degrees(np.arcsin(np.sin(here) * np.sin(north) + np.cos(here) * np.cos(north) * np.cos(turn)))


def before(q):
    """Which recordings, and which days, had we or T-1778 read before for whales?"""
    lists = {
        "T-5004": "oregon-seasons/slots.csv",
        "T-5004, winter and summer": "oregon-seasons/winter.csv",
        "T-5004, test of hearing": "oregon-seasons/tried.csv",
        "T-5040, five summers": "oregon-summers/files.csv",
        "March to July": "oregon-days/season.csv",
        "T-1778": "oregon-pair/files.csv",
    }
    same, day = pd.Series("", q.index), pd.Series("", q.index)
    for name, path in lists.items():
        k = pd.read_csv(HERE.parent / path)
        at = set(zip(k.date, k.time.str[:5]))
        here = pd.Series([v in at for v in zip(q.date, q.time.str[:5])], q.index)
        same[here] += "; " + name
        day[q.date.isin(k.date) & ~here] += "; " + name
    return same.str[2:], day.str[2:]


def reviewed():
    """What the two reviewers have said of recordings with a whale, in all rounds. Of the days of FAULT only what they said of the mended sound"""
    old = [pd.read_csv(HERE.parent / "oregon-seasons" / f"{n}.csv") for n in ("judged", "judged-rest", "winter-judged", "winter-judged-rest", "winter-judged-mended")]
    old[2:4] = [k[~k.date.between(*FAULT)] for k in old[2:4]]
    k = pd.concat([*old, *(pd.read_csv(f) for f in (HERE / "season-judged.csv", HERE / "days-judged.csv") if f.exists())])
    k = k[k.yes == 1]
    assert not k.duplicated(["date", "time"]).any() and k[["a", "b"]].isin(judges.ANSWERS).all(axis=None)
    return k[["date", "time", "a", "b"]]


def draw(raw, out, blind):
    t, k = pd.read_csv(HERE / "recordings.csv", dtype={"date": str}), reviewed()
    t["date"], t["time"] = t.begin_utc.str[:10], t.begin_utc.str[11:19]
    t = t.assign(yes=(t.whale == 1).astype(int), season=t.date.str[:7], odd=0)
    new = t[(t.yes == 1) & ~pd.Series(list(zip(t.date, t.time))).isin(set(zip(k.date, k.time)))]
    rest, r = t[(t.yes == 0) & (t.counts == 1) & (t.read_before_for.fillna("") == "")], np.random.default_rng(534)
    odd = (rest.knocks == 1) | (rest.clicks >= pilot.DENSE)
    none = [g.sample(24, random_state=int(r.integers(1 << 30))).assign(odd=n) for n, g in enumerate((rest[(rest.trains == 0) & ~odd], rest[odd]))]
    judges.tell.SLOTS = "../oregon-days/grid"
    judges.pictures(pd.concat([new, *none]).sample(frac=1, random_state=int(r.integers(1 << 30))).reset_index(drop=True), raw, out, blind, "key-days.csv")


def by_day(t, archive):
    """A row for each day of the archive, UTC. A day has an answer if two of its recordings count"""
    g = t.groupby("date").agg(read=("time", "size"), count=("counts", "sum"), knocking=("state", lambda v: (v == "knocking").sum()), with_a_whale=("whale", "sum"), both_reviewers=("both", "sum"))
    d = archive[["date", "state"]].merge(g.astype(float).reset_index(), how="left", on="date")
    mine = d.state == "read"
    d.loc[mine, "state"] = np.where(d["count"][mine] >= 2, "answer", "fewer than two recordings that count")
    d.loc[d.state != "answer", ["with_a_whale", "both_reviewers"]] = np.nan
    return d.assign(percent=100 * d.with_a_whale / d["count"])


def by_month(d):
    """Every month from the first to the last, also those without an answer. Three shares that are not the same: of all recordings, of the recordings of a day and then the mean of the days, and of the days with a whale in any recording"""
    k = d[d.state == "answer"]
    k = k.assign(month=k.date.str[:7], any=(k.with_a_whale > 0).astype(float))
    m = k.groupby("month").agg(
        days=("date", "size"), recordings=("count", "sum"), with_a_whale=("with_a_whale", "sum"), knocking=("knocking", "sum"), days_with_a_whale=("any", "sum"), both_reviewers=("both_reviewers", "sum"), percent_mean_of_the_days=("percent", "mean")
    )
    m["percent_of_recordings"], m["percent_of_days"] = 100 * m.with_a_whale / m.recordings, 100 * m.days_with_a_whale / m.days
    m = m.reindex(sorted(set(d.date.str[:7]))).rename_axis("month").reset_index()
    whole = ["days", "recordings", "with_a_whale", "knocking", "days_with_a_whale", "both_reviewers"]
    m[whole] = m[whole].astype("Int64")
    return m


def table(out, buoy):
    q, pins = pd.read_csv(HERE / "grid.csv"), pinned(HERE / "grid.csv")
    rows = [pd.read_csv(out / f"{r.date}T{r.time[:5].replace(':', '')}.csv") for r in q.itertuples()]  # stops if one is missing
    assert all(len(x) == 1 and x.sha256[0] == pins[f] for x, f in zip(rows, q.file)), "a row of OUT is not from the file of the list"
    t = pd.concat([q[["date", "time"]], pd.concat(rows, ignore_index=True)], axis=1)
    read = t.state != OTHER
    assert t.state.isin(["usable", "knocking", "short", "ping not found", OTHER]).all() and t[read][["train", "knocks", "clicks", "trains", "floor_db"]].notna().all(axis=None), "an answer is missing"
    t["counts"] = t.state.isin(["usable", "knocking"]).astype(int)
    t["whale"] = np.where(t.counts == 1, ((t.state == "usable") & (t.train == 1)).astype(int), np.nan)
    t = t.merge(reviewed(), how="left", on=["date", "time"])
    t[["a", "b"]] = t[["a", "b"]].where(t.whale == 1)
    t["both"] = np.where((t.whale == 1) & t.a.isna(), np.nan, np.where(t.counts == 1, (t.a == judges.ANSWERS[0]) & (t.b == judges.ANSWERS[0]), np.nan))
    print(f"recordings with a whale: {(t.whale == 1).sum()}, not seen by a reviewer yet: {((t.whale == 1) & t.a.isna()).sum()}, both say sperm whale: {(t.both == 1).sum()}")
    begin = pd.to_datetime(t.date + " " + t.time).dt.tz_localize("UTC")
    t["begin_utc"], t["oregon_date"] = begin.dt.strftime("%Y-%m-%dT%H:%M:%SZ"), begin.dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m-%d")
    t["sun_deg"] = sun(begin).round(1)
    t["deployment"] = [DEPLOYMENTS[max(s for s in DEPLOYMENTS if s <= d)][0] for d in t.date]
    for name, years in WIND.items():
        w = weather.buoy(buoy, years, name)
        middle = pd.DatetimeIndex(begin.dt.tz_localize(None) + pd.Timedelta(seconds=150))
        at = w.index.get_indexer(middle, method="nearest", tolerance=pd.Timedelta("30min"))
        t[f"wind_{name}_m_s"] = np.where(at >= 0, w.to_numpy()[at], np.nan)
        t[f"wind_{name}_min"] = np.where(at >= 0, (w.index[at] - middle) / pd.Timedelta("1min"), np.nan)
    t["read_before_for"], t["other_recordings_of_the_day_read_for"] = before(t)
    t["file"] = q.file
    whole = ["train", "knocks", "trains", "clicks", "mended", "counts", "whale", "gaps", "back", "clipped"]
    t[whole] = t[whole].astype("Int64")
    first = [
        "begin_utc",
        "oregon_date",
        "sun_deg",
        "deployment",
        "state",
        "counts",
        "whale",
        "a",
        "b",
        "knocks",
        "trains",
        "loudest_db",
        "longest_s",
        "clicks",
        "floor_db",
        "wind_46050_m_s",
        "wind_46050_min",
        "wind_46098_m_s",
        "wind_46098_min",
        "seconds",
        "gaps",
        "gap_s",
        "back",
        "clipped",
        "ping_s",
        "ping_in",
        "mended",
    ]
    save(t[[*first, "read_before_for", "other_recordings_of_the_day_read_for", "file", "sha256"]].rename(columns={"back": "packets_out_of_time", "a": "gpt_6_3_astra", "b": "claude_fable_5_2"}), "recordings.csv")
    a = pd.read_csv(HERE / "archive.csv")
    d = by_day(t, a)
    shown = d.assign(percent=d.percent.round(1))
    whole = ["read", "count", "knocking", "with_a_whale", "both_reviewers"]
    shown[whole] = shown[whole].astype("Int64")
    save(shown, "days.csv")
    save(by_month(d).round(1), "months.csv")
    print(t.state.value_counts().to_string())
    print(d.state.value_counts().to_string())
    for name in ("slots", "winter"):  # the same recordings, read twice
        old = pd.read_csv(HERE.parent / "oregon-seasons" / f"{name}-files.csv").merge(t, on=["date", "time"], suffixes=("_then", ""))
        print(f"{name}: {len(old)} recordings of the grid were read in this count, another answer now in {int(((old.train_then * (1 - old.knocks_then)) != old.whale.fillna(-1)).sum())}")


if __name__ == "__main__":
    todo = {"run": lambda raw, out, k=0, n=1: run(raw, out, str(k), str(n)), "table": table, "draw": draw, "judged": lambda out, a, b: judges.answers(out, a, b, "key-days.csv", "days-judged.csv")}
    todo[sys.argv[1]](*map(pathlib.Path, sys.argv[2:]))
