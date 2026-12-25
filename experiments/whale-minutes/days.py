"""Sperm whales or somebody else? One row for each recorder and day in days.csv. Run it after tables.py.

  python3 days.py HourlyPresenceSpreadsheets.zip

The zip (1.4 MB, MD5 d5047c0668e850ad58f1c5aaefe0eb86, CC BY 4.0) is the hourly list of Bruce Martin and Jennifer Miksis-Olds: https://doi.org/10.6084/m9.figshare.16595684.v2

A sperm whale's click is a row of pulses, that of a pilot whale or dolphin is not. So a day belongs to sperm whales if at least 15% of its whales show clear pulses. It belongs to others
if fewer do and their clicks are high as well: the median of `low` is under 0.68. Everything else is left open, and so is every day of a recorder with 8,000 samples a second."""

import csv
import datetime
import gzip
import hashlib
import io
import sys
import zipfile

import listen
import numpy as np

MD5, SURE, HIGH = "d5047c0668e850ad58f1c5aaefe0eb86", 0.15, 0.68
HEARD = {"sperm": ["SpermWhale"], "pilot": ["PilotWhaleWhistle", "PilotKillerWhaleWhistle"], "dolphin": ["DolphinClick", "DolphinWhistle"]}
FIELDS = ["recorder", "day", "recordings", "whales", "with_pulses", "low", *(f"jasco_{k}" for k in HEARD), "kind"]


def hours(path):
    """(site, hour) -> what JASCO's detectors or listeners marked in it"""
    data, out = open(path, "rb").read(), {}
    if hashlib.md5(data).hexdigest() != MD5:
        sys.exit("not the file of the docstring")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for name in z.namelist():
            site = name.rsplit("_", 1)[-1][:-4]
            if not name.endswith(".csv") or len(site) != 3:  # VAC1 and VAC2 belong to a recorder that is not in the tables
                continue
            for r in csv.DictReader(io.TextIOWrapper(z.open(name), encoding="utf-8", errors="replace")):
                try:
                    t = datetime.datetime.strptime(r["Time(UTC)"], "%Y-%m-%d %H:%M")
                except ValueError:
                    continue
                marked = {
                    k.split("(")[0].removeprefix("Validated").removeprefix("Automated")
                    for k, v in r.items()
                    if k.startswith(("Validated", "Automated")) and v == "1"
                }
                out[site, t] = {k for k, names in HEARD.items() if marked & set(names)}
    return out


def main(path):
    jasco, rows = hours(path), []
    starts = {}
    for site, t in sorted(jasco):
        starts.setdefault(site, []).append(t)
    for name, about in listen.recorders().items():
        with gzip.open(listen.HERE / "whales" / f"{name}.csv.gz", "rt") as f:
            whales = list(csv.DictReader(f))
        days = {}
        for w in whales:
            days.setdefault(w["recording"][:8], []).append(w)
        for day, some in sorted(days.items()):
            stamps = sorted({w["recording"] for w in some})
            marks = []
            for s in stamps:
                t = datetime.datetime.strptime(s, "%Y%m%dT%H%M%SZ")
                i = np.searchsorted(starts.get(name[:3], []), t, "right") - 1
                if i >= 0 and (t - starts[name[:3]][i]).total_seconds() < 3600:
                    marks.append(jasco[name[:3], starts[name[:3]][i]])
            clear, low = sum(w["pulses"] != "" for w in some), np.median([float(w["low"]) for w in some])
            kind = "" if about["samples_per_s"] == "8000" else "sperm" if clear >= SURE * len(some) else "other" if low < HIGH else ""
            heard = [round(sum(k in m for m in marks) / len(marks), 2) if marks else "" for k in HEARD]
            rows.append([name, day, len(stamps), len(some), clear, f"{low:.2f}", *heard, kind])
    with open(listen.HERE / "days.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(FIELDS)
        w.writerows(rows)
    print("kind, days, whales, and the mean share of recordings in which JASCO heard sperm whales, pilot whales, dolphins")
    for k in ("sperm", "other", ""):
        q = [r for r in rows if r[-1] == k]
        share = [np.mean([r[i] for r in q if r[i] != ""] or [np.nan]) for i in (6, 7, 8)]
        print(f"{k or 'open':6s} {len(q):5d} {sum(r[3] for r in q):6d}  " + "  ".join(f"{x:.2f}" for x in share))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
