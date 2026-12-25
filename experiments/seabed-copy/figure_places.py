#!/usr/bin/env python3
"""Each place with its own line, and a name for every dot.

    python3 figure_places.py steps.csv second_pulse.csv places.png > places.txt          needs matplotlib

Only steps with a sure sign: three minutes or more that stand out, and |up| of .6 or more.
Dots that may be the whale's own second pulse (second_pulse.py: mixed, or cannot tell) are rings and take no part. The line of a place is the equation's for a loose bottom: density 1.1 to 1.6 and speed .96 to 1 times that of the water, whichever lies nearest to its dots (mean distance on the scale of the picture).
odd: on the other side of zero than the line, and more than .05 away from it.
"""
import csv, sys
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from equation import loose
from figure_sound import BACK, BLUE, GRID, INK, LINE, ORANGE, SOFT, squeeze
from forecast import KEPT, read

BAND, DENSITY, SPEED = "#f0e6d2", np.arange(1.1, 1.601, .02), np.arange(.96, 1.0001, .0025)
PANELS = [("S3",), ("S6",), ("S1",), ("S3 moved",), ("S9",), ("S1 moved",), ("S9 moved",), ("PHR B", "Saipan", "Kona")]
NAME = {"S9": "Gulf, S9: the firmest", "S3 moved": "Gulf, S3 moved: firmer"}
key = lambda r: (r["recording"], int(float(r["whale"])), f"{float(r['delay_ms']):.4g}")


def dots(steps, pulses):
    V = {key(r): r["verdict"] for r in csv.DictReader(open(pulses))}; return [dict(place=r["place"], angle=r["angle"], y=float(np.sign(r["up"])) * r["height"] / KEPT, verdict=V[key(r)], recording=r["recording"], whale=int(r["whale"])) for r in read(steps) if r["turned"] == r["turned"] and r["clear"] >= 3 and abs(r["up"]) >= .6]


def line(Q):
    a, y = np.array([q["angle"] for q in Q]), squeeze(np.array([q["y"] for q in Q])); E = np.array([[np.abs(y - squeeze(loose(a, r, n).real)).mean() for n in SPEED] for r in DENSITY]); i, j = np.unravel_index(np.argmin(E), E.shape); k = np.argwhere(E < 1.1 * E[i, j]); return DENSITY[i], SPEED[j], E[i, j], DENSITY[k[:, 0]], SPEED[k[:, 1]]


