"""Puts the climate index of 16 to 31 December right in the two files of the climate study, and marks the days that nobody labelled.

  python3 mend.py DAILY NOAA    DAILY is the folder with the two files (doi 10.5061/dryad.3n5tb2rq4), NOAA a folder with
                                meiv2.data (https://psl.noaa.gov/enso/mei/data/meiv2.data) and
                                pdo.txt (https://www.ncei.noaa.gov/pub/data/cmb/ersst/v5/index/ersst.v5.pdo.dat)
                                Writes days-mended.csv

An ENSO value stands for two months, December and January together, and the files hold it from 16 December to 15 January. In the file for Hawaii the days 16 to 31 December have the value of the January before.
In the file for Manawai ENSO is right, but PDO and NPGO, which go by the calendar month, are those of the December after. The right values stand in the same files, a few days on or back."""

import pathlib
import sys
import numpy as np
import pandas as pd


def monthly(path):
    rows = [x.split() for x in open(path)]
    return {(int(x[0]), m): float(v) for x in rows if len(x) >= 13 and x[0].isdigit() for m, v in enumerate(x[1:13], 1)}


daily, noaa = map(pathlib.Path, sys.argv[1:3])
mei, pdo = monthly(noaa / "meiv2.data"), monthly(noaa / "pdo.txt")
nobody = set(map(tuple, pd.read_csv("days.csv").itertuples(index=False)))
out = []
for site in ("Hawaii", "Manawai"):
    d = pd.read_csv(daily / f"{site}_counts_finalData.csv")
    d.insert(0, "site", site)
    date = pd.Timestamp("1970-01-01") + pd.to_timedelta(d.day - 719529, unit="D")
    year, month, late = date.dt.year, date.dt.month, (date.dt.month == 12) & (date.dt.day >= 16)
    season = date + pd.to_timedelta(np.where(date.dt.day >= 16, 20, 0), unit="D")  # from the 16th on the value of the next month
    e, p = np.array([mei[x.year, x.month] for x in season]), np.array([pdo[x.year, x.month] for x in date])
    before, after = np.array([mei[x.year, 1] for x in date]), np.array([pdo[x.year + 1, x.month] for x in date])
    print(f"{site}: {len(d)} days, {late.sum()} of them 16 to 31 December. Largest difference to the series of NOAA:")
    print(f"   ENSO, other days {abs(d.enso - e)[~late].max():.2f}. 16 to 31 December {abs(d.enso - e)[late].max():.2f}, to the January before {abs(d.enso - before)[late].max():.2f}")
    print(f"   PDO, other days {abs(d.pdo - p)[~late].max():.2f}. 16 to 31 December {abs(d.pdo - p)[late].max():.2f}, to the December after {abs(d.pdo - after)[late].max():.2f}")
    for y in sorted(set(year[late])):
        q = late & (year == y)
        good = (year == y + 1) & (month == 1) & (date.dt.day <= 15) if site == "Hawaii" else (year == y) & (month == 12) & ~late
        for v in ["enso"] if site == "Hawaii" else ["pdo", "npgo"]:
            (was,), (right,) = d.loc[q, v].unique(), d.loc[good, v].unique()
            print(f"   {y}, {q.sum()} days: {v} {was:.2f}, right {right:.2f}")
            d.loc[q, v] = right
    print(f"   mended: ENSO {abs(d.enso - e).max():.2f}, PDO {abs(d.pdo - p).max():.2f}")
    d.insert(2, "date", date.dt.strftime("%Y-%m-%d"))
    number = d.dep.str.extract(r"(\d+)")[0].astype(int)
    d.insert(4, "labels", ["none" if site == "Hawaii" and k in nobody else "ok" for k in zip(number, d.date)])
    out.append(d)
a = pd.concat(out)
a.to_csv("days-mended.csv", index=False, float_format="%.10g")
print(len(a), "days in days-mended.csv, without labels", (a.labels == "none").sum())
