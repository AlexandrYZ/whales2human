"""Do the columns of the Hawaiian table stand at the hours of the labels they were made from?

  python3 columns.py check LABELS TABLES     each column against its labels, the slip rebuilt, and the numbers of hours in the paper
  python3 columns.py right LABELS TABLES     writes right-hours.csv: the hours of the columns that slipped, from the labels
  python3 columns.py effect LABELS TABLES    what the slip does to the night, the months and the years off Hawaii Island, and what a count is made of

LABELS is the folder that `python3 labels.py get LABELS` fills, TABLES that of the three files of the table.
The slip: the columns were joined deployment by deployment in the order of the file names, and a deployment without a file for a kind was passed over. All that came after it moved up by its hours."""

import sys
import numpy as np
import pandas as pd
from hawaii import DAY, DEPLOYMENTS, HERE, KINDS, table
from labels import LETTERS, files, starts

CLASS = {"Pc": "3", "Sb": "4", "Gm": "5_6", "Tt_Pe": "9", "Md": "1", "Zc": "2", "St": "7_8", "Ko": "10"}
PAPER = {  # hours with the kind that went into the models of the paper of 2023, its Table 3
    "Hawaii": dict(Pc="141", Sb="1036", Gm="3843", Tt_Pe="678", Md="1836", Zc="234", St="17509", Ko="1612"),
    "Kauai": dict(Pc="480", Sb="4038", Gm="546", Tt_Pe="436", Md="346", Zc="<100", St="2049", Ko="170"),
    "Manawai": dict(Pc="<100", Sb="1558", Gm="358", Tt_Pe="745", Md="5343", Zc="1095", St="1233", Ko="162"),
}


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
    return out


def columns(folder, tables):
    """for each site and kind: the table's rows, the rows of each deployment, the column, the number of labels in each hour, and where the slip takes a row: from and to. Then the deployments without a file"""
    have = files(folder)
    for site, letter in LETTERS.items():
        t = table(tables, site)
        r = rows(t, site)
        order = sorted(r, key=lambda n: have[f"{letter}{n:02d}", "11"].name)
        for kind, c in CLASS.items():
            right, none = np.zeros(len(t), int), [n for n in order if (f"{letter}{n:02d}", c) not in have]
            for n in order:
                if n not in none:
                    labels = starts(have[f"{letter}{n:02d}", c]).floor("h").value_counts()
                    right[r[n]] = labels.reindex(pd.DatetimeIndex(t.t.to_numpy()[r[n]]), fill_value=0).to_numpy()
            source = np.concatenate([r[n] for n in order if n not in none])
            yield site, kind, t, r, t[f"{kind}_counts"].to_numpy(), right, (source, np.concatenate([r[n] for n in order])[: len(source)]), none


def check(folder, tables):
    paper = []
    for site, kind, t, r, v, right, (source, to), none in columns(folder, tables):
        slip = np.zeros(len(t), int)
        slip[to] = right[source]
        x, y, z = v > 0, right > 0, slip > 0
        print(f"{site:8} {KINDS[kind]:40} {x.sum():5} hours in the table, {y.sum():5} with a label, {(x & y).sum():5} the same", end="")
        print(f". Only in the table {(x & ~y).sum()}, only labels {(y & ~x).sum()}. No file of deployments {none}. With the slip rebuilt {(x != z).sum()} hours differ" if (x != y).any() else "")
        use = np.zeros(len(t), bool)
        for d in DEPLOYMENTS[(DEPLOYMENTS.site == site) & (DEPLOYMENTS.in_2023 == "yes")].itertuples():
            use[r[d.number]] = True
        use &= ~t.t.duplicated().to_numpy()
        paper.append(f"{site:8} {KINDS[kind]:40} paper {PAPER[site][kind]:>6}, labels {(y & use).sum():6}, table {(x & use).sum():6}")
    print("\nHours in the deployments of the paper, of an hour that stands twice the first row", *paper, sep="\n")


def right(folder, tables):
    out = []
    for site, kind, t, r, v, y, slip, none in columns(folder, tables):
        if none and ((v > 0) != (y > 0)).any():
            for n, i in r.items():
                k = i[y[i] > 0]
                out.append(pd.DataFrame({"site": site, "deployment": n, "kind": kind, "utc": t.t.to_numpy()[k], "labels": y[k]}))
    a = pd.concat(out).sort_values(["site", "kind", "utc"])
    a.to_csv(HERE / "right-hours.csv", index=False, date_format="%Y-%m-%d %H:%M")
    print(len(a), "hours of", a.groupby(["site", "kind"]).size().to_dict())


def effect(folder, tables):
    """hours by Hawaiian time, night is 18 to 6"""
    times = {}
    for site, kind, t, r, v, y, slip, none in columns(folder, tables):
        for n, i in r.items():
            k = i[(v[i] > 0) & (y[i] > 0)]
            if not none and len(k):
                times.setdefault((site, n), []).append(np.median(v[k] / y[k]))
        if site != "Hawaii" or not none:
            continue
        local = t.t - pd.Timedelta("10h")
        night, late = ((local.dt.hour >= 18) | (local.dt.hour < 6)).to_numpy(), (t.t >= "2017-07-01").to_numpy()
        print(f"{KINDS[kind]}, the table and then the labels")
        for name, z in (("table ", v > 0), ("labels", y > 0)):
            year, month = (100 * pd.Series(z).groupby(x.to_numpy()).mean() for x in (local.dt.year, local.dt.month))
            print(f"   {name} at night {z[night].sum() / z.sum():.0%}, from July 2017 on {z[night & late].sum() / z[late].sum():.0%} of {z[late].sum()}")
            print("          % of the hours of each year: ", " ".join(f"{a} {b:.1f}" for a, b in year.items()), "| of each month:", " ".join(f"{b:.1f}" for b in month))
    print("a count of the table is this many times the number of labels in the hour:", "; ".join(f"{s} {n} {np.median(x):.2f}" for (s, n), x in times.items()))


if __name__ == "__main__":
    {"check": check, "right": right, "effect": effect}[sys.argv[1]](*sys.argv[2:4])
