#!/usr/bin/env python3
"""The three pictures, places.png, course.png and books.png, from the tables beside this program: python3 figure.py FOLDER [whales.csv courses.csv]"""
import csv, pathlib, sys
from collections import defaultdict
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import gulf
from rules import column, load, middles

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#c4c4c4", "axes.linewidth": .8, "text.color": "#191919", "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, ORANGE, INK, SOFT, PALE = "#257de0", "#f47230", "#191919", "#666666", "#d4d4d4"
PLACES = ["S1 moved", "S9 moved", "S3", "S6", "S3 moved", "S1", "S9", "S7"]; HERE = gulf.HERE
SOIL = {0: (0, .04, "center"), 1: (.3, -.035, "left"), 2: (.5, -.03, "left"), 3: (.2, -.045, "center"), 4: (.4, -.045, "center"), 5: (0, -.045, "center")}; MUD = -26.2, .36; BESIDE = {}          # where the names stand


def tidy(a):
    a.grid(color="#ececec", lw=.7); a.set_axisbelow(True)
    for s in ("top", "right"): a.spines[s].set_visible(False)


def points(R): p, _, x = middles(R, column(R, "all_db")); return np.array(p), x, middles(R, column(R, "stretch"))[2]


def places(R, Q):
    """Every recording by its two numbers, one panel a place, the others in grey behind it."""
    p, x, y = points(R); q, u, v = points(Q); f, A = plt.subplots(2, 4, figsize=(12.4, 6.9), sharex=True, sharey=True, facecolor="white"); f.subplots_adjust(.062, .085, .99, .835, .07, .2)
    for a, name in zip(A.flat, PLACES):
        k = p == name; j = q == name; a.plot(x[~k], y[~k], "o", color=PALE, ms=4.5, mec="white", mew=.4, zorder=1); a.plot(u[j], v[j], "o", mfc="white", mec=ORANGE, mew=1.5, ms=7, zorder=3); a.plot(x[k], y[k], "o", color=BLUE, ms=7.5, mec="white", mew=.9, zorder=4)
        if k.any(): a.axvline(np.median(x[k]), color=BLUE, lw=1, ls=(0, (4, 3)), zorder=2); a.axhline(np.median(y[k]), color=BLUE, lw=1, ls=(0, (4, 3)), zorder=2)
        a.set_title(name, loc="left", fontsize=11, weight="bold", pad=6); a.set_title(f"{k.sum()} new, {j.sum()} earlier" if j.any() else f"{k.sum()} new", loc="right", fontsize=9, color=SOFT, pad=6); tidy(a)
    A[0, 0].set(xlim=(-39, -9), ylim=(-.04, 1.04)); A[0, 0].set_yticks([0, .25, .5, .75, 1.]); A[0, 0].set_xticks([-35, -30, -25, -20, -15, -10])
    f.supxlabel("what comes back, in decibels of the click (-20 is a hundredth, -30 a thousandth)", fontsize=10, color=SOFT, y=.012); f.supylabel("the stretch: share that comes late", fontsize=10, color=SOFT, x=.008)
    f.legend([Line2D([], [], marker="o", ls="", color=BLUE, ms=8, mec="white"), Line2D([], [], marker="o", ls="", mfc="white", mec=ORANGE, mew=1.5, ms=7.5), Line2D([], [], marker="o", ls="", color=PALE, ms=6), Line2D([], [], color=BLUE, lw=1.2, ls=(0, (4, 3)))], ["a new recording", "a recording of T-2959", "the new recordings of the other places", "middle of the place"], loc="upper left", bbox_to_anchor=(.055, .995), ncol=4, frameon=False, fontsize=10.5, handletextpad=.3, columnspacing=2); f.savefig(OUT / "places.png", dpi=170); plt.close(f)


def curves(file, R):
    W = {(r["recording"], int(r["whale"])): r for r in R}; A = defaultdict(list); G = csv.reader(open(file)); x = np.array([float(v) for v in next(G)[2:]])
    for r in G:
        w = W.get((r[0], int(r[1])))
        if w: A[w["place"], w["recording"]].append([float(v) for v in r[2:]])
    B = defaultdict(list); [B[p].append(np.median(v, 0)) for (p, _), v in A.items()]; return x, {p: np.mean(v, 0) for p, v in B.items()}


