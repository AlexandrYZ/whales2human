"""The picture of the page: python3 picture.py after-last-click.png. Curves from silences.csv, dots from depth.txt. Needs matplotlib"""

import re
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import silence as S

k, rng, h = pd.read_csv(S.HERE / "silences.csv"), np.random.default_rng(1), np.arange(0, 181)
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans"})
fig, ax = plt.subplots(figsize=(9.4, 5.8))
for name, places, colour in (("Norway, Kaikōura, Georges Bank: grown males (22 tags)", S.MALES, "#0b5c8c"), ("Dominica, Azores, Gulf of Mexico: groups of females (88 tags)", S.GROUPS, "#b3401f")):
    by = [x.minutes.dropna().to_numpy() for _, x in k[k.place.isin(places)].groupby("tag")]
    draws = [np.concatenate([by[i] for i in rng.integers(len(by), size=len(by))]) for _ in range(1000)]
    b = 100 * np.array([S.share(d, h) for d in draws if (d > 9).any()])
    ax.fill_between(h, *np.percentile(b, [2.5, 97.5], 0), color=colour, alpha=0.13, lw=0)
    ax.plot(h, 100 * S.share(np.concatenate(by), h), color=colour, lw=2.6, label=name)
row = re.search(r"15 m, the last click of the wearer +(.+)", (S.HERE / "depth.txt").read_text())[1]
ax.plot(S.HOLD, [float(v) for v in re.findall(r"(\d+) \(", row)], "o", color="#333", ms=7, label="Dominica, from measured depth (23 tags)")
ax.axhline(90, color="#888", lw=1, ls=":")
ax.axvline(30, color="#888", lw=1, ls=":")
ax.set(xlim=(0, 180), ylim=(0, 101), xticks=range(0, 181, 30), xlabel="minutes that a warning stays on after the last click", ylabel="% of the whale's time at the surface\nthat it covers")
ax.legend(loc="lower right", frameon=False, fontsize=12)
[ax.spines[s].set_visible(False) for s in ("top", "right")]
fig.savefig(sys.argv[1], dpi=110, bbox_inches="tight", facecolor="white", metadata={"Software": None})
