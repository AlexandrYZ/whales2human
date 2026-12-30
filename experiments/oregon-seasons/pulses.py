"""Do the clicks of a train carry the pulses of a sperm whale? A second, stricter question to every train that passes the rule. Added on 30 December 2026, after the counts

python3 pulses.py LIST-files.csv OUT     from the click windows that measure.py has kept in OUT for the recordings of this table: LIST-pulses.csv, a row for each train of a marked recording

A click of a sperm whale is a series of pulses. The time from one to the next, the spacing, is the same in every click of a whale and grows with its body: 5 ms and more are a large one. We call it found if at least 16 clicks are 12 dB louder than the 3 ms before them, and the odd and the even ones agree on it within 0.08 ms. The measure is that of ../oregon-lengths, here with one hydrophone.
"""

import pathlib
import sys

import numpy as np
import pandas as pd
from scipy import signal

from fetch import save

HERE = pathlib.Path(__file__).resolve().parent
for folder in ("oregon-lengths", "oregon-pair", "adeon"):
    sys.path.insert(1, str(HERE.parent / folder))
import whales as w  # noqa: E402

LARGE = 5  # ms
COLUMNS = ["clicks", "loud_clicks", "all_ms", "odd_ms", "even_ms", "first_ms", "last_ms", "spacing_ms", "over_db"]


def measure(win):
    """win: 26 ms around each click, 4 ms before it. How many clicks, how many are loud, the most prominent peak of the mean cepstrum of all, of the odd, the even, the first and the last ones, the spacing if odd and even agree, and how loud the middle click is"""
    e = np.apply_along_axis(lambda v: np.convolve(v, np.ones(64) / 64, "same"), 1, signal.sosfiltfilt(w.SOS, win, axis=1) ** 2)
    over = 10 * np.log10(e[:, 200:330].max(axis=1) / np.median(e[:, 32:180], axis=1))
    i = np.flatnonzero(over > w.LOUD)
    if len(i) < w.CLICKS:
        return len(win), len(i), *[np.nan] * 6, float(np.median(over))
    c = np.log(np.abs(np.fft.rfft(win[i], w.FFT, axis=1)[:, w.BAND]) ** 2 + 1e-9)
    c = np.abs(np.fft.fft((c - c.mean(axis=1, keepdims=True)) * np.hanning(w.BAND.sum()), w.FINE, axis=1))[:, w.KEEP]
    half = len(i) // 2
    five = [w.peak(c[k].mean(axis=0)) for k in (slice(None), slice(0, None, 2), slice(1, None, 2), slice(0, half), slice(half, None))]
    return len(win), len(i), *five, five[0] if np.ptp(five[:3]) < w.AGREE and five[0] <= w.HIGH else np.nan, float(np.median(over))


def table(q, out):
    """A row for each train of the recordings of q: date, time, number of the train, and what measure() says"""
    rows = []
    for r in q.itertuples():
        with np.load(out / f"{r.date}T{r.time[:5].replace(':', '')}.npz") as z:
            train, win = z["train"], z["window"].astype("f4")
        rows += [(r.date, r.time, k + 1, *measure(win[train == k])) for k in range(train.max() + 1)]
    return pd.DataFrame(rows, columns=["date", "time", "train", *COLUMNS]).round(3)


def main(files, out):
    q = pd.read_csv(files)
    p = table(q[(q.train == 1) & (q.knocks == 0)], out)
    save(p, f"{files.stem.removesuffix('-files')}-pulses.csv")
    large = p[p.spacing_ms >= LARGE].groupby(["date", "time"]).size()
    q["marked"], q["pulses"] = q.train * (1 - q.knocks), [int(x in large.index) for x in zip(q.date, q.time)]
    if "season" in q:
        days = 100 * q.groupby(["season", "date"])[["marked", "pulses"]].mean().groupby("season").mean()
        print(q.groupby("season")[["marked", "pulses"]].agg(["sum", "size"]).to_string(), "\nmean of the days, %\n" + days.round(1).to_string())


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
