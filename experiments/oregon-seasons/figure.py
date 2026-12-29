"""The picture of README.md: python3 figure.py OUT.png, from slots-files.csv, winter-files.csv and monterey.csv"""

import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
INK, OREGON, MONTEREY = "#334155", "#1f5fa8", "#c2410c"


def oregon():
    """Share of the files of a day with a sperm whale, days with two whole files or more"""
    q = pd.concat([pd.read_csv(HERE / f"{x}-files.csv") for x in ("slots", "winter")])
    q = q[q.seconds >= 290].assign(yes=lambda d: d.train * (1 - d.knocks))
    g = q.groupby("date").yes.agg(["mean", "size"])
    return g["mean"][g["size"] >= 2]


def panel(a, days, colour, title):
    """A dot for each month of a year, larger with more days, and the mean of the years weighted by days"""
    m = days.groupby([days.index.str[5:7].astype(int).rename("month"), days.index.str[:4].rename("year")]).agg(["mean", "size"]).reset_index()
    a.scatter(m.month, 100 * m["mean"], s=5 * m["size"], color=colour, alpha=0.35, linewidths=0, zorder=3)
    line = m.groupby("month")[["mean", "size"]].apply(lambda g: 100 * np.average(g["mean"], weights=g["size"]))
    a.plot(line.index, line, color=colour, lw=2.5, zorder=4, solid_capstyle="round")
    a.set_title(title, loc="left", fontsize=12, color=INK)
    a.set_ylim(0, 100)
    a.set_yticks([0, 25, 50, 75, 100])
    a.grid(axis="y", color="#e2e8f0", lw=0.8)
    a.set_axisbelow(True)


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": "#94a3b8", "xtick.color": INK, "ytick.color": INK})
    fig, (a, b) = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
    panel(a, oregon(), OREGON, "Off Oregon, 44° north: percent of the recordings with sperm whales")
    panel(b, pd.read_csv(HERE / "monterey.csv").set_index("date").yes, MONTEREY, "Off Monterey, 37° north: percent of the days with sperm whales")
    b.set_xticks(range(1, 13), ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    for x in (a, b):
        x.tick_params(length=0)
    fig.tight_layout(h_pad=2)
    fig.savefig(sys.argv[1], dpi=110)
