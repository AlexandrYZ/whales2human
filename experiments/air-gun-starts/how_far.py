"""How far away were the ships at the starts? After the count. One ship, the Sanco Spirit, shot long lines round station 13 from 14 August to 5 October 2015, and Canada's regulator
has released the log and the drawing of these lines. So there we know what its shots sound like from which distance, and can compare the starts with that.

  python3 how_far.py ship FOLDER    ship13.csv.gz: how far the ship was from station 13, every five minutes in which it shot. Fetches the report (PDF, 1.5 MB) and the drawing (0.1 MB) of
                                    the lines into FOLDER, outside of this repository, and holds each against its SHA-256. Needs pyshp and pdftotext
  python3 how_far.py tell           the clock of the ship, the level of its shots by distance, and how many starts are as loud. From the tables here

The log has the clock of the first shot of each line, its speed and its first and last shotpoint, 25 m from one to the next, but no date. The lines follow each other. So each begins at the
first such clock time after the end of the line before. The daily table of the report has three breaks that need a date: line 38 begins on 12 September, line 42 on the 17th and line 62 on
4 October. Line 15, the first after the crew change, begins on 14 August. Between two shots the ship is on the drawn line, at the place of its shotpoint.
"""

import csv
import datetime
import gzip
import hashlib
import io
import pathlib
import re
import subprocess
import sys
import urllib.request
import zipfile

import numpy as np

# isort: split
import starts as s

ITEMS = "https://cnlopb.maps.arcgis.com/sharing/rest/content/items/"
REPORT = "dc11a5825fcd4ba6a28d2f8663bd3fa9", "ebdc6f9a4ed271517a620329bf94f025d28872d1694ac81c2763d7c9f760b5c8"  # INV-132501, South Labrador Sea 2015, final report
LINES = "4bfd914b276041dc9efd0bd9ae11cc77", "36a3bd81dd0cc92ee6dc72ead77fc7c0b91bec9049838f7e57e508a80d0a6f41"  # CA-3001015-GOA, the lines with their shotpoints
FIRST, KNOWN = datetime.datetime(2015, 7, 26), {15: (8, 14), 38: (9, 12), 42: (9, 17), 62: (10, 4)}
STATION = 55.22797, -54.19047  # station 13, 2015 to 2016, Table 4 of ESRF report 215
SHOT, KNOT = 25.0, 0.514444  # m between two shots, m/s
EVERY, MIDDLE = 300, 339  # s between two rows of ship13.csv.gz, and from the begin of a long recording to its middle
CLASSES = 0, 5, 10, 20, 30, 50, 75, 100, 150, 200, 300  # km


def fetch(item, seal, path):
    raw = urllib.request.urlopen(f"{ITEMS}{item}/data", timeout=120).read()
    if hashlib.sha256(raw).hexdigest() != seal:
        raise SystemExit(f"{ITEMS}{item}/data is not the file that we used")
    path.write_bytes(raw)
    return path


def logged(report):
    """Number, name, begin and end of each line, first and last shotpoint"""
    text, out, end = subprocess.run(["pdftotext", "-layout", report, "-"], capture_output=True, text=True, check=True).stdout, [], FIRST
    for m in re.finditer(r"^\s+(\d{1,2})\s+(\d{4}[A-Z]?)\s+Prime\s+[\d.]+\s+(\d\d):(\d\d)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+(?:Complete|Incomplete)", text, re.M):
        number, name, a, b = int(m[1]), m[2], int(m[5]), int(m[6])
        day = datetime.datetime(2015, *KNOWN[number]) if number in KNOWN else datetime.datetime.combine(end, datetime.time())
        begin = day + datetime.timedelta(hours=int(m[3]), minutes=int(m[4]))
        while begin < end - datetime.timedelta(minutes=20):
            begin += datetime.timedelta(days=1)
        end = begin + datetime.timedelta(seconds=abs(b - a) * SHOT / (float(m[7]) * KNOT))
        out.append((number, name, begin, end, a, b))
    if [r[0] for r in out] != list(range(1, 64)):
        raise SystemExit("these are not the 63 lines of the report")
    return out


def km(lat, lon):
    p = np.pi / 180
    d = np.sin((lat - STATION[0]) * p / 2) ** 2 + np.cos(lat * p) * np.cos(STATION[0] * p) * np.sin((lon - STATION[1]) * p / 2) ** 2
    return 2 * 6371 * np.arcsin(np.sqrt(d))


