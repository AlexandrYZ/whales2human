"""Were the empty weeks of the Hawaiian table searched at all? The labels behind it, one file for each deployment and class, also hold a class for noise and sperm whales.

  python3 labels.py get FOLDER NAME [NAME ...]    fetches the files of deployments, H28 or A05, from the open copy at https://zenodo.org/records/6462487 (Dryad 10.5061/dryad.8pk0p2npb, CC0)
  python3 labels.py score FOLDER                  the rule of the addendum in plan.md

Of each file only the start of each five-minute bin is read (tInt, days since year 0, universal time). Class 11 is noise of ships and echo sounders, and sperm whales."""

import json
import pathlib
import re
import sys
import urllib.request
import h5py
import numpy as np
import pandas as pd
from hawaii import DAY, DEPLOYMENTS, HERE

RECORD = "https://zenodo.org/api/records/6462487"
NAMES = re.compile(r"(HAWAII|Hawaii_K|Hawaii|HI|KAUAI|Kauai_A)_?(\d\d)_cbins_class([\d_]+)\.mat")


def files():
    """{(H or A and number, class): (name, address)}"""
    out = {}
    for f in json.load(urllib.request.urlopen(RECORD, timeout=60))["files"]:
        if m := NAMES.fullmatch(f["key"]):
            out[("A" if m[1].lower().startswith("kauai") else "H") + m[2], m[3]] = f["key"], f["links"]["self"]
    return out


def get(folder, names):
    for (name, kind), (key, link) in sorted(files().items()):
        path = pathlib.Path(folder) / f"{name}-{kind}.mat"
        if name in names and not path.exists():
            path.write_bytes(urllib.request.urlopen(link, timeout=600).read())
            print(name, kind, key, path.stat().st_size, flush=True)


def starts(path):
    """the start of every bin in a file, in universal time"""
    with h5py.File(path) as f:
        t = np.array(f["tInt"])
    t = np.atleast_2d(t)
    t = t[:, 0] if t.shape[1] == 2 else t[0]
    return pd.DatetimeIndex(pd.Timestamp("1970-01-01") + pd.to_timedelta(t - 719529, unit="D")).round("s")


def score(folder):
    s = pd.read_csv(HERE / "silences.csv", parse_dates=["first_utc", "last_utc"])
    s = s[(s.source == "S2808H") & (s.deployment != "16")]
    for r in s.itertuples():
        name = ("H" if r.site == "Hawaii" else "A") + r.deployment.zfill(2)
        d = DEPLOYMENTS[(DEPLOYMENTS.site == r.site) & (DEPLOYMENTS.number == int(r.deployment))].iloc[0]
        kinds = {p.stem.split("-", 1)[1]: starts(p) for p in sorted(pathlib.Path(folder).glob(f"{name}-*.mat"))}
        every = pd.date_range(d["first"], d["last"])
        at = (every >= r.first_utc.normalize()) & (every <= r.last_utc.normalize())
        beside = (every < r.first_utc.normalize() - DAY) | (every > r.last_utc.normalize() + DAY)
        noise = kinds["11"].normalize().value_counts().reindex(every, fill_value=0).to_numpy()
        other = sum(kinds[k].normalize().value_counts().reindex(every, fill_value=0).to_numpy() for k in kinds if k != "11")
        a, b = (noise[at] > 0).mean(), (noise[beside] > 0).mean()
        say = "the weeks were searched" if a >= b / 2 else "no trace of a search" if a < b / 10 else "cannot tell"
        print(
            f"{name}, {r.first_utc.date()} to {r.last_utc.date()}: class 11 on {(noise[at] > 0).sum()} of {at.sum()} days ({a:.0%}), on other days {(noise[beside] > 0).sum()} of {beside.sum()} ({b:.0%}): {say}."
            f" Bins a day of class 11 {noise[at].mean():.1f} and {noise[beside].mean():.1f}, of the eight kinds {other[at].mean():.1f} and {other[beside].mean():.1f}"
        )


if __name__ == "__main__":
    what, folder, *names = sys.argv[1:]
    get(folder, names) if what == "get" else score(folder)
