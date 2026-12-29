"""Are the slow trains slow, or were clicks missed? The sound between two clicks

    python3 between.py TABLES [FROM TO]

Takes at most 24 trains a day, evenly over the day, and fetches the sound of those of 1.1 s and slower from MBARI's open archive. In every gap between two clicks it looks for a sound halfway, and at a third and two thirds of the way: the loudest 3 ms there against the loudest 3 ms at six places beside them. A train has missed clicks if in more than half of its gaps a sound stands out by 4 dB, halfway or at both thirds. The days are 2015-08-01 to 2018-12-09 if none are given, the sound of the later ones is reserved for tests with a plan. TABLES as in pace.py.
"""

import pathlib
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import scipy.signal

import sizes as z

URL = "https://pacific-sound-16khz.s3.us-west-2.amazonaws.com/{0}/{1}/MARS-{0}{1}{2}T000000Z-16kHz.wav"
BAND = scipy.signal.butter(4, (1400, 4000), "bandpass", fs=16000, output="sos")
PLACES = np.array([1 / 2, 1 / 3, 2 / 3, 0.18, 0.25, 0.42, 0.58, 0.75, 0.82])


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


def slow(f):
    """Date and clicks of the slow trains of a day"""
    t = z.m.load(f)
    runs = z.m.trains(t)
    r = z.m.table(t, runs)
    c = [t[x] / z.m.TICK for x, k in zip(runs, z.m.good(r) & ~z.m.machines(r)) if k]
    c = [c[i] for i in np.linspace(0, len(c) - 1, 24).astype(int)] if len(c) > 24 else c
    return [(f"{f.name[5:9]}-{f.name[9:11]}-{f.name[11:13]}", x) for x in c if np.median(np.diff(x)) >= 1.1]


def gaps(train):
    """Share of the gaps with a sound halfway, and with one at both thirds"""
    date, c = train
    t, e = level(date, c[0] - 1, c[-1] + 1)
    top = np.array([[e[np.searchsorted(t, p + (a - 0.03) * (n - p)) : np.searchsorted(t, p + (a + 0.03) * (n - p))].max() for a in PLACES] for p, n in zip(c, c[1:])])
    over = top[:, :3] - np.median(top[:, 3:], axis=1)[:, None] > 4
    return date, np.median(np.diff(c)), over[:, 0].mean(), (over[:, 1] & over[:, 2]).mean()


if __name__ == "__main__":
    first, last = sys.argv[2:4] or ("2015-08-01", "2018-12-09")
    days = [f for f in z.tables(pathlib.Path(sys.argv[1])) if first.replace("-", "") <= f.name[5:13] <= last.replace("-", "")]
    with ThreadPoolExecutor(6) as pool:
        q = pd.DataFrame(pool.map(gaps, [x for f in days for x in slow(f)]), columns=["date", "pace", "half", "thirds"])
    missed, summer = (q.half > 0.5) | (q.thirds > 0.5), ~q.date.str[5:7].astype(int).isin(z.WINTER)
    print(f"{len(q)} trains of {q.pace.min():.1f} to {q.pace.max():.1f} s on {q.date.nunique()} days, {summer.sum()} of them on {q.date[summer].nunique()} days in summer")
    print(
        f"clicks missed: {(q.half > 0.5).sum()} trains halfway, {(q.thirds > 0.5).sum()} at both thirds, {(missed & summer).sum()} of them in summer. In the others at most {100 * q[~missed][['half', 'thirds']].max().max():.0f}% of the gaps hold such a sound"
    )
    print(q[missed].round(2).to_string(index=False))
