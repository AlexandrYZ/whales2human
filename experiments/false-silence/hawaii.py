"""The open Hawaiian table (S2808H, Dryad 10.5061/dryad.v15dv4209) and the stretches in which it is all but empty.

  python3 hawaii.py FOLDER            FOLDER holds Hawaii_allCounts.csv, Kauai_allCounts.csv, Manawai_allCounts.csv of https://zenodo.org/records/7450093
  python3 hawaii.py FOLDER changes    what the mended columns and leaving out the rows of silences.csv do off Hawaii Island

The rule looks at nothing but the table: ten whole days (24 hours each, by universal time) or more in a row with at most 4 hours of any kind on each, in a deployment whose middle day has 7 or more"""

import pathlib
import sys
import numpy as np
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


def rows(t, site):
    """{deployment: its rows in the table}. Recorder 16 went on until 3 April 2014, 15:00, when 17 was there already. Its row comes first"""
    out, first, last = {}, ~t.t.duplicated(keep="first").to_numpy(), ~t.t.duplicated(keep="last").to_numpy()
    for d in DEPLOYMENTS[DEPLOYMENTS.site == site].itertuples():
        x = ((t.t >= d.first) & (t.t < d.last + DAY)).to_numpy()
        if (site, d.number) == ("Hawaii", 16):
            x = x & first & (t.t < "2014-04-03 16:00").to_numpy()
        elif (site, d.number) == ("Hawaii", 17):
            x = x & last
        out[d.number] = np.flatnonzero(x)
    assert sorted(np.concatenate(list(out.values()))) == list(range(len(t)))  # each row belongs to one deployment
    return out


def days(x):
    """hours with any kind on each whole day of a deployment, from its rows"""
    g = x.groupby(x.t.dt.floor("D")).agg(n=("t", "nunique"), heard=("any", "sum"))
    return g.heard[g.n == 24]


def stretches(folder, least=10, most=4, usual=7):
    out = []
    for r in DEPLOYMENTS.itertuples():
        d = table(folder, r.site)
        h = days(d.iloc[rows(d, r.site)[r.number]])
        low = h[h <= most]
        for _, v in low.groupby((low.index.to_series().diff() != DAY).cumsum()):
            if len(v) >= least:
                out.append(dict(site=r.site, number=r.number, first=v.index[0], last=v.index[-1], days=len(v), hours_heard=int(v.sum()), middle=h.median(), counts=h.median() >= usual))
    return pd.DataFrame(out)


def mend(d, site="Hawaii"):
    """the table with the counts of the columns that slipped at their right hours. The rows of recorder 16 after 23 March 2014, 18:00, get none"""
    r = pd.read_csv(HERE / "right-hours.csv", parse_dates=["utc"])
    r = r[(r.site == site) & ~((r.site == "Hawaii") & (r.deployment == 16) & (r.utc >= "2014-03-23 18:00"))]
    for kind, g in r.groupby("kind"):
        d[f"{kind}_counts"] = d.t.map(g.set_index("utc")["count"]).fillna(0)
    d["any"] = d[[f"{k}_counts" for k in KINDS]].sum(axis=1) > 0
    return d


def silent(d, site="Hawaii"):
    """the rows that silences.csv names"""
    out = pd.Series(False, index=d.index)
    s = pd.read_csv(HERE / "silences.csv", parse_dates=["first_utc", "last_utc"])
    for b in s[(s.source == "S2808H") & (s.site == site)].itertuples():
        x = d.t.between(b.first_utc, b.last_utc)
        out |= x & (d.duplicated("t", keep="last") | (d.t < "2014-03-25")) if b.deployment == "16" else x
    return out


def changes(folder):
    """shares of hours with any kind, by Hawaiian time"""
    d = table(folder, "Hawaii")
    out, before = silent(d), d["any"].copy()
    after = mend(d)["any"]
    local = d.t - pd.Timedelta("10h")
    print(int(out.sum()), "of", len(d), f"rows left out, {out.mean():.1%}. Hours that stand twice: {int(d.duplicated('t').sum())} before, {int(d[~out].duplicated('t').sum())} after")
    for name, k in (("month", local.dt.month), ("year", local.dt.year)):
        share = {"as published": before.groupby(k).mean(), "columns mended": after.groupby(k).mean(), "and the list left out": after[~out].groupby(k[~out]).mean()}
        print((100 * pd.DataFrame(share)).round(1).rename_axis(name).T.to_string())
    for site in ("Hawaii", "Kauai", "Manawai"):
        m = table(folder, site)[[f"{k}_counts" for k in KINDS]].max(axis=1)
        print(site, "rows with a count above 12:", int((m > 12).sum()), "largest", m.max())


if __name__ == "__main__":
    if sys.argv[2:] == ["changes"]:
        sys.exit(changes(sys.argv[1]))
    s = stretches(sys.argv[1])
    print(s[s.counts].drop(columns="counts").to_string(index=False))
    print(int(s[s.counts].days.sum()), "days,", int(s[s.counts].hours_heard.sum()), "hours with a kind in them; left out", int((~s.counts).sum()), "in deployments that are quiet as a whole")
    for r in DEPLOYMENTS.itertuples():
        d = table(sys.argv[1], r.site)
        h = days(d.iloc[rows(d, r.site)[r.number]])
        print(f"{r.site} {r.number}, {len(h)} whole days, middle {h.median():.0f} hours, hours a day:", " ".join(str(int(v)) for v in h))