def course(R, Q, new, old, copy):
    """The mean course of the echo at every place, and how a perfect copy of the click would look."""
    x, N = curves(new, R); _, O = curves(old, Q); C = np.array([[float(r["ms"]), float(r["middle"])] for r in csv.DictReader(open(copy))]); f, A = plt.subplots(2, 4, figsize=(12.4, 6.3), sharex=True, sharey=True, facecolor="white"); f.subplots_adjust(.062, .09, .99, .835, .07, .22); k = (x > -.51) & (x < 2.21); full = lambda y: y[(x >= -.21) & (x <= 2.21)].sum() * .05
    c = np.interp(np.abs(x), C[:, 0], C[:, 1], right=0)
    for a, name in zip(A.flat, PLACES):
        a.fill_between(x[k], 0, c[k] / full(c), color="#e3e3e3", lw=0, zorder=1)
        if name in O: a.plot(x[k], O[name][k] / full(O[name]), color=ORANGE, lw=1.4, zorder=2)
        if name in N: a.plot(x[k], N[name][k] / full(N[name]), color=BLUE, lw=2.2, zorder=3)
        a.set_title(name, loc="left", fontsize=11, weight="bold", pad=6); tidy(a)
    A[0, 0].set(xlim=(-.5, 2.2), ylim=(-.08, 2.6)); f.supxlabel("milliseconds after the first return", fontsize=10, color=SOFT, y=.012); f.supylabel("share of the energy for each millisecond", fontsize=10, color=SOFT, x=.008)
    f.legend([Line2D([], [], color=BLUE, lw=2.4), Line2D([], [], color=ORANGE, lw=1.6), Line2D([], [], color="#e3e3e3", lw=9)], ["the echo, new recordings", "the echo, recordings of T-2959", "a perfect copy of the click"], loc="upper left", bbox_to_anchor=(.055, .995), ncol=3, frameon=False, fontsize=10.5, handletextpad=.6, columnspacing=2); f.savefig(OUT / "course.png", dpi=170); plt.close(f)


def meaning(R):
    """The places beside what the books expect of gravel, sand and mud, for sound that comes in at 30 degrees. The whales of the middle are at about that angle."""
    B = [r for r in csv.DictReader(open(HERE / "books.csv")) if r["angle"] == "30"]; way = {s: np.array([[float(r["what_comes_back_db"]), float(r["stretch"])] for r in B if r["share_inside"] == s]) for s in ("0.001", "0.004")}; name = [r["ground"] for r in B if r["share_inside"] == "0.001"]; rng = np.random.default_rng(5)
    f, a = plt.subplots(figsize=(9.6, 5.8), facecolor="white"); f.subplots_adjust(.075, .11, .985, .925)
    a.fill(np.r_[way["0.001"][:, 0], way["0.004"][::-1, 0]], np.r_[way["0.001"][:, 1], way["0.004"][::-1, 1]], color="#ececec", lw=0, zorder=1)
    for s in way: a.plot(*way[s].T, "-", color="#9a9a9a", lw=1.5, zorder=2); a.plot(*way[s].T, "o", color="#9a9a9a", ms=5, mec="white", mew=.8, zorder=2)
    for i, (dx, dy, h) in SOIL.items(): a.text(way["0.001"][i, 0] + dx, way["0.001"][i, 1] + dy, name[i], color=SOFT, fontsize=9.5, ha=h, va="center", zorder=5)
    a.text(*MUD, "mud", color=SOFT, fontsize=9.5, ha="center", va="center", zorder=5); p, x, y = points(R); D = lambda v: np.quantile(np.median(v[rng.integers(0, len(v), (4000, len(v)))], 1), [.025, .975])
    for q in sorted(set(p)):
        X, Y = x[p == q], y[p == q]; m = np.median(X), np.median(Y); a.plot(D(X), [m[1]] * 2, color=BLUE, lw=1.2, alpha=.55, zorder=3); a.plot([m[0]] * 2, D(Y), color=BLUE, lw=1.2, alpha=.55, zorder=3); a.plot(*m, "o", color=BLUE, ms=9, mec="white", mew=1.4, zorder=4); u, v = BESIDE.get(q, (7, 6)); a.annotate(q, m, xytext=(u, v), textcoords="offset points", ha="left" if u > 0 else "right", fontsize=9.5, color=INK, zorder=6)
    tidy(a); a.set(xlim=(-37, 0), ylim=(0, 1), xlabel="what comes back, in decibels of the click", ylabel="the stretch: share that comes late"); f.legend([Line2D([], [], marker="o", color=BLUE, lw=1.2, ms=8, mec="white"), Line2D([], [], marker="o", color="#9a9a9a", lw=1.5, ms=5, mec="white")], ["a place in the Gulf, with the range of its middle", "what books expect, from gravel (right) to clay (left)"], loc="upper left", bbox_to_anchor=(.065, 1.), ncol=2, frameon=False, fontsize=10, handletextpad=.6, columnspacing=2.2); f.savefig(OUT / "books.png", dpi=170); plt.close(f)


if __name__ == "__main__":
    OUT = pathlib.Path(sys.argv[1]); new, line = sys.argv[2:4] if sys.argv[2:] else (HERE / "whales.csv", HERE / "courses.csv"); R, Q = load(new), load(HERE / "earlier.csv"); places(R, Q); course(R, Q, line, HERE / "earlier_courses.csv", HERE / "copy.csv"); meaning(R)
