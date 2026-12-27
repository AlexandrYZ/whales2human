#!/usr/bin/env python3
"""The pictures places.png, course.png and sonar.png from the tables beside this program: python3 figure.py counted.csv courses.csv FOLDER [sonar.csv]"""
import csv, pathlib, sys
from collections import defaultdict
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import islands
from rules import column, rest
from verdict import RECORDINGS, load, rule2, strengths, units

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#c4c4c4", "axes.linewidth": .8, "text.color": "#191919", "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, ORANGE, INK, SOFT, PALE = "#257de0", "#f47230", "#191919", "#666666", "#b9d5f6"
NAMES = {"PHR A": "Pearl and\nHermes A", "PHR B": "Pearl and\nHermes B", "PHR B north": "Pearl and\nHermes B,\nnorth", "PHR B south": "Pearl and\nHermes B,\nsouth", "Wake east": "Wake,\neast", "Wake west": "Wake,\nwest"}


def tidy(a):
    a.grid(color="#ececec", lw=.7); a.set_axisbelow(True)
    for s in ("top", "right"): a.spines[s].set_visible(False)


def middles(R, k):
    """place, hydrophone: its recordings, the angle taken out, moved back to the usual height of the number."""
    y = rest(R, column(R, k)) + np.median(column(R, k)); A = defaultdict(lambda: defaultdict(list)); [A[r["place"], r["hydrophone"]][r["recording"]].append(v) for r, v in zip(R, y)]; return {u: np.array([np.median(v) for v in x.values()]) for u, x in A.items()}


def places(R, out):
    """A column for each hydrophone, side by side for each place."""
    M = {k: middles(R, k) for k in ("all_db", "stretch")}; U = {k: units(R, k) for k in M}; order = sorted({p for p, _ in M["all_db"]}, key=lambda p: -np.median([np.median(v) for (q, _), v in M["all_db"].items() if q == p])); f, A = plt.subplots(2, 1, figsize=(12.4, 7.4), sharex=True, facecolor="white"); f.subplots_adjust(.062, .1, .99, .845, hspace=.1)
    for a, k in zip(A, M):
        x = 0; ticks = []
        for p in order:
            H = sorted(h for q, h in M[k] if q == p); full = [np.median(M[k][p, h]) for h in H if len(M[k][p, h]) >= RECORDINGS]
            if full: a.plot([x - .45, x + len(H) - .55], [np.median(full)] * 2, color=ORANGE, lw=2, zorder=2, solid_capstyle="butt")
            for i, h in enumerate(H): v = M[k][p, h]; e = len(v) >= RECORDINGS; a.plot(np.full(len(v), x + i) + np.linspace(-.18, .18, len(v))[np.argsort(np.argsort(v * 1.7 % 1))], v, "o", color=PALE, ms=4, mec="white", mew=.4, zorder=3); a.plot(x + i, np.median(v), "o", color=BLUE if e else "white", ms=8.5, mec="white" if e else BLUE, mew=1.2, zorder=4); ticks.append((x + i, h))
            if a is A[0]: a.text(x + (len(H) - 1) / 2, 1.02, NAMES.get(p, p), transform=a.get_xaxis_transform(), ha="center", va="bottom", fontsize=9.5, weight="bold", linespacing=1.05)
            x += max(len(H), 2.2) + .6 if len(H) == 1 else len(H) + .8; a.axvline(x - .85, color="#dcdcdc", lw=.8, zorder=1)
        tidy(a); a.grid(axis="x", visible=False)
    A[1].set_xticks([t for t, _ in ticks], [h for _, h in ticks], fontsize=8.5); A[1].set_xlim(-.7, x - .9); A[0].set_ylabel("what comes back, in dB of the click"); A[1].set_ylabel("the stretch: share that comes late"); A[1].set_ylim(-.04, 1.1); A[1].set_yticks([0, .25, .5, .75, 1]); f.supxlabel("number of the hydrophone", fontsize=10, color=SOFT, y=.012)
    f.legend([Line2D([], [], marker="o", ls="", color=BLUE, ms=8.5, mec="white"), Line2D([], [], marker="o", ls="", mfc="white", mec=BLUE, mew=1.2, ms=8), Line2D([], [], marker="o", ls="", color=PALE, ms=5), Line2D([], [], color=ORANGE, lw=2)], ["a hydrophone, middle of its recordings", "with fewer than three recordings, does not count", "a recording", "middle of the place"], loc="upper left", bbox_to_anchor=(.05, 1.), ncol=4, frameon=False, fontsize=10, handletextpad=.5, columnspacing=1.8); f.savefig(out / "places.png", dpi=170); plt.close(f)


