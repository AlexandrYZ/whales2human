"""Three things about the starting times that came up in the review of #4543 by @YevgeniyMovsesov, counted again.

    python3 -I experiments/hour-early/evidence.py D

1. How deep was 078a when its wearer was photographed at the surface, by the written time and with an hour added? For every shift of the camera from -100 to
   350 s, which covers what other tags of 2015 show (T-2023), and up to ten minutes either way.
2. Is the month in the column Date of S19A a number or a name, for the tags of 19 March to 10 April 2015?
3. In how many rows of S58B have day and month changed places?

D holds S19A/dswp-2014-2016-retagged-maor-2025.csv, S1645B/Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx, S06/sw15_078aprh10.mat and
S58B/focal-coarticulation-metadata.csv. Needs numpy, scipy and openpyxl.
"""
import collections, csv, pathlib, re, sys

if len(sys.argv) != 2 or sys.argv[1] == "--help":
    sys.exit(__doc__)
import numpy as np
import openpyxl
from scipy.io import loadmat

D = pathlib.Path(sys.argv[1])
EARLY = {"sw078a", "sw090b", "sw091a", "sw091b", "sw097a", "sw100a", "sw100b"}
read = lambda f: list(csv.DictReader(open(D / f, encoding="utf-8-sig", newline="")))
calls = read("S19A/dswp-2014-2016-retagged-maor-2025.csv")
seconds = lambda h, m, s: 3600 * int(h) + 60 * int(m) + int(s)

on = seconds(*next(r["TagOnTime"] for r in calls if r["Tag"] == "sw078a").split(":"))
m = loadmat(D / "S06/sw15_078aprh10.mat", variable_names=["p", "fs"])
depth, fs = np.ravel(m["p"]), float(np.ravel(m["fs"])[0])
sheet = openpyxl.load_workbook(D / "S1645B/Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx", read_only=True)["Pix"].iter_rows(values_only=True)
head = {k: i for i, k in enumerate(next(sheet))}
shots = sorted({seconds(r[head["Hour"]], r[head["Min"]], r[head["Sec"]]) for r in sheet
                if (r[head["Year"]], r[head["Month"]], r[head["Day"]], str(r[head["IDN"]]), str(r[head["Part"]])[:1]) == (2015, 3, 19, "5151", "F")})
print("078a at the fluke photographs of its wearer (5151) on 19 March 2015, metres")
for minute in sorted({t // 60 for t in shots}):
    told = []
    for hour in (0, 3600):
        for low, high in ((-100, 350), (-600, 600)):
            i = np.round((np.array([t for t in shots if t // 60 == minute])[:, None] - on - hour + np.arange(low, high + 1)) * fs).astype(int)
            z = depth[i[(i >= 0) & (i < len(depth))]]
            told.append(f"{max(z.min(), 0):.0f} to {z.max():.0f}" if len(z) == i.size else "tag not on")
    print(f"  {minute // 60}:{minute % 60:02d}  written time {told[0]} (camera off by up to ten minutes: {told[1]}), an hour added {told[2]} ({told[3]})")

print("Month in the column Date of S19A, tags of 19 March to 10 April 2015")
kind = collections.defaultdict(set)
for r in calls:
    if 78 <= int(r["Tag"][2:5]) <= 100:
        kind[r["Tag"]].add("a number" if re.fullmatch(r"[\d\W]+", r["Date"].strip(), re.A) and r["Date"].isascii() else "a name")
for tag, how in sorted(kind.items()):
    print(f"  {tag[2:]}  {' and '.join(sorted(how))}{', an hour early' if tag in EARLY else ''}")

print("Rows of S58B by the day in tagondt. A day that is no day of a tag has day and month in the wrong places")
tag = {r["codaNUM2018"]: r["Tag"] for r in calls}
days = collections.Counter((r["tagondt"][:10], r["codadt"][:10] == r["codaenddt"][:10] == r["tagondt"][:10], tag[r["codanum"]][2:5]) for r in read("S58B/focal-coarticulation-metadata.csv"))
for (day, same, number), n in sorted(days.items()):
    true = np.datetime64(day[:4]) + np.timedelta64(int(number) - 1, "D")
    print(f"  {day} {n:4d} rows{'' if same else ', other days in codadt or codaenddt'}{'' if str(true) == day else f', tag day {true}'}")
print(f"  wrong places: {sum(n for (day, _, number), n in days.items() if str(np.datetime64(day[:4]) + np.timedelta64(int(number) - 1, 'D')) != day)} of {sum(days.values())}")
