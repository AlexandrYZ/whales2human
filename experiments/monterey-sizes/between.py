"""Are the very slow trains slow, or was every second click missed? The sound halfway between two clicks

    python3 between.py TABLES

Takes the visits slower than 1.2 s in pace-days.csv that lie before 10 December 2018, because the sound of the later ones is reserved for other tests. For each of their trains slower than 1.1 s it fetches the sound from MBARI's open archive, 1.4 to 4 kHz, and compares the loudest 3 ms halfway between two clicks with the loudest 3 ms at a third and at two thirds of the way. TABLES as in pace.py.
"""

import pathlib
import sys
import urllib.request

import numpy as np
import pandas as pd
import scipy.signal

import pace
import sizes as z

URL = "https://pacific-sound-16khz.s3.us-west-2.amazonaws.com/{0}/{1}/MARS-{0}{1}{2}T000000Z-16kHz.wav"
BAND = scipy.signal.butter(4, (1400, 4000), "bandpass", fs=16000, output="sos")


def fetch(url, a, z):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{z}"}), timeout=60).read()


def level(date, a, b):
    """dB in 3 ms, once every millisecond, between two seconds of a day"""
    url = URL.format(*date.split("-"))
    head, at = fetch(url, 0, 4095), 12
    while head[at : at + 4] != b"data":
        at += 8 + int.from_bytes(head[at + 4 : at + 8], "little")
    i, j = max(0, int(a * 16000)), int(b * 16000)
    raw = np.frombuffer(fetch(url, at + 8 + 3 * i, at + 7 + 3 * j), np.uint8)
    raw = raw[: len(raw) // 3 * 3].reshape(-1, 3).astype(np.int32)
    x = ((raw[:, 0] | raw[:, 1] << 8 | raw[:, 2] << 16) ^ 0x800000) - 0x800000
    e = np.convolve(scipy.signal.sosfiltfilt(BAND, x.astype(float)) ** 2, np.ones(48) / 48, "same")[::16]
    return i / 16000 + np.arange(len(e)) / 1000, 10 * np.log10(e + 1e-9)


def trains(folder, date):
    t = z.m.load(next(folder.glob(f"{date[:4]}/MARS-{date.replace('-', '')}T*")))
    runs = z.m.trains(t)
    r = z.m.table(t, runs)
    return [t[x] / z.m.TICK for x, k in zip(runs, z.m.good(r) & ~z.m.machines(r)) if k]


if __name__ == "__main__":
    v = pace.visits(pd.read_csv(pace.HERE / "pace-days.csv"))
    v = v[(v.log > np.log(1.2)) & (v["first"] < "2018-12-10")]
    days = [str(d.date()) for f, n in zip(v["first"], v.days) for d in pd.date_range(f, periods=n)]
    rows = []
    for date in days:
        for c in trains(pathlib.Path(sys.argv[1]), date):
            if np.median(np.diff(c)) <= 1.1:
                continue
            t, e = level(date, c[0] - 1, c[-1] + 1)
            top = lambda a, b: np.array([e[(t >= p + a * (n - p)) & (t < p + b * (n - p))].max() for p, n in zip(c, c[1:])])  # noqa: E731
            click = np.array([e[(t >= p - 0.01) & (t < p + 0.03)].max() for p in c])
            beside = (top(0.28, 0.38) + top(0.62, 0.72)) / 2
            rows.append((date, np.median(np.diff(c)), np.median(click) - np.median(beside), (top(0.45, 0.55) - beside).mean()))
    q = pd.DataFrame(rows, columns=["date", "pace", "click", "halfway"])
    print(
        f"{len(q)} trains of {q.pace.min():.1f} to {q.pace.max():.1f} s on {q.date.nunique()} days: the clicks stand {q.click.mean():.1f} dB above the sound between them, halfway it is {q.halfway.mean():+.2f} dB (at most {q.halfway.max():+.2f} in one train)"
    )