def ship(folder):
    import shapefile

    folder = pathlib.Path(folder).resolve()
    if folder.is_relative_to(s.HERE.parents[1]):
        raise SystemExit(f"{folder} lies in the repository")
    folder.mkdir(parents=True, exist_ok=True)
    z, drawn, rows = zipfile.ZipFile(fetch(*LINES, folder / "lines.zip")), {}, []
    part = lambda end: io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith(end))))
    for r in shapefile.Reader(shp=part(".shp"), shx=part(".shx"), dbf=part(".dbf")).shapeRecords():
        at = np.array([(m, y, x) for m, (x, y, *_) in zip(r.shape.m, r.shape.points)])
        drawn[r.record["Linename"].split("-")[0].removesuffix("A")] = at[np.argsort(at[:, 0])]
    for number, name, begin, end, a, b in logged(fetch(*REPORT, folder / "report.pdf")):
        at, long = drawn[name], (end - begin).total_seconds()
        t = np.arange(0, long, EVERY)
        point = a + (b - a) * t / long
        away = km(*(np.interp(point, at[:, 0], at[:, k]) for k in (1, 2)))
        rows += [(f"{begin + datetime.timedelta(seconds=float(x)):%Y-%m-%dT%H:%M:%S}", number, name, f"{d:.1f}") for x, d in zip(t, away)]
    with gzip.GzipFile(s.HERE / "ship13.csv.gz", "wb", mtime=0) as f, io.TextIOWrapper(f, newline="") as text:
        w = csv.writer(text, lineterminator="\n")
        w.writerow("time number line km".split())
        w.writerows(rows)
    print(len(rows), "rows")


def seconds(day, clock="000000"):
    return (datetime.datetime.strptime(day + clock, "%Y-%m-%d%H%M%S") - FIRST).total_seconds()


def tell():
    with gzip.open(s.HERE / "ship13.csv.gz", "rt") as f:
        track = np.array([((datetime.datetime.fromisoformat(r["time"]) - FIRST).total_seconds(), float(r["km"])) for r in csv.DictReader(f)])

    def away(t):
        """The distance at these moments, nothing if the ship did not shoot then"""
        i = np.clip(np.searchsorted(track[:, 0], t), 1, len(track) - 1)
        i -= np.abs(track[i - 1, 0] - t) < np.abs(track[i, 0] - t)
        return np.where(np.abs(track[i, 0] - t) <= EVERY, track[i, 1], np.nan)

    with gzip.open(s.HERE / "stn13.csv.gz", "rt") as f:
        heard = [(seconds(r["day"], r["clock"]) + MIDDLE, float(r["low"])) for r in csv.DictReader(f) if r["day"] <= "2015-10-05" and r["low"] and float(r["shots"]) == s.SHOTS]
    t, level = np.array(heard).T
    fits = []
    for hours in np.arange(-6, 6.01, 0.25):
        d = away(t - 3600 * hours)
        near = d < 60
        fits.append((np.corrcoef(np.log(d[near]), level[near])[0, 1], hours))
    print(f"the ship's clock: within 60 km the level follows the distance best if the clock of the log is moved by {min(fits)[1]:+.2f} h (r = {min(fits)[0]:.2f}, as it is {next(r for r, h in fits if h == 0):.2f}). So it is UTC")
    d, middle = away(t), []
    print("station 13, 14 August to 5 October 2015, recordings with regular shots while this ship shot. Level from 40 to 160 Hz, dB re 1 uPa, the middle minute of each")
    for a, b in zip(CLASSES, CLASSES[1:]):
        here = level[(d >= a) & (d < b)]
        middle.append(np.median(here))
        print(f"  {a} to {b} km: {len(here)} recordings, {middle[-1]:.0f} dB, eight of ten from {np.percentile(here, 10):.0f} to {np.percentile(here, 90):.0f}")
    look = s.Look(s.stretches(s.STATIONS))
    loud = look.side([p.low for p in look.parts], look.b, s.SIDE)[look.kind > 0]
    have = np.isfinite(loud)
    print(f"{have.sum()} of {len(loud)} starts at the four stations have a level for all six recordings with shots. The mean of the six is as high as the middle of this ship's or higher:")
    for a, b, m in zip(CLASSES, CLASSES[1:], middle):
        print(f"  at {a} to {b} km ({m:.0f} dB): {np.sum(loud[have] >= m)} starts")
    mine = []
    for i, k, b in zip(look.part, look.kind, look.b):
        p = look.parts[i]
        if k > 0 and p.station == "stn13" and p.season == 0:
            first = seconds(datetime.date.fromordinal(p.day0 + b // s.DAY).isoformat()) + b % s.DAY * 1200 + MIDDLE
            x = away(first + 1200 * np.arange(s.SIDE) + 300)
            if np.isfinite(x).any():
                mine.append(np.nanmean(x))
    q = np.percentile(mine, (0, 25, 50, 75, 100))
    print(f"at {len(mine)} starts at station 13 this ship shot in the two hours after it: {q[0]:.0f} km away at the least, {q[2]:.0f} in the middle, half of them from {q[1]:.0f} to {q[3]:.0f}, {q[4]:.0f} at the most")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "ship" and len(rest) == 1:
        ship(rest[0])
    elif step == "tell" and not rest:
        tell()
    else:
        raise SystemExit(__doc__)
