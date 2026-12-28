"""Do sperm whales go with the warm front of the year, or with the calendar? See plan.md

  python3 front.py line SST...   the latitude of 18 degrees at the surface, mean over 180 to 160 W, month by month, from tables of ERDDAP -> front.csv
  python3 front.py old IN        the 73 months of the paper in the Gulf of Alaska, known before the plan
  python3 front.py count IN      the two counts of the plan
  python3 front.py beside IN     what is told beside them

IN holds presence.csv, NPTZ_monthly_new.csv, NPTZ_monthly_goa_new.csv and goa_perc.csv of github.com/woestreich/cachalot_seasonal (commit 3b83f194c4), and AllSites_HourlyBinaryData.csv
(doi 10.5061/dryad.4tmpg4fg2). inputs.sha256 has what we used."""

import pathlib
import sys
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent


def name(year, month):
    return [f"{int(y)}-{int(m):02d}" for y, m in zip(year, month)]


def line(files):
    def north(lat, sst):
        d = sst - 18
        k = np.flatnonzero((d[:-1] >= 0) & (d[1:] < 0))[-1]
        return lat[k] + (lat[k + 1] - lat[k]) * d[k] / (d[k] - d[k + 1])

    out = {}
    for f in files:
        d = pd.read_csv(f, skiprows=[1])
        d["longitude"] %= 360
        d = d[d.longitude.between(180, 200)]
        d["month"] = pd.to_datetime(d.time).dt.strftime("%Y-%m")
        out[pathlib.Path(f).stem] = {m: np.mean([north(p.index.to_numpy(float), p[c].to_numpy(float)) for c in p]) for m, g in d.groupby("month") for p in [g.pivot(index="latitude", columns="longitude", values=d.columns[-2])]}
    pd.DataFrame(out).sort_index().round(3).to_csv(HERE / "front.csv", index_label="month")


def series(folder):
    """the whales by month, and the front as the authors have it"""
    folder = pathlib.Path(folder)
    p = pd.read_csv(folder / "presence.csv")
    california = 100 * p.groupby(name(p.year, p.month)).yn.mean()
    h = pd.read_csv(folder / "AllSites_HourlyBinaryData.csv")
    h["month"] = pd.to_datetime(h.tbin, format="mixed").dt.strftime("%Y-%m")
    share = lambda d: 100 * d.groupby("month").PreAbs.sum() / (d.groupby("month").Effort_Sec.agg(lambda x: x.clip(upper=3600).sum()) / 3600)
    g = pd.read_csv(folder / "goa_perc.csv", encoding="utf-8-sig").dropna(subset=["perc"])
    old = pd.Series(g.perc.to_numpy(float), index=name(g.year, g.month))
    whales = {"California": california, "Gulf of Alaska, slope": share(h[h.Site == "CB"]), "Gulf of Alaska, all sites": share(h[h.Region == "GOA"]), "Gulf of Alaska, the paper": old}
    theirs = pd.concat([pd.Series(d.nptz_lat.to_numpy(float), index=name(d.year, d.month)) for d in (pd.read_csv(folder / f, encoding="utf-8-sig") for f in ("NPTZ_monthly_new.csv", "NPTZ_monthly_goa_new.csv"))])
    return whales, theirs


def usual(x):
    """a month minus the mean of all months of the same name"""
    return x - x.groupby(x.index.str[5:]).transform("mean")


def moved(front, months, years=0, before=0):
    """the front of these months, moved by whole years, or that of some months before"""
    p = pd.PeriodIndex(months, freq="M") + 12 * years - before
    return pd.Series(front.reindex(p.strftime("%Y-%m")).to_numpy(), index=months)


def r(whales, front):
    return usual(whales).corr(usual(front))


def others(whales, front, sign, before=0):
    """r in the right years, and how many of the other years have one at least as far in the expected direction"""
    all_ = {}
    for y in range(-80, 81):
        f = moved(front, whales.index, y, before)
        if f.notna().all():
            all_[y] = r(whales, f)
    wrong = {y: v for y, v in all_.items() if abs(y) > 1}
    return all_[0], sum(sign * v >= sign * all_[0] for v in wrong.values()), len(wrong), min(wrong), max(wrong)


def tell(place, whales, front, sign, before=0):
    v, n, of, first, last = others(whales, front, sign, before)
    print(f"{place}: {len(whales)} months, r as they are {whales.corr(moved(front, whales.index, 0, before)):+.2f}, without the usual season {v:+.2f}, expected {'more' if sign > 0 else 'less'} than 0. As far that way {n} of {of} other years ({n / of:.0%}), moved by {first} to {last}")


SIGN = {"California": -1, "Gulf of Alaska, slope": 1, "Gulf of Alaska, all sites": 1, "Gulf of Alaska, the paper": 1}

if __name__ == "__main__":
    if sys.argv[1] == "line":
        line(sys.argv[2:])
        sys.exit()
    fronts = pd.read_csv(HERE / "front.csv", index_col="month")
    whales, theirs = series(sys.argv[2])
    if sys.argv[1] == "old":
        tell("Gulf of Alaska, the paper", whales["Gulf of Alaska, the paper"], fronts.ersst, 1)
        x = whales["Gulf of Alaska, the paper"]
        print(f"   with the authors' own front {r(x, theirs.reindex(x.index)):+.2f}, as they are {x.corr(theirs.reindex(x.index)):+.2f}")
    if sys.argv[1] == "count":
        for place in ("California", "Gulf of Alaska, slope"):
            tell(place, whales[place], fronts.ersst, SIGN[place])