def course(R, file, out):
    """The course of the echo at every place, a line for each hydrophone with three recordings or more. All of the energy from .2 ms before the first return to 2.2 ms after it is 1."""
    W = {(r["recording"], int(r["whale"])): r for r in R}; A = defaultdict(lambda: defaultdict(list)); G = csv.reader(open(file)); x = np.array([float(v) for v in next(G)[2:]]); k = (x > -.21) & (x < 2.21); q = (x > -.41) & (x < 2.21)
    for r in G:
        if w := W.get((r[0], int(r[1]))): A[w["place"], w["hydrophone"]][w["recording"]].append([float(v) for v in r[2:]])
    N = {u: np.mean([np.median(v, 0) for v in a.values()], 0) for u, a in A.items() if len(a) >= RECORDINGS}; N = {u: y / (y[k].sum() * .05) for u, y in N.items()}; M = defaultdict(list); [M[p].append(y) for (p, _), y in N.items()]; P = list(M)
    f, a = plt.subplots(-(-len(P) // 5), 5, figsize=(12.4, .9 + 2.75 * -(-len(P) // 5)), sharex=True, sharey=True, facecolor="white", squeeze=False); f.subplots_adjust(.058, .1, .99, .87, .08, .24); [b.set_visible(False) for b in a.flat[len(P):]]
    for b, p in zip(a.flat, P): b.fill_between(x[q], 0, np.mean([np.mean(M[o], 0) for o in P if o != p], 0)[q], color="#e3e3e3", lw=0, zorder=1); [b.plot(x[q], y[q], color=BLUE, lw=1.4, alpha=.75, zorder=3) for y in M[p]]; b.set_title(NAMES.get(p, p).replace("\n", " "), loc="left", fontsize=9.5, weight="bold", pad=5); b.set_title(f"{len(M[p])}", loc="right", fontsize=9, color=SOFT, pad=5); tidy(b)
    a[0, 0].set(xlim=(-.4, 2.2), ylim=(-.05, None)); f.supxlabel("milliseconds after the first return", fontsize=10, color=SOFT, y=.012); f.supylabel("share of the energy for each millisecond", fontsize=10, color=SOFT, x=.006)
    f.legend([Line2D([], [], color=BLUE, lw=1.8), Line2D([], [], color="#e3e3e3", lw=9)], ["a hydrophone at this place, mean of its recordings", "mean of the other places"], loc="upper left", bbox_to_anchor=(.05, .995), ncol=2, frameon=False, fontsize=10, columnspacing=2.2); f.savefig(out / "course.png", dpi=170); plt.close(f)


def judge(R, sonar, out, beside={}):
    """Each site: the strength of its ground by the ship's sonar, and what it sends back of the whales' clicks."""
    J = strengths(sonar); S, r, p, G = rule2(R, "all_db", J); mid = np.median(column(R, "all_db")); f, a = plt.subplots(figsize=(7.6, 5.2), facecolor="white"); f.subplots_adjust(.105, .125, .97, .96)
    for q in S: a.plot(J[q], G[q] + mid, "o", color=BLUE, ms=11, mec="white", mew=1.5, zorder=3); u, v = beside.get(q, (9, 6)); a.annotate(NAMES.get(q, q).replace("\n", " "), (J[q], G[q] + mid), xytext=(u, v), textcoords="offset points", ha="left" if u > 0 else "right", fontsize=10)
    tidy(a); a.margins(.14); a.set(xlabel="strength of the ground in the ship's sonar, dB (one scale for both ships)", ylabel="what comes back of the whales' clicks, dB"); f.savefig(out / "sonar.png", dpi=170); plt.close(f)


if __name__ == "__main__":
    R, out = load(sys.argv[1]), pathlib.Path(sys.argv[3]); out.mkdir(exist_ok=True); places(R, out); course(R, sys.argv[2], out)
    if sys.argv[4:]: judge(R, sys.argv[4], out)
