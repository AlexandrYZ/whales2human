"""The two pictures of README.md

python3 figure.py changes OUT.png [FOLDER]      the change of the depth and of the lower edge, one dot for each track
python3 figure.py spectra OUT.png               the low part of the clicks at each depth, and what is louder or weaker when a track has gone 100 m deeper or more
FOLDER has half-minutes.csv.gz, or it is this one
"""

import pathlib
import sys

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import beside
import pitch as p

INK, BLUE, ORANGE, PALE = "#334155", "#1f5fa8", "#d97706", "#e2e8f0"
plt.rcParams.update({"font.size": 11, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": "#94a3b8", "axes.spines.top": False, "axes.spines.right": False})
WAYS = {"straight": "Straight to the lander", "by way of the surface": "By way of the surface"}


def half_minutes(folder):
    q = pd.read_csv(pathlib.Path(folder) / "half-minutes.csv.gz", dtype=dict(recording=str))
    return q[q.lander.isin((*p.NEW[:2], *p.SEEN))]


def middle(w, rng, n=2000):
    """Median and its 95% limits, whole visits drawn"""
    visits = [g.freed.to_numpy() for _, g in w.groupby("visit")]
    drawn = [np.median(np.concatenate([visits[k] for k in rng.integers(len(visits), size=len(visits))])) for _ in range(n)]
    return np.median(w.freed), *np.percentile(drawn, [2.5, 97.5])


def changes(out, folder=p.HERE):
    every, rng = p.count(half_minutes(folder))[0], np.random.default_rng(1)
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.8), sharey=True, layout="constrained")
    for a, (way, title) in zip(axes, WAYS.items()):
        w = every[(every.way == way) & (every.told == 1)]
        a.axhline(0, color="#94a3b8", lw=1)
        a.axvline(0, color="#94a3b8", lw=1)
        a.plot(w.deeper, w.freed, "o", color=BLUE, ms=5, alpha=0.3, mew=0)
        for lo, hi in ((-300, -100), (-100, -50), (-50, 0), (0, 50), (50, 100), (100, 200), (200, 400)):
            v = w[(w.deeper >= lo) & (w.deeper < hi)]
            if len(v) >= 5 and v.visit.nunique() >= 3:
                m, low, high = middle(v, rng)
                a.plot([v.deeper.median()] * 2, [low, high], color=ORANGE, lw=2.5, solid_capstyle="round")
                a.plot(v.deeper.median(), m, "s", color=ORANGE, ms=8)
        a.set_title(f"{title}: {len(w)} tracks in {w.visit.nunique()} visits", loc="left", fontsize=11)
        a.set(xlabel="How much deeper the end of the track lies, m", xlim=(-320, 440), ylim=(-1.3, 1.8))
        a.grid(color=PALE, lw=0.7)
        a.set_axisbelow(True)
    axes[0].set_ylabel("Change of the lower edge, octaves")
    fig.savefig(out, dpi=110)


def spectra(out):
    q = half_minutes(p.HERE)
    fig, (left, right) = plt.subplots(1, 2, figsize=(10.5, 4.8), layout="constrained")
    for (a, b, n, share, _, hz), colour in zip(beside.by_depth(q, "straight"), plt.cm.viridis(np.linspace(0, 0.85, len(beside.DEPTHS)))):
        left.plot(hz, share, color=colour, lw=2, label=f"{a} to {b} m")
    left.set_title("Tracks at each depth, straight", loc="left", fontsize=11)
    left.set_ylabel("Power in each sixth of an octave, %")
    left.set_ylim(0, None)
    left.legend(frameon=False, loc="upper left", fontsize=10)
    for (way, title), colour in zip(WAYS.items(), (BLUE, ORANGE)):
        w, hz, change, low, high = beside.weaker(q, way)
        change, low, high = (v[: len(hz)] for v in (change, low, high))
        right.fill_between(hz, low, high, color=colour, alpha=0.15, lw=0)
        right.plot(hz, change, color=colour, lw=2.5, label=f"{title}, {len(w)} tracks")
    right.axhline(0, color="#94a3b8", lw=1)
    right.set_title("When a track has gone 100 m deeper or more", loc="left", fontsize=11)
    right.set_ylabel("Louder or weaker at the lander, dB")
    right.legend(frameon=False, loc="lower right", fontsize=10)
    for a in (left, right):
        a.set_xscale("log", base=2)
        a.set_xticks([300, 500, 1000, 2000, 3000], ["300", "500", "1,000", "2,000", "3,000"])
        a.set_xlabel("Hz")
        a.grid(color=PALE, lw=0.7)
        a.set_axisbelow(True)
    fig.savefig(out, dpi=110)


if __name__ == "__main__":
    {"changes": changes, "spectra": spectra}[sys.argv[1]](*sys.argv[2:])
