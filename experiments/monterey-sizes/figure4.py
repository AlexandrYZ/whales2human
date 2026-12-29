"""What Figure 4 of Oestreich and others 2024 is made of

    python3 figure4.py FOLDER [PICTURE.png]

FOLDER is outputs/files/acoustic_outputs of github.com/woestreich/cachalot_seasonal, commit 3b83f194c4. ICI_stats.csv there holds the mean, the lowest and the highest of the figure's twelve "monthly" curves, clicks_soldeg.csv the 770,517 distances between clicks that they are made from.
"""

import sys

import numpy as np
import pandas as pd

A = sys.argv[1] + "/"
clicks, theirs = pd.read_csv(A + "clicks_soldeg.csv"), pd.read_csv(A + "ICI_stats.csv", encoding="utf-8-sig")
edge = [0.425]
while len(edge) < len(theirs):
    edge.append(edge[-1] + 0.025)
MONTHS = [(y, m) for y in range(2015, 2023) for m in range(1, 13) if (y, m) >= (2015, 8)]
table = np.zeros((len(MONTHS), len(edge)))
np.add.at(table, ((clicks.year - 2015) * 12 + clicks.month - 8, np.searchsorted(edge, clicks.ICI, "left")), 1)


def share(pick):
    h = table[[i for i, x in enumerate(MONTHS) if pick(*x)]].sum(axis=0)
    return h / h.sum()


STRETCHES = [((2017, m), (2022, m)) for m in (1, 2, 3, 4, 5, 7)] + [((2015, m), (2022, m)) for m in (8, 9, 10, 11, 12)] + [((2017, 5), (2022, 12))]
stretch = np.array([share(lambda y, m: a <= (y, m) <= z) for a, z in STRETCHES])
month = np.array([share(lambda y, m: m == k) for k in range(1, 13)])
published = np.array([theirs.pd_mean, theirs.pd_min, theirs.pd_max])
for name, p in (("twelve stretches of years", stretch), ("twelve months", month)):
    print(f"{name}: largest difference from the 207 published numbers {np.abs(np.array([p.mean(0), p.min(0), p.max(0)]) - published).max():.1e}")
low, high = max(a for a, _ in STRETCHES), min(z for _, z in STRETCHES)
print("distances in all twelve stretches:", int(table[[low <= x <= high for x in MONTHS]].sum()), "of", int(table.sum()))
i = 4
print(f"share of the distances at {theirs.ICI[i]:.3f} s: published {100 * published[1, i]:.1f} to {100 * published[2, i]:.1f}%, months {100 * month[:, i].min():.1f} to {100 * month[:, i].max():.1f}%")
even = clicks.time.str[:10].between("2016-07-25", "2016-07-28")
july = clicks[(clicks.month == 7) & ~even]
print(
    f"   July without 25 to 28 July 2016, {int(even.sum()):,} distances: {100 * (np.searchsorted(edge, july.ICI, 'left') == i).mean():.1f}%, the highest of the other months {100 * np.delete(month[:, i], 6).max():.1f}%"
)
fast, slow = clicks.ICI < 0.6, clicks.ICI > 0.8
by = pd.DataFrame({"fast": 100 * fast, "slow": 100 * slow}).groupby(clicks.month).mean()
print("share under 0.6 s and over 0.8 s in each month:\n" + by.round(1).T.to_string())
each = pd.DataFrame({"fast": fast, "slow": slow}).groupby([clicks.year, clicks.month]).sum()
print(f"single months: {len(each)}, with both kinds {int((each > 0).all(axis=1).sum())}")

if len(sys.argv) > 2:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True, layout="constrained")
    for ax, p, title in ((axes[0], stretch, "The twelve curves behind Figure 4:\noverlapping stretches of five to seven years"), (axes[1], month, "The twelve months\nof the calendar")):
        ax.plot(theirs.ICI, 100 * p.T, lw=1, color="#2b6cb0", alpha=0.75)
        ax.set(title=title, xlabel="distance between clicks, s", xlim=(0.4, 1.6))
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set(ylabel="share of the distances, %", ylim=(0, None))
    fig.savefig(sys.argv[2], dpi=110)
