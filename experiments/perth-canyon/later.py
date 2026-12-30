"""Two checks that came after the count: is there a low thump under the clicks of a mark, or does a clock beat in it?

python3 later.py [N]        fetches the first 200 s of the marks of marks.csv again (1.8 GB for all 758, some 25 minutes, or the first N) and compares with later.csv
python3 later.py write      all of them, writes later.csv
"""

import csv
import pathlib
import sys

import numpy as np

# isort: split
import ear
import read

HERE = pathlib.Path(__file__).resolve().parent
NEAR, APART = 0.004, 0.06  # seconds round a beat, and between two ways of one pulse


def clock(t):
    """The largest share of the clicks that stand within 4 ms of the beat of one clock, or of a second beat up to 60 ms beside it"""
    t = np.asarray(t) - t[0]
    most = 0.0
    for step in (float(np.median(np.diff(t))), float(np.median(t[2:] - t[:-2])) / 2):
        for part in (1, 2, 3):
            middle = step / part
            if middle < 0.15:
                break
            for beat in np.arange(0.97 * middle, 1.03 * middle, NEAR * middle / max(t[-1], 1) / 2):
                f = np.sort(t % beat)
                f = np.r_[f, f[f < APART + 2 * NEAR] + beat]
                n = np.searchsorted(f, f + 2 * NEAR, "right") - np.arange(len(f))
                i = int(np.argmax(n))
                rest = np.r_[f[:i], f[i + n[i] :]]
                rest = rest[np.abs(rest - f[i]) <= APART]
                second = int((np.searchsorted(rest, rest + 2 * NEAR, "right") - np.arange(len(rest))).max()) if len(rest) else 0
                most = max(most, min((n[i] + second) / len(t), 1.0))
                if most >= 0.8:
                    return most
    return most


def low(x, t):
    """How much the sound between 80 and 300 Hz swells within 0.2 s of a click, in the mean of all clicks, and how strong this swell is against that of the clicks between 1 and 2.75 kHz, in dB"""
    n, side, folds = int(0.03 * ear.FS), int(0.2 * ear.FS), []
    at = np.round(np.asarray(t) * ear.FS).astype(int)
    for band in ((80, 300), (1000, 2750)):
        y = ear.signal.sosfiltfilt(ear.signal.butter(4, band, "band", fs=ear.FS, output="sos"), x)
        e = np.convolve(y * y, np.ones(n) / n, "same")
        folds.append(np.mean([e[i - side : i + side : 30] for i in at if side <= i < len(e) - side], axis=0))
    a, b = folds
    return round(10 * float(np.log10(a.max() / a.min())), 1), round(10 * float(np.log10(np.ptp(a) / np.ptp(b))), 1)


def main(what="758"):
    marks = list(csv.DictReader(open(HERE / "marks.csv")))
    old = {} if what == "write" else {(r["deployment"], r["begin"]): r for r in csv.DictReader(open(HERE / "later.csv"))}
    line, out = read.Line(), []
    for r in marks if what == "write" else marks[: int(what)]:
        x, _ = read.sound(line.get(r["url"].split(".amazonaws.com/")[1], read.NEED - 1)[0])
        x = x - np.median(x)
        t, h, _, rows = ear.trains(x)
        row = t[next(k for s, k in sorted(rows, key=lambda c: -c[0]) if ear.best(t, h, [(s, k)])["score"])]
        swell, against = low(x, row)
        beat = round(clock(row), 2)
        new = dict(deployment=r["deployment"], begin=r["begin"], swell_db=swell, low_against_clicks_db=against, clock=beat, why="thump" if swell >= 6 and against >= -4 else "clock" if beat >= 0.8 else "")
        out.append(new)
        if old and any(str(v) != old[r["deployment"], r["begin"]][k] for k, v in new.items()):
            raise SystemExit(f"{new} here, {old[r['deployment'], r['begin']]} in later.csv")
    if what == "write":
        with open(HERE / "later.csv", "w", newline="") as f:
            w = csv.DictWriter(f, out[0], lineterminator="\n")
            w.writeheader()
            w.writerows(out)
    print(f"{len(out)} marks: {sum(r['why'] == 'thump' for r in out)} with a thump as strong as the clicks, {sum(r['why'] == 'clock' for r in out)} others with a clock" + ("" if what == "write" else ", all as in later.csv"))


if __name__ == "__main__":
    main(*sys.argv[1:])
