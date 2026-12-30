"""The pictures of README.md

python3 figure.py months WORK OUT.png      month by month: marked pieces at Papa, and days with sperm whales off Monterey. WORK holds the two files that `season.py days WORK` fetches
python3 figure.py row OUT.png              20 seconds of the loudest rows of spring and autumn, and what comes behind each click. Fetches 8 MB
"""

import pathlib
import sys

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# isort: split
import read
import season

# isort: split
import ear5

INK, PAPA, MONTEREY, WARM, COLD = "#334155", "#1f5fa8", "#c2570c", "#fff4e0", "#e8f0fa"
plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": INK})


def level(q):
    """The share of marked pieces of each month as if each had the same noise: classes of 2 dB from 40 to 58, weighted as often as they come in three years. A month needs 10 pieces in classes that make up 80% of that weight"""
    q = q.assign(month=q["at"].dt.to_period("M"), c=(q.noise // 2 * 2).astype(int))
    q = q[q.c.between(40, 56)]
    w = q.groupby("c").size() / len(q)
    n, m = (q.pivot_table(index="month", columns="c", values="mark", aggfunc=f) for f in ("size", "mean"))
    use = (n >= 10).astype(float) * w
    return (100 * (m.fillna(0) * use).sum(axis=1) / use.sum(axis=1)).where(use.sum(axis=1) >= 0.8)


def months(work, out):
    q = pd.concat([season.pieces(n)[0] for n in (season.LEARN, season.TEST)], ignore_index=True)
    papa = level(q)
    m = season.scipy.io.loadmat(pathlib.Path(work) / "recording_time.mat")["D"][0, 0]
    hours = pd.Series(m[1][43].sum(axis=1) / 720, pd.to_datetime(m[4].ravel() - 719529, unit="D"))
    y = pd.read_csv(pathlib.Path(work) / "presence.csv", parse_dates=["date"]).set_index("date").yn
    y = y[(hours.reindex(y.index) >= 23) & (y.index >= "2019-07-01") & (y.index < "2022-09-01")]
    bay = 100 * y.groupby(y.index.to_period("M")).agg(lambda x: x.mean() if len(x) >= 15 else np.nan)
    fig, (a, b) = plt.subplots(2, 1, figsize=(9.5, 5.4), sharex=True, layout="constrained")
    for ax, v, colour, top, title in (
        (a, papa, PAPA, None, "Ocean Station Papa, 50° north: pieces of 200 s with a row of clicks, all months at the same noise, %"),
        (b, bay, MONTEREY, 100, "Monterey, 37° north: days with sperm whales (Oestreich and others 2024), %"),
    ):
        for year in range(2019, 2023):
            ax.axvspan(pd.Timestamp(year, 6, 1), pd.Timestamp(year, 9, 1), color=WARM, lw=0)
            ax.axvspan(pd.Timestamp(year, 12, 1), pd.Timestamp(year + 1, 3, 1), color=COLD, lw=0)
        at = v.index.to_timestamp() + pd.Timedelta(days=14)
        ax.plot(at, v.to_numpy(), "-o", color=colour, ms=4.5, lw=1.6)
        ax.set_ylim(0, top or 1.12 * np.nanmax(v))
        ax.set_title(title, loc="left", fontsize=10.5)
        ax.spines[["top", "right"]].set_visible(False)
    b.set_xlim(pd.Timestamp(2019, 6, 25), pd.Timestamp(2022, 9, 5))
    for year in range(2019, 2023):
        a.text(pd.Timestamp(year, 7, 16), a.get_ylim()[1] * 0.97, "summer", ha="center", va="top", fontsize=9, color="#9a6a1a")
        if year < 2022:
            a.text(pd.Timestamp(year + 1, 1, 14), a.get_ylim()[1] * 0.97, "winter", ha="center", va="top", fontsize=9, color="#4a6b94")
    fig.savefig(out, dpi=110)
    print(pd.DataFrame(dict(papa=papa, monterey=bay)).round(1).to_string())


def row(out, begin="20201005T120420", piece=1, start=60):
    q = read.listed("02").set_index("begin").loc[begin]
    x = read.sound(q["name"], q["generation"], q["bytes"]).astype(float)[piece * 1_000_000 : (piece + 1) * 1_000_000]
    x -= np.median(x)
    b, t = ear5.hear(x)
    fs = ear5.FS
    fig, (a, c) = plt.subplots(1, 2, figsize=(11, 4.2), width_ratios=(1.7, 1), layout="constrained")
    y = ear5.ear.signal.sosfiltfilt(ear5.ear.signal.butter(4, 100, "high", fs=fs, output="sos"), x)[start * fs : (start + 20) * fs]
    S = 10 * np.log10(ear5.ear.signal.spectrogram(y, fs, nperseg=64, noverlap=48, nfft=128)[2] + 1e-6)
    a.imshow(S - np.median(S, axis=1, keepdims=True), origin="lower", aspect="auto", extent=(0, 20, 0, fs / 2000), cmap="Greys", vmin=1, vmax=20)
    a.set(xlabel="seconds", ylabel="kHz", ylim=(0, 2.2))
    a.set_title(f"A row of clicks, {int(begin[6:8])} October 2020", loc="left", fontsize=11)
    e = ear5.ear.loud(x)
    n = len(x) // (fs * 2)
    e = 20 * np.log10(e / np.interp(np.arange(len(x)), (np.arange(n) + 0.5) * fs * 2, np.median(e[: n * fs * 2].reshape(n, -1), axis=1)) + 1e-3)
    at = t[(t > 0.1) & (t < 199.8)]
    M = np.array([e[int((s - 0.01) * fs) : int((s - 0.01) * fs) + 350] for s in at])
    M = np.array([M[max(i - 1, 0) : i + 2].mean(0) for i in range(len(M))])
    c.pcolormesh(np.arange(350) / fs * 1000 - 10, at, M, cmap="Greys", vmin=1, vmax=12, rasterized=True)
    c.set(xlabel="milliseconds after the click", ylabel="seconds")
    c.set_title("What follows each click", loc="left", fontsize=11)
    fig.savefig(out, dpi=100)
    print(b)


if __name__ == "__main__":
    {"months": months, "row": row}[sys.argv[1]](*sys.argv[2:])