if __name__ == "__main__":
    A = dots(*sys.argv[1:3]); plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12}); f, X = plt.subplots(4, 2, figsize=(10.4, 15.6), dpi=125, sharex=True, sharey=True); f.patch.set_facecolor(BACK); T = {}; firm = None
    print("place      sea floor  mixed  cannot tell | density over water    speed over water          turns over at, speed for a density of 1.25 | on the line's side of zero, odd | height over the line's (median)")
    for ax, P in zip(X.flat, PANELS):
        rock = len(P) > 1; Q = [d for d in A if d["place"] in P]; G = [d for d in Q if d["verdict"] == "sea floor" or rock]
        if not rock:
            r, n, e, dr, dn = line(G); turn = np.degrees(np.arcsin(min(1, np.sqrt((1 / n ** 2 - 1) / (r ** 2 - 1))))); firm = (r, n) if P == ("S9",) else firm
        else: r, n = firm
        at = lambda a: loose(np.atleast_1d(float(a)), r, n).real[0]
        odd = [(d["y"] < 0 and d["angle"] > 45) if rock else (np.sign(at(d["angle"])) != np.sign(d["y"]) and abs(d["y"] - at(d["angle"])) > .05) for d in G]; ring = [d for d in Q if d not in G]
        ax.set_facecolor(BACK); [ax.spines[s].set_visible(False) for s in ax.spines]; ax.tick_params(colors=SOFT, length=0); ax.axhline(0, color=LINE, lw=1.2)
        if not rock: ax.axvspan(10.4, 16.6, color=BAND, lw=0, zorder=0)
        a = np.arange(20 if P == ("S1 moved",) else 2, 72.1, .25); y = loose(a, r, n).real; ax.plot(a, squeeze(y), color=BLUE, lw=2.6, alpha=.85); ax.text(71.5, squeeze(y[-1]) + (.05 if rock else -.045), "the firmest mud, S9" if rock else "mud", color=BLUE, fontweight="bold", ha="right", va="bottom" if rock else "top")
        for q, kw in ((ring, dict(marker="o", mfc="none", mec=SOFT, mew=1.6, ms=8.5)), ([d for d, o in zip(G, odd) if not o], dict(marker="o", mfc=INK, mec=BACK, mew=.8, ms=7.5, alpha=.78)), ([d for d, o in zip(G, odd) if o], dict(marker="D", mfc=ORANGE, mec=BACK, mew=.8, ms=8.5))):
            if q: ax.plot([d["angle"] for d in q], squeeze(np.array([d["y"] for d in q])), ls="none", **kw)
        fits = len(G) - sum(odd); ax.set_title("Pacific: Pearl and Hermes B, Saipan, Kona" if rock else NAME.get(P[0], f"Gulf, {P[0]}"), loc="left", fontsize=13, fontweight="bold", color=INK, pad=25)
        ax.text(0, 1.03, ", ".join([f"{fits} {'as rock does' if rock else 'fit the line'}"] + ([f"{len(ring)} may be the whale"] if ring else []) + ([f"{sum(odd)} odd"] if any(odd) else [])), transform=ax.transAxes, color=SOFT, fontsize=11.5)
        k = np.array([-.8, -.4, -.2, -.05, 0, .05, .2, .4, .8]); ax.set_yticks(squeeze(k)); ax.set_yticklabels([f"{abs(v):g}" for v in k]); ax.set_ylim(squeeze(-.8), squeeze(.8)); ax.set_xlim(0, 72); ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True); ax.text(71.5, .86, "right way up", color=SOFT, ha="right", va="top", fontsize=10.5); ax.text(71.5, -.86, "upside down", color=SOFT, ha="right", va="bottom", fontsize=10.5)
        if rock: print(f"three islands: {len(G)} dots, {sum(d['y'] < 0 for d in G)} upside down, heights {min(abs(d['y']) for d in G):.2f} to {max(abs(d['y']) for d in G):.2f}, odd {sum(odd)}")
        else: same = [abs(d["y"] / at(d["angle"])) for d in G if np.sign(at(d["angle"])) == np.sign(d["y"])]; n_ = [d["verdict"] for d in Q]; print(f"{P[0]:9s} {n_.count('sea floor'):10d} {n_.count('mixed'):6d} {n_.count('cannot tell'):12d} | {r:.2f} ({dr.min():.2f} to {dr.max():.2f})   {n:.4f} ({dn.min():.4f} to {dn.max():.4f}) {turn:12.1f} {1 / np.sqrt(1 + np.sin(np.radians(turn)) ** 2 * (1.25 ** 2 - 1)):.3f} | {len(same):3d} of {len(G):2d}, {sum(odd)} | {np.median(same):.2f}")
        T[P] = len(G), sum(odd), len(ring)
    print(f"Gulf: {sum(v[0] for k, v in T.items() if len(k) == 1)} dots of the sea floor, {sum(v[1] for k, v in T.items() if len(k) == 1)} odd, {sum(v[2] for k, v in T.items() if len(k) == 1)} rings")
    for ax in X[:, 0]: ax.set_ylabel("height of the copy / click", color=SOFT)
    for ax in X[-1]: ax.set_xlabel("angle at which the sound meets the bottom, degrees", color=SOFT)
    H = [plt.Line2D([], [], ls="none", marker="o", mfc=INK, mec=BACK, ms=9), plt.Line2D([], [], ls="none", marker="o", mfc="none", mec=SOFT, mew=1.6, ms=9), plt.Line2D([], [], ls="none", marker="D", mfc=ORANGE, mec=BACK, ms=9), plt.Rectangle((0, 0), 1, 1, fc=BAND, ec="none")]
    f.legend(H, ["sea floor, as the line says", "may be the whale's own second pulse", "odd, not explained", "where that second pulse mostly falls"], loc="upper left", bbox_to_anchor=(.055, .998), ncol=2, frameon=False, fontsize=12, labelcolor=INK, handletextpad=.5, columnspacing=2.4); f.tight_layout(h_pad=1.8, w_pad=1.6, rect=(0, 0, 1, .95)); f.savefig(sys.argv[3], facecolor=BACK)
