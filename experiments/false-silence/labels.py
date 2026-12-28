"""Were the empty weeks of the Hawaiian table searched at all? The labels behind it, one file for each deployment and class, also hold a class for noise and sperm whales.

  python3 labels.py get FOLDER                    fetches the start of every bin with a label, 328 files, from the open copy at https://zenodo.org/records/6462487 (Dryad 10.5061/dryad.8pk0p2npb, CC0)
  python3 labels.py score FOLDER                  the rule of the addendum in plan.md
  python3 labels.py days FOLDER TABLES            writes searched.csv: for each day of each deployment the bins with noise and the hours with a kind, and prints the runs of days without noise

The files hold 2.6 GB. Read are only their times (tInt, days since year 0, universal time), some 200 MB of traffic. Class 11 is noise of ships and echo sounders, and sperm whales."""

import concurrent.futures as cf
import io
import json
import pathlib
import re
import sys
import h5py
import numpy as np
import pandas as pd
from hawaii import DAY, DEPLOYMENTS, HERE, table
from sound import get as web

RECORD = "https://zenodo.org/api/records/6462487"
NAMES = re.compile(r"(HAWAII|Hawaii_K|Hawaii|HI|KAUAI|Kauai_A|PHR_A|PHR)_?(\d\d)A?_cbins_class([\d_]+)\.mat")
LETTERS = {"Hawaii": "H", "Kauai": "A", "Manawai": "P"}  # Manawai is Pearl and Hermes Reef, PHR


def archive():
    """{name of a file: (address, size)}"""
    return {f["key"]: (f["links"]["self"], f["size"]) for f in json.loads(web(RECORD))["files"] if NAMES.fullmatch(f["key"])}


def files(folder):
    """{(H, A or P and number, class): file}. A kind that was never found in a deployment has no file"""
    all_ = {m: p for p in pathlib.Path(folder).glob("*.mat") if (m := NAMES.fullmatch(p.name))}
    if len(all_) != 328:
        raise SystemExit(f"{len(all_)} of 328 files, first: python3 labels.py get {folder}")
    return {({"h": "H", "k": "A", "p": "P"}[m[1][0].lower()] + m[2], m[3]): p for m, p in all_.items()}


class Far(io.RawIOBase):
    """a file of the archive that is read where it is asked for"""

    def __init__(self, link, size):
        self.link, self.size, self.at = link, size, 0

    def readable(self):
        return True

    seekable = readable

    def tell(self):
        return self.at

    def seek(self, offset, whence=0):
        self.at = (0, self.at, self.size)[whence] + offset
        return self.at

    def readinto(self, b):
        n = min(len(b), self.size - self.at)
        if n > 0:
            b[:n] = web(self.link, (self.at, self.at + n))
            self.at += n
        return max(n, 0)


def far(link, size):
    return h5py.File(io.BufferedReader(Far(link, size), 1 << 18))


def one(job):
    path, (link, size) = job
    if not path.exists():
        part = path.with_suffix(".part")
        with far(link, size) as f, h5py.File(part, "w") as g:
            f.copy("tInt", g)
        part.rename(path)
    return path.name


def get(folder):
    with cf.ProcessPoolExecutor(3) as pool:  # processes, because h5py reads one file at a time
        for name in pool.map(one, [(pathlib.Path(folder) / k, f) for k, f in sorted(archive().items())]):
            print(name, flush=True)


def starts(path):
    """the start of every bin in a file, in universal time"""
    with h5py.File(path) as f:
        t = np.array(f["tInt"][0]) if "MATLAB_empty" not in f["tInt"].attrs else np.zeros(0)  # starts, then ends
    return pd.DatetimeIndex(pd.Timestamp("1970-01-01") + pd.to_timedelta(t - 719529, unit="D")).round("s")


def score(folder):
    s = pd.read_csv(HERE / "silences.csv", parse_dates=["first_utc", "last_utc"])
    s = s[(s.source == "S2808H") & (s.deployment != "16")]
    for r in s.itertuples():
        name = ("H" if r.site == "Hawaii" else "A") + r.deployment.zfill(2)
        d = DEPLOYMENTS[(DEPLOYMENTS.site == r.site) & (DEPLOYMENTS.number == int(r.deployment))].iloc[0]
        kinds = {c: starts(p) for (n, c), p in files(folder).items() if n == name}
        every = pd.date_range(d["first"], d["last"])
        at = (every >= r.first_utc.normalize()) & (every <= r.last_utc.normalize())
        beside = (every < r.first_utc.normalize() - DAY) | (every > r.last_utc.normalize() + DAY)
        noise = kinds["11"].normalize().value_counts().reindex(every, fill_value=0).to_numpy()
        other = sum(kinds[k].normalize().value_counts().reindex(every, fill_value=0).to_numpy() for k in kinds if k != "11")
        a, b = (noise[at] > 0).mean(), (noise[beside] > 0).mean()
        say = "the weeks were searched" if a >= b / 2 else "no trace of a search" if a < b / 10 else "cannot tell"
        print(
            f"{name}, {r.first_utc.date()} to {r.last_utc.date()}: class 11 on {(noise[at] > 0).sum()} of {at.sum()} days ({a:.0%}), on other days {(noise[beside] > 0).sum()} of {beside.sum()} ({b:.0%}): {say}."
            f" Bins a day of class 11 {noise[at].mean():.1f} and {noise[beside].mean():.1f}, of the eight kinds {other[at].mean():.1f} and {other[beside].mean():.1f}. Days without a label of any class {(noise[at] + other[at] == 0).sum()} of {at.sum()}"
        )


def days(folder, tables):
    """the calendar of the whole table. A day is whole if the table has its 24 hours"""
    out = []
    for d in DEPLOYMENTS.itertuples():
        name = f"{LETTERS[d.site]}{d.number:02d}"
        x = table(tables, d.site)
        if (d.site, d.number) == ("Hawaii", 16):  # from 25 March 2014 its hours stand twice, first its own
            x = x.drop_duplicates("t", keep="first")
        elif (d.site, d.number) == ("Hawaii", 17):
            x = x.drop_duplicates("t", keep="last")
        x = x[(x.t >= d.first) & (x.t < d.last + DAY)]
        g = x.groupby(x.t.dt.normalize()).agg(hours=("t", "size"), marked_hours=("any", "sum"))
        noise = starts(files(folder)[name, "11"]).normalize().value_counts()
        out.append(g.assign(site=d.site, deployment=d.number, noise_bins=noise.reindex(g.index, fill_value=0)).rename_axis("day").reset_index())
    a = pd.concat(out)[["site", "deployment", "day", "hours", "noise_bins", "marked_hours"]]
    a.to_csv(HERE / "searched.csv", index=False)
    for (site, number), g in a[a.hours == 24].groupby(["site", "deployment"], sort=False):
        none = g[g.noise_bins == 0]
        runs = [v for _, v in none.groupby((none.day.diff() != DAY).cumsum())]
        long = [f"{v.day.iloc[0].date()} to {v.day.iloc[-1].date()} ({len(v)} days, {int(v.marked_hours.sum())} hours with a kind)" for v in runs if len(v) >= 3]
        print(
            f"{site} {number}: {len(g)} whole days, noise marked on {(g.noise_bins > 0).mean():.0%}, {g.noise_bins.median():.0f} bins in the middle. Three days or more without: {'; '.join(long) or 'none'}"
        )


if __name__ == "__main__":
    {"get": get, "score": score, "days": days}[sys.argv[1]](*sys.argv[2:])
