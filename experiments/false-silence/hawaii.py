"""The open Hawaiian table (S2808H, Dryad 10.5061/dryad.v15dv4209) and the stretches in which it is all but empty.

  python3 hawaii.py FOLDER     FOLDER holds Hawaii_allCounts.csv, Kauai_allCounts.csv, Manawai_allCounts.csv of https://zenodo.org/records/7450093

The rule looks at nothing but the table: ten whole days (24 hours each, by universal time) or more in a row with at most 4 hours of any kind, in a deployment whose middle day has 7 or more"""

import pathlib
import sys
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
KINDS = {
    "Pc": "false killer whale",
    "Sb": "rough-toothed dolphin",
    "Gm": "short-finned pilot whale",
    "St": "stenellids",
    "Tt_Pe": "bottlenose dolphin and melon-headed whale",
    "Md": "Blainville's beaked whale",
    "Zc": "goose-beaked whale",
    "Ko": "Kogia",
}
DEPLOYMENTS = pd.read_csv(HERE / "deployments.csv", parse_dates=["first", "last"])
DAY = pd.Timedelta("1D")


def table(folder, site):
    """one row for each row of the file: t is universal time (the file runs on Hawaiian time, 10 hours behind), any tells whether a kind was marked. The hours in the file are days since year 0"""
    d = pd.read_csv(pathlib.Path(folder) / f"{site}_allCounts.csv")
    d["t"] = (pd.Timestamp("1970-01-01") + pd.to_timedelta((d.hours - 719529).round(5), unit="D")).dt.round("h") + pd.Timedelta("10h")
    d["any"] = d[[f"{k}_counts" for k in KINDS]].sum(axis=1) > 0
    return d


def days(d, first, last):
    """hours with any kind on each whole day of a deployment"""
    x = d[(d.t >= first) & (d.t < last + DAY)]
    g = x.groupby(x.t.dt.floor("D")).agg(n=("t", "nunique"), heard=("any", "sum"))
    return g.heard[g.n == 24]


def stretches(folder, least=10, most=4, usual=7):
    out = []
    for r in DEPLOYMENTS.itertuples():
        h = days(table(folder, r.site), r.first, r.last)
        low = h[h <= most]
        for _, v in low.groupby((low.index.to_series().diff() != DAY).cumsum()):
            if len(v) >= least:
                out.append(dict(site=r.site, number=r.number, first=v.index[0], last=v.index[-1], days=len(v), hours_heard=int(v.sum()), middle=h.median(), counts=h.median() >= usual))
    return pd.DataFrame(out)


if __name__ == "__main__":
    s = stretches(sys.argv[1])
    print(s[s.counts].drop(columns="counts").to_string(index=False))
    print(int(s[s.counts].days.sum()), "days,", int(s[s.counts].hours_heard.sum()), "hours with a kind in them; left out", int((~s.counts).sum()), "in deployments that are quiet as a whole")
    for r in DEPLOYMENTS.itertuples():
        h = days(table(sys.argv[1], r.site), r.first, r.last)
        print(f"{r.site} {r.number}, {len(h)} whole days, middle {h.median():.0f} hours, hours a day:", " ".join(str(int(v)) for v in h))
