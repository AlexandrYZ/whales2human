"""Which days of the climate study's file for Hawaii has nobody labelled?

  python3 days.py HOURS DAILY      HOURS is hawaii-hours.csv.gz (experiments/false-silence), DAILY the folder with Hawaii_counts_finalData.csv and Manawai_counts_finalData.csv
                                   (doi 10.5061/dryad.3n5tb2rq4, copy: zenodo.org/records/10023165). Writes days.csv

A day of the file is a day of Hawaiian time. It is listed if it has zero for all eight classes and no hour of it has a label of any of the eleven classes."""

import pathlib
import sys
import pandas as pd

CLASS = {"Md": "class1", "Zc": "class2", "Pc": "class3", "Sb": "class4", "Gm": "class5_6", "St": "class7_8", "Tt_Pe": "class9", "Ko": "class10"}
SLIPPED = {"Hawaii": ["Pc", "Sb", "Tt_Pe", "Zc", "Ko"], "Manawai": ["Pc", "Ko"]}
hours = pd.read_csv(sys.argv[1], parse_dates=["utc"])
hours["date"] = (hours.utc - pd.Timedelta(hours=10)).dt.normalize()

for site in ("Hawaii", "Manawai"):
    d = pd.read_csv(pathlib.Path(sys.argv[2]) / f"{site}_counts_finalData.csv")
    d["date"], d["deployment"] = pd.Timestamp("1970-01-01") + pd.to_timedelta(d.day - 719529, unit="D"), d.dep.str.extract(r"(\d+)")[0].astype(int)
    h = hours[hours.site == site]
    g = h.groupby(["deployment", "date"]).agg(hours=("utc", "size"), silent=("effort", lambda x: (x == "no labels").sum()))
    marked = h.groupby(["deployment", "date"])[[*CLASS, *(f"{k}_as_released" for k in SLIPPED[site])]].max() > 0
    d = d.merge(g.join(marked), on=["deployment", "date"], how="left", validate="1:1")
    assert d.hours.notna().all()
    none, zero = d.silent == d.hours, (d[list(CLASS.values())] == 0).all(axis=1)
    out = d[none & zero]
    print(f"{site}: {len(d)} days. Zero for all eight classes {zero.sum()}, of these without any label {len(out)}")
    if len(out):
        for n, x in out.groupby("deployment"):
            print(f"   Hawaii {n}: {x.date.min():%Y-%m-%d} to {x.date.max():%Y-%m-%d}, {len(x)} days, ENSO index {x.enso.min():.2f} to {x.enso.max():.2f}")
        warm = d.enso > 0
        print(f"   days with an ENSO index above 0: {warm.sum()}, of these without any label {(warm & none & zero).sum()}. At or below 0: {(~warm).sum()} and {(~warm & none & zero).sum()}")
        print(f"   days with an ENSO index above 1: {(d.enso > 1).sum()} and {((d.enso > 1) & none & zero).sum()}")
        out[["deployment", "date"]].to_csv("days.csv", index=False)
    a = b = 0
    for k in SLIPPED[site]:
        heard, differ = d[CLASS[k]] > 0, d[k] != d[f"{k}_as_released"]
        a, b = a + (heard == d[k])[differ].sum(), b + (heard == d[f"{k}_as_released"])[differ].sum()
    print(f"   days and classes on which the mended and the released hours disagree: {a + b}. The daily file agrees with the mended on {a}, with the released on {b}")
