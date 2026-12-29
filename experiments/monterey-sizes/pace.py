"""Do the sperm whales off Monterey click faster in winter than in summer?

    python3 pace.py TABLES OUT.csv [PROCESSES]

TABLES is the folder data/BLED of github.com/woestreich/cachalot_seasonal, commit 3b83f194c4 (2016 is left out, it was made with other settings), or a folder with tables of later years made with the same settings. For each day the trains of 20 even clicks or more and their pace, the time from click to click: the median within a train, then the geometric mean of the trains. Days with trains at most two days apart are one visit. OUT.csv gets the days.
"""

import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

import sizes as z

FEMALE, MALE = 0.49, 0.70  # s, tags on females and on large males (python3 sizes.py tags)


def one(f):
    p = z.found(z.m.load(f))[:, 2]
    return f"{f.name[5:9]}-{f.name[9:11]}-{f.name[11:13]}", len(p), round(float(np.exp(np.log(p).mean())), 3) if len(p) else None


def tell(q, times=10000):
    """q: date, trains, pace for every recorded day"""
    q = q.assign(day=(pd.to_datetime(q.date) - pd.Timestamp("2015-01-01")).dt.days, winter=q.date.str[5:7].astype(int).isin(z.WINTER), log=np.log(q.pace))
    here = q[q.trains > 0]
    here = here.assign(visit=np.cumsum(np.r_[True, np.diff(here.day) > 2]))
    v = here.groupby("visit").agg(log=("log", "mean"), winter=("winter", "mean"))
    w, s = v.log[v.winter > 0.5].to_numpy(), v.log[v.winter <= 0.5].to_numpy()
    r = np.random.default_rng(1230)
    a, b = (r.choice(x, (times, len(x))).mean(axis=1) for x in (w, s))
    low, high = np.exp(np.percentile(a - b, (2.5, 97.5)))
    print(f"{len(q):,} days, {len(here)} with trains, {int(q.trains.sum()):,} trains. Visits: {len(w)} in winter, {len(s)} in summer")
    print(
        f"pace: winter {np.exp(w.mean()):.2f} s, summer {np.exp(s.mean()):.2f} s, winter over summer {np.exp(w.mean() - s.mean()):.3f} (95% limits {low:.3f} to {high:.3f}), one-sided p {(a >= b).mean():.4f}"
    )
    share = here.groupby("winter").size() / q.groupby("winter").size()
    more = lambda a, b: np.exp((share[True] * a - share[False] * b) / (share[True] - share[False]))  # noqa: E731
    low, high = np.percentile(more(a, b), (2.5, 97.5))
    print(
        f"days with trains: {100 * share[True]:.1f}% in winter, {100 * share[False]:.1f}% in summer. The days that winter has more would have a pace of {more(w.mean(), s.mean()):.2f} s ({low:.2f} to {high:.2f}). Tags on females {FEMALE:.2f} s, on large males {MALE:.2f} s"
    )
    year = here.assign(year=here.date.str[:4].astype(int) - (here.date.str[5:7].astype(int) < 5)).groupby(["year", "winter"]).log.mean().unstack()
    print("winter over summer from May to April:", {f"{y}/{y + 1}": round(float(np.exp(x[True] - x[False])), 2) for y, x in year.dropna().iterrows()})


if __name__ == "__main__":
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 4) as pool:
        q = pd.DataFrame(pool.imap(one, z.tables(pathlib.Path(sys.argv[1])), chunksize=10), columns=["date", "trains", "pace"])
    q.to_csv(sys.argv[2], index=False)
    tell(q)
