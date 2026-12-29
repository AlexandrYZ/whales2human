"""Are the trains of clicks off Monterey faster in winter than in summer?

    python3 pace.py old TABLES pace-days.csv [PROCESSES]   the years 2015 to 2022 without 2016, which was made with other settings
    python3 pace.py new TABLES new-pace.csv [PROCESSES]    the test on the days of new-days.txt, once. The rule is in plan-pace.md

TABLES is the folder data/BLED of github.com/woestreich/cachalot_seasonal, commit 3b83f194c4, or a folder with tables of the new days made with the same settings. The pace is the time from click to click: the median within a train of 20 even clicks or more, then geometric means of the trains of a day, of the days of a visit and of the visits of a season, each with one vote. Days with trains at most two days apart are one visit. It belongs to winter if most of its days with trains lie in November to April.
"""

import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

import sizes as z

HERE = pathlib.Path(__file__).resolve().parent


def one(f):
    p = z.found(z.m.load(f))[:, 2]
    return f"{f.name[5:9]}-{f.name[9:11]}-{f.name[11:13]}", len(p), round(float(np.exp(np.log(p).mean())), 3) if len(p) else None


def visits(q):
    """One row for each visit: its first day, log pace, winter"""
    here = q[q.trains > 0].sort_values("date")
    day = (pd.to_datetime(here.date) - pd.Timestamp("2015-01-01")).dt.days
    here = here.assign(visit=np.cumsum(np.r_[True, np.diff(day) > 2]), winter=here.date.str[5:7].astype(int).isin(z.WINTER), log=np.log(here.pace))
    v = here.groupby("visit").agg(first=("date", "first"), days=("date", "size"), log=("log", "mean"), winter=("winter", "mean"))
    return v.assign(winter=v.winter > 0.5)


def compare(v, title, times=10000):
    """Winter over summer, and how many of 10,000 drawings of the visits, within each season, are below 1"""
    w, s = v.log[v.winter].to_numpy(), v.log[~v.winter].to_numpy()
    r = np.random.default_rng(1230)
    d = r.choice(w, (times, len(w))).mean(axis=1) - r.choice(s, (times, len(s))).mean(axis=1)
    x = np.exp(w.mean() - s.mean())
    below = int((d < 0).sum())
    print(
        f"{title}: {len(w)} visits in winter and {len(s)} in summer, {np.exp(w.mean()):.2f} and {np.exp(s.mean()):.2f} s, winter over summer {x:.3f} (95% limits {np.exp(np.percentile(d, 2.5)):.3f} to {np.exp(np.percentile(d, 97.5)):.3f}), {below:,} of {times:,} drawings below 1"
    )
    return "held" if x < 1 and below >= 9500 else "not held" if x >= 1 else "open"


if __name__ == "__main__":
    files = z.tables(pathlib.Path(sys.argv[2]))
    if sys.argv[1] == "new":
        days = {d.replace("-", "") for d in (HERE / "new-days.txt").read_text().split()}
        files = [f for f in files if f.name[5:13] in days]
        if len(files) != len(days):
            raise SystemExit(f"{len(files)} of {len(days)} days are there, nothing is told")
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as pool:
        q = pd.DataFrame(pool.imap(one, files, chunksize=10), columns=["date", "trains", "pace"])
    q.to_csv(sys.argv[3], index=False)
    v = visits(q)
    winter = q.date.str[5:7].astype(int).isin(z.WINTER)
    print(f"{len(q):,} days, {int(q.trains.sum()):,} trains. Days with trains: {100 * (q.trains[winter] > 0).mean():.0f}% in winter, {100 * (q.trains[~winter] > 0).mean():.0f}% in summer")
    said = compare(v, "All")
    if sys.argv[1] == "new":
        print("BY THE RULE:", said)
        compare(v[v["first"] < "2025"], "Instrument until August 2024")
        compare(v[v["first"] > "2025"], "Instrument from April 2025")
        compare(pd.concat([visits(pd.read_csv(HERE / "pace-days.csv")), v]), "Old and new years together")
    else:
        compare(v[v["first"] < "2017-06-13"], "First hydrophone")
        compare(v[v["first"] >= "2017-06-13"], "Second hydrophone")
        slow = v.log > np.log(1.2)
        print(f"visits slower than 1.2 s: {(slow & v.winter).sum()} in winter, {(slow & ~v.winter).sum()} in summer")
        compare(v[~slow], "Without them")
        year = v["first"].str[:4].astype(int) - (v["first"].str[5:7].astype(int) < 5)
        for y in range(2017, 2022):
            x = v[year == y]
            print(f"   May {y} to April {y + 1}: {np.exp(x.log[x.winter].mean() - x.log[~x.winter].mean()):.2f}")
