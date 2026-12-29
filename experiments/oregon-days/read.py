"""Is a sperm whale in a recording of grid.csv, and could it have been heard? The rule of ../oregon-pair (T-1778) for hydrophone 105 as in ../oregon-seasons

python3 read.py run RAW OUT [K N]       one small table for each recording. Prints no result. RAW as ../oregon-seasons/fetch.py leaves it, OUT a folder outside the repository. With K and N a worker takes the K-th of every N
python3 read.py wind BUOY               the 17 files of wind that WIND names, from NOAA's National Data Buoy Center
python3 read.py table OUT BUOY          recordings.csv, trains.csv, days.csv and months.csv, once every recording is there
python3 read.py one BEGIN FOLDER        one recording for your own eyes and ears, by its begin_utc: fetches it (40 MB), reads it again, and writes 20 seconds of it as a picture and as a WAV file
python3 read.py again                   makes days.csv and months.csv once more from recordings.csv in this folder, and stops if they are not the same. Then what the two AI models say, counted
python3 read.py draw RAW OUT BLIND      pictures of all recordings with a whale that no reviewer has seen yet, mixed with 48 without. From recordings.csv in this folder. The key goes to OUT/key-days.csv
python3 read.py judged OUT A.csv B.csv  their answers, in days-judged.csv. With it in this folder, table fills the columns of the reviewers
python3 read.py alike RAW OUT BLIND     60 recordings with a whale and 60 without, all cut by the same rule, so that the picture does not hang on the answer of the program. The key goes to OUT/key-alike.csv
python3 read.py told OUT A.csv B.csv    what the reviewers say of these, in alike.csv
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
DEPLOYMENTS = {  # first day, number and serial number of the hydrophone, by OOI's list of deployments. Each recording lies between the begin and the end of its deployment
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
MODELS = "gpt_6_3_astra", "claude_fable_5_2"  # the columns with what each says of a picture of the recording: sperm whale, not, cannot tell, or nothing if it was not shown
WHOLE = ["train", "knocks", "trains", "clicks", "mended", "counts", "whale", "included_in_day", "gaps", "back", "clipped"]
COLUMNS = """begin_utc date_utc oregon_date sun_deg deployment hydrophone state counts included_in_day whale gpt_6_3_astra claude_fable_5_2 knocks trains loudest_db longest_s clicks floor_db
    wind_46050_m_s wind_46050_min wind_46098_m_s wind_46098_min seconds gaps gap_s packets_out_of_time clipped ping_s ping_in mended read_before_for other_recordings_of_the_day_read_for file""".split()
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
    """Which recordings, and which other recordings of the same UTC day, had we or others here read for whales before this table?"""
    lists = {
        "T-1778": "oregon-pair/files.csv",
        "T-2782": "oregon-ends/inputs.csv.gz",
        "T-5004": "oregon-seasons/slots.csv",
        "T-5004, winter and summer": "oregon-seasons/winter.csv",
        "T-5004, test of hearing": "oregon-seasons/tried.csv",
        "T-5004, a person's marks": "oregon-seasons/analyst.csv",
        "T-5040": "oregon-summers/files.csv",
        "season.md": "oregon-days/season.csv",
    }
    same, day = pd.Series("", q.index), pd.Series("", q.index)
    for name, path in lists.items():
        k = pd.read_csv(HERE.parent / path)
        if "date" not in k:
            k = k.file.str.extract(r"(?P<date>\d{4}-\d\d-\d\d)T(?P<time>\d\d:\d\d)")
        at = set(zip(k.date, k.time.str[:5]))
        here = pd.Series([v in at for v in zip(q.date, q.time.str[:5])], q.index)
        others = q.date.map(pd.Series([d for d, _ in at]).value_counts()).fillna(0) - here
        same[here] += "; " + name
        day[others > 0] += "; " + name
    return same.str[2:], day.str[2:]


def reviewed():
    """What the two AI models have said of the pictures of recordings, in all rounds: of all that have a whale by the rule, and of some without. Of the days of FAULT only what they said of the mended sound"""
    old = [pd.read_csv(HERE.parent / "oregon-seasons" / f"{n}.csv") for n in ("judged", "judged-rest", "winter-judged", "winter-judged-rest", "winter-judged-mended")]
    old[2:4] = [k[~k.date.between(*FAULT)] for k in old[2:4]]
    k = pd.concat([*old, *(pd.read_csv(f) for f in (HERE / "season-judged.csv", HERE / "days-judged.csv") if f.exists())])
    assert not k.duplicated(["date", "time"]).any() and k[["a", "b"]].isin(judges.ANSWERS).all(axis=None)
    return k[["date", "time", "yes", "a", "b"]]


def draw(raw, out, blind):
    t = pd.read_csv(HERE / "recordings.csv")
    t = t.assign(date=t.date_utc, time=t.begin_utc.str[11:19], yes=(t.whale == 1).astype(int), season=t.date_utc.str[:7], odd=0)
    new = t[(t.yes == 1) & t[MODELS[0]].isna()]
    rest, r = t[(t.yes == 0) & (t.counts == 1) & (t.read_before_for.fillna("") == "")], np.random.default_rng(534)
    odd = (rest.knocks == 1) | (rest.clicks >= pilot.DENSE)
    none = [g.sample(24, random_state=int(r.integers(1 << 30))).assign(odd=n) for n, g in enumerate((rest[(rest.trains == 0) & ~odd], rest[odd]))]
    judges.tell.SLOTS = "../oregon-days/grid"
    judges.pictures(pd.concat([new, *none]).sample(frac=1, random_state=int(r.integers(1 << 30))).reset_index(drop=True), raw, out, blind, "key-days.csv")


def alike(raw, out, blind):
    """For a recording with a whale the reviewers see the loudest train that the program has found, for one without the 40 loudest sounds. Here both are cut as if no train had been found"""
    t = pd.read_csv(HERE / "recordings.csv")
    t = t.assign(date=t.date_utc, time=t.begin_utc.str[11:19], season=t.date_utc.str[:7], odd=t.whale, yes=0)
    r = np.random.default_rng(535)
    some = pd.concat([t[t.whale == v].sample(60, random_state=int(r.integers(1 << 30))) for v in (1, 0)])
    judges.tell.SLOTS = "../oregon-days/grid"
    judges.pictures(some.sample(frac=1, random_state=int(r.integers(1 << 30))).reset_index(drop=True), raw, out, blind, "key-alike.csv")


def told(out, a, b):
    k = pd.read_csv(out / "key-alike.csv")
    k = pd.DataFrame(dict(begin_utc=k.date + "T" + k.time + "Z", whale=k.odd.astype(int))).assign(**{m: k.number.map(pd.read_csv(f).set_index("number").answer.str.strip()) for m, f in zip(MODELS, (a, b))})
    assert k[list(MODELS)].isin(judges.ANSWERS).all(axis=None), "an answer is missing"
    save(k.sort_values("begin_utc"), "alike.csv")
    yes = k[list(MODELS)] == judges.ANSWERS[0]
    for v in (1, 0):
        x = yes[k.whale == v]
        print(f"{len(x)} recordings {'with' if v else 'without'} a whale by the rule, cut alike: both models say sperm whale {x.all(axis=1).sum()}, one of them {(x.sum(axis=1) == 1).sum()}")


def by_day(t, archive):
    """A row for each day of the archive, UTC. A day has an answer if two of its recordings count"""
    yes = (t.whale == 1).astype(int)
    q = pd.DataFrame(dict(date_utc=t.date_utc, one=1, counted=t.counts, knocking=(t.state == "knocking").astype(int), whale=yes, both=yes * t[list(MODELS)].eq(judges.ANSWERS[0]).all(axis=1)))
    g = q.groupby("date_utc").agg(recordings_read=("one", "sum"), recordings_counted=("counted", "sum"), knocking=("knocking", "sum"), with_a_whale=("whale", "sum"), with_a_whale_by_both_models_too=("both", "sum"))
    d = archive.rename(columns=dict(date="date_utc"))[["date_utc", "state"]].merge(g.astype(float).reset_index(), how="left", on="date_utc")
    mine = d.state == "read"
    d.loc[mine, "state"] = np.where(d.recordings_counted[mine] >= 2, "answer", "fewer than two recordings that count")
    d.loc[d.state != "answer", ["with_a_whale", "with_a_whale_by_both_models_too"]] = np.nan
    day = pd.to_datetime(d.date_utc)
    minutes = (day - day.dt.to_period("Q").dt.start_time).dt.total_seconds() / 60
    d.insert(2, "recordings_scheduled", ((minutes + 1440 - 1) // 520 - (minutes - 1) // 520).astype(int))  # how many of the grid fall on this day, sound or not
    return d.assign(percent_with_a_whale=100 * d.with_a_whale / d.recordings_counted)


def by_month(d):
    """Every month from the first to the last, also those without an answer. Three shares that are not the same: of all recordings, of the recordings of a day and then the mean of the days, and of the days with a whale in any recording"""
    k = d[d.state == "answer"]
    k = k.assign(month=k.date_utc.str[:7], days=1, days_with_a_whale=(k.with_a_whale > 0).astype(int))
    whole = ["days", "recordings_counted", "knocking", "with_a_whale", "with_a_whale_by_both_models_too", "days_with_a_whale"]
    m = k.groupby("month")[whole].sum()
    m["percent_mean_of_the_days"] = k.groupby("month").percent_with_a_whale.mean()
    m["percent_of_recordings"], m["percent_of_days"] = 100 * m.with_a_whale / m.recordings_counted, 100 * m.days_with_a_whale / m.days
    m = m.reindex(sorted(set(d.date_utc.str[:7]))).rename_axis("month").reset_index()
    m[whole] = m[whole].astype("Int64")
    return m


def summaries(t):
    """days.csv and months.csv from the recordings"""
    d = by_day(t, pd.read_csv(HERE / "archive.csv"))
    m = by_month(d)
    whole = ["recordings_read", "recordings_counted", "knocking", "with_a_whale", "with_a_whale_by_both_models_too"]
    d[whole] = d[whole].astype("Int64")
    return d.round(dict(percent_with_a_whale=1)), m.round(1)


def trains(t, out):
    """A row for each train of clicks that passes as a sperm whale, also where the station knocks. The seconds count from the first sample, gaps in the file not added"""
    rows = []
    for r in t[t.trains > 0].itertuples():
        z = np.load(out / f"{r.date}T{r.time[:5].replace(':', '')}.npz")
        assert z["train"].max() + 1 == r.trains
        for k in range(r.trains):
            at = z["sample"][z["train"] == k] / pilot.FS
            rows.append((r.begin_utc, r.state, k + 1, round(at[0], 2), round(at[-1], 2), len(at), round(float(np.median(np.diff(at))), 3)))
    return pd.DataFrame(rows, columns=["begin_utc", "state", "train", "first_click_s", "last_click_s", "clicks", "middle_gap_s"])


def table(out, buoy):
    q, pins = pd.read_csv(HERE / "grid.csv"), pinned(HERE / "grid.csv")
    rows = [pd.read_csv(out / f"{r.date}T{r.time[:5].replace(':', '')}.csv") for r in q.itertuples()]  # stops if one is missing
    assert all(len(x) == 1 and x.sha256[0] == pins[f] for x, f in zip(rows, q.file)), "a row of OUT is not from the file of the list"
    t = pd.concat([q, pd.concat(rows, ignore_index=True)], axis=1)
    read = t.state != OTHER
    assert t.state.isin(["usable", "knocking", "short", "ping not found", OTHER]).all() and t[read][["train", "knocks", "clicks", "trains", "floor_db"]].notna().all(axis=None), "an answer is missing"
    t["counts"] = t.state.isin(["usable", "knocking"]).astype(int)
    t["whale"] = np.where(t.counts == 1, ((t.state == "usable") & (t.train == 1)).astype(int), np.nan)
    t["included_in_day"] = t.counts * (t.groupby("date").counts.transform("sum") >= 2)
    t = t.merge(reviewed(), how="left", on=["date", "time"]).rename(columns=dict(zip("ab", MODELS)))
    assert (t.yes.isna() | (t.yes == t.whale)).all(), "a model has seen it as something else than what it is now"
    begin = pd.to_datetime(t.date + " " + t.time).dt.tz_localize("UTC")
    t["begin_utc"], t["date_utc"], t["oregon_date"] = begin.dt.strftime("%Y-%m-%dT%H:%M:%SZ"), t.date, begin.dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m-%d")
    t["sun_deg"] = sun(begin).round(1)
    t["deployment"], t["hydrophone"] = zip(*(DEPLOYMENTS[max(s for s in DEPLOYMENTS if s <= d)] for d in t.date))
    middle = pd.DatetimeIndex(begin.dt.tz_localize(None) + pd.Timedelta(seconds=150))
    for name, years in WIND.items():
        w = weather.buoy(buoy, years, name)
        at = w.index.get_indexer(middle, method="nearest", tolerance=pd.Timedelta("30min"))
        t[f"wind_{name}_m_s"] = np.where(at >= 0, w.to_numpy()[at], np.nan)
        t[f"wind_{name}_min"] = np.where(at >= 0, (w.index[at] - middle) / pd.Timedelta("1min"), np.nan)
    t["read_before_for"], t["other_recordings_of_the_day_read_for"] = before(t)
    t[WHOLE] = t[WHOLE].astype("Int64")
    save(trains(t, out), "trains.csv")
    t = t.rename(columns={"back": "packets_out_of_time"})[COLUMNS]
    save(t, "recordings.csv")
    for name, k in zip(("days.csv", "months.csv"), summaries(t)):
        save(k, name)
    said(t)
    for name in ("slots", "winter"):  # the same recordings, read twice
        old = pd.read_csv(HERE.parent / "oregon-seasons" / f"{name}-files.csv").assign(begin_utc=lambda v: v.date + "T" + v.time + "Z").merge(t, on="begin_utc", suffixes=("_then", ""))
        print(f"{name}: {len(old)} recordings of the grid were read in this count, another answer now in {int(((old.train * (1 - old.knocks_then)) != old.whale.fillna(-1)).sum())}")


def said(t):
    """What the page says of the recordings and of the two models"""
    print(t.state.value_counts().to_string())
    word = judges.ANSWERS[0]
    odd = (t.knocks == 1) | (t.clicks >= pilot.DENSE)
    for name, k in (("with a whale by the rule", t.whale == 1), ("without one, no train and few clicks", (t.whale == 0) & ~odd), ("without one, although there is knocking or many clicks", (t.whale == 0) & odd)):
        a, b = (t[m][k & t[m].notna()] == word for m in MODELS)
        print(f"{name}: {k.sum()} recordings, seen by both models {len(a)}, both say sperm whale {(a & b).sum()}, one of them {(a ^ b).sum()}")


def again():
    """The two summaries once more, from the table that is here"""
    t = pd.read_csv(HERE / "recordings.csv")
    assert not t.begin_utc.duplicated().any() and t[list(MODELS)][t.whale == 1].isin(judges.ANSWERS).all(axis=None), "a recording stands there twice, or a whale has not been seen by both models"
    for name, k in zip(("days.csv", "months.csv"), summaries(t)):
        assert k.to_csv(index=False) == (HERE / name).read_text(), f"{name} is not what recordings.csv gives"
        print(name, "is what recordings.csv gives:", len(k), "rows")
    print(pd.read_csv(HERE / "days.csv").state.value_counts().to_string())
    said(t)
    k = pd.read_csv(HERE / "trains.csv").groupby("begin_utc").size()
    assert (t.set_index("begin_utc").trains.fillna(0).sub(k, fill_value=0) == 0).all(), "trains.csv has another number of trains"


def one(begin, folder):
    """The 20 seconds with most clicks of the loudest train, a triangle over each of them, or with most of the 40 loudest sounds if there is no train"""
    import types

    import scipy.signal
    from fetch import known
    from scipy.io import wavfile

    q, folder = pd.read_csv(HERE / "grid.csv"), outside(folder)
    r = q[q.date + "T" + q.time.str[:8] + "Z" == str(begin)].iloc[0]
    stem = f"{r.date}T{r.time[:5].replace(':', '')}"
    folder.mkdir(parents=True, exist_ok=True)
    sound = known(HERE / "grid.csv", folder, r)
    row = measure.one(sound, folder, stem)
    x, yes = pilot.read(sound)[0], int(row["train"] and not row["knocks"])
    clicks, start = judges.shown(x, types.SimpleNamespace(yes=yes, date=r.date, time=r.time), folder)
    judges.picture(x, clicks, start, folder / f"{stem}.png", mark=True)
    y = scipy.signal.sosfiltfilt(scipy.signal.butter(4, (1500, 15000), "band", fs=pilot.FS, output="sos"), x[int(start * pilot.FS) : int((start + judges.PIECE) * pilot.FS)])[::2]
    wavfile.write(folder / f"{stem}.wav", pilot.FS // 2, (0.9 * 32767 * y / np.abs(y).max()).astype("i2"))
    print(f"{begin}: the program says {yes}. Written into {folder}: {stem}.png and {stem}.wav, 20 seconds from second {start:.1f}, with {len(clicks)} of the sounds marked")


def wind(buoy):
    """NOAA's files, each held against its SHA-256 when it is read"""
    import urllib.request

    outside(buoy).mkdir(parents=True, exist_ok=True)
    for name, years in WIND.items():
        for year in years:
            file = f"{name}h{year}.txt.gz"
            if not (buoy / file).exists():
                urllib.request.urlretrieve(f"https://www.ndbc.noaa.gov/data/historical/stdmet/{file}", buoy / file)
            print(file)


if __name__ == "__main__":
    todo = {
        "again": again,
        "one": one,
        "wind": wind,
        "run": lambda raw, out, k=0, n=1: run(raw, out, str(k), str(n)),
        "table": table,
        "draw": draw,
        "judged": lambda out, a, b: judges.answers(out, a, b, "key-days.csv", "days-judged.csv"),
        "alike": alike,
        "told": told,
    }
    todo[sys.argv[1]](*map(pathlib.Path, sys.argv[2:]))
