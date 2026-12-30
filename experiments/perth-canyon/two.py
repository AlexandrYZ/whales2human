"""Looked at after the count: do the two instruments of late 2016 hear the same clicks? They lie 2.4 km apart

python3 two.py WORK            every hour that both mark: fetches both recordings into WORK (50 MB) and shifts one against the other. WORK/two.csv
"""

import sys

import numpy as np
import pandas as pd

import ear
import read
from also import every

A, B = "3444", "3445"
FROM, TO = "2016-09-24", "2016-12-30"
STEP = 0.002  # seconds


def whole(work, d, hour, file):
    path = work / f"{d}-{file}.DAT"
    if not path.exists():
        path.write_bytes(read.Line().get(f"{read.ROOT}{d}/{hour:%Y%m%d}/raw/{file}.DAT")[0])
    x, begin = read.sound(path.read_bytes(), longest=10**6)
    return x - np.median(x), begin


def height(x):
    """dB over the noise around, every 2 ms"""
    e, n = ear.loud(x), len(x) // (ear.FS * 2)
    middle = np.median(e[: n * ear.FS * 2].reshape(n, -1), axis=1)
    h = 20 * np.log10(e / np.interp(np.arange(len(x)), (np.arange(n) + 0.5) * ear.FS * 2, middle) + 1e-3)
    k = int(STEP * ear.FS)
    return h[: len(h) // k * k].reshape(-1, k).max(1)


def peaky(h):
    v = np.clip(h - 6, 0, 8)
    return v - v.mean()


def shifts(a, b):
    """r of the two for every shift: b is that much later than a on its own clock"""
    n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
    c = np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(a, n)), n) / np.sqrt((a @ a) * (b @ b))
    lag = np.arange(n)
    lag[lag > n // 2] -= n
    return lag * STEP, c


def both():
    q = every()
    q = q[(q.day >= FROM) & (q.day <= TO) & (q.mark == 1)]
    a, b = (q[q.deployment == d].set_index("hour").file for d in (A, B))
    return [(h, a[h], b[h]) for h in a.index.intersection(b.index)]


def match(work):
    """shift_s: so many seconds later stand the clicks of the first in the recording of the second, by their own clocks. next_best: the highest r at any shift half a second and more away"""
    rows = []
    for hour, f, g in both():
        (x, s), (y, t) = whole(work, A, hour, f), whole(work, B, hour, g)
        lag, c = shifts(peaky(height(x)), peaky(height(y)))
        j = int(c.argmax())
        rows.append(dict(hour=hour, begin_3444=s, begin_3445=t, shift_s=round(float(lag[j]), 3), r=round(float(c[j]), 3), next_best=round(float(c[np.abs(lag - lag[j]) > 0.5].max()), 3)))
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(work / "two.csv", index=False)


if __name__ == "__main__":
    match(read.outside(sys.argv[1]))
