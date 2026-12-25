#!/usr/bin/env python3
"""The picture at the top of the page: the three ways of a click, one whale minute by minute, and what a listener gains.

    python3 figure.py pacific_pairs.csv whales.csv minutes.csv CURVES.npz "deployment file whale" OUT.png
"""
import csv, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import judge, who

INK, SOFT, BLUE, ORANGE, GREEN, GREY = "#0b0b0b", "#6b6a63", "#2a78d6", "#eb6834", "#1baf7a", "#c9c8c2"


def sketch(a):
    x = np.linspace(0, 10, 400); a.fill_between(x, 6.6 + .07 * np.sin(5 * x) + .04 * np.sin(11 * x + 1), 0, color="#eef4fb", lw=0); a.plot(x, 6.6 + .07 * np.sin(5 * x) + .04 * np.sin(11 * x + 1), color=BLUE, lw=1.2); a.fill_between(x, 0, .55, color="#e6dcc8", lw=0)
    w, m = (1.6, 3.6), (8.6, 1.45); up = w[0] + (m[0] - w[0]) * (6.6 - w[1]) / ((6.6 - w[1]) + (6.6 - m[1])), 6.6; dn = w[0] + (m[0] - w[0]) * (w[1] - .55) / ((w[1] - .55) + (m[1] - .55)), .55
    for p, c, s in (((w, m), INK, "-"), ((w, up, m), BLUE, "-"), ((w, dn, m), ORANGE, "-")): a.plot(*zip(*p), color=c, lw=2, ls=s)
    a.add_patch(matplotlib.patches.Ellipse((w[0] - .55, w[1]), 1.7, .5, angle=-12, color="#3c4a57")); a.plot([m[0], m[0]], [.55, m[1]], color=SOFT, lw=1); a.plot(*m, "o", color=INK, ms=7)
    a.text(8.75, 1.62, "microphone,\n10 m above\nthe ground", fontsize=9.5, color=INK, va="bottom"); a.text(.35, 4.0, "whale", fontsize=10, color=INK); a.text(6.55, 5.15, "off the surface:\nthe later, the deeper\nand nearer the whale", fontsize=10, color=BLUE, va="center"); a.text(5.1, 2.62, "straight", fontsize=10, color=INK); a.text(1.5, 1.05, "off the ground:\nat most 13 ms later", fontsize=10, color="#b8481c", va="center"); a.set_xlim(0, 10.4); a.set_ylim(0, 7); a.axis("off")


def one_whale(a, path, name, minutes, rows):
    d, f, w = name.split(); z = np.load(path); C, x = z["c" + w], z["x"]; Q = [r for r in minutes if (r["deployment"], r["file"], r["whale"]) == (d, f, w)]; t = np.arange(len(C)); r = next(r for r in rows if (r["deployment"], r["file"], r["whale"]) == (d, f, w))
    a.imshow(np.clip(C, 0, 8), aspect="auto", extent=[x[0], x[-1], len(C) - .5, -.5], cmap="Blues", vmin=0, vmax=9, interpolation="nearest"); g = np.array([float(q["way_right"]) for q in Q]); a.plot(g - .28, t, color=ORANGE, lw=1.6); a.plot(g + .28, t, color=ORANGE, lw=1.6)
    own = float(r["right1"].split()[0]); near = abs(own - g[0]) < 1.8; left = own < g[0]
    for p, words, c, first in ((own, "the whale's own pulse\nstays", INK, left), (g[0], "the copy off the ground\nmoves as it swims", "#b8481c", not left)): a.text(p + (0 if not near else -.12 if first else .12), -.75, words, ha="center" if not near else "right" if first else "left", va="bottom", fontsize=10, color=c)
    a.set_xlabel("ms after the click", color=SOFT, fontsize=9.5); a.set_ylabel("minutes", color=SOFT, fontsize=9.5); a.tick_params(colors=SOFT, labelsize=9)
    for s in a.spines.values(): s.set_visible(False)


def calls(a, path):
    P = list(csv.DictReader(open(path))); O = [p for p in P if p["kind"] != "row"]; twice = [p for p in O if p["kind"] == "copy"]; echo = sum(abs(float(p["lag_ms"])) >= 1 for p in twice); n = [echo, len(twice) - echo, len(O) - len(twice)]; left = 0
    for k, c, s in zip(n, (ORANGE, "#f6b48f", GREY), ("a call and its echo", "listed twice", "two whales, or open")): a.barh(0, k - .15, left=left, color=c, height=.5); a.text(left + k / 2, 0, k, ha="center", va="center", fontsize=12, color=INK, fontweight="bold"); a.text(left + k / 2, -.38 if k > 2 else .42, s, ha="center", va="top" if k > 2 else "bottom", fontsize=9.5, color=INK); left += k
    a.axvline(len(O) / 3, color=INK, lw=1, ls=":", ymin=.32, ymax=.68); a.text(len(O) / 3, .62, "a third, the line of the plan", fontsize=8.8, color=SOFT, ha="center", va="bottom"); a.set_xlim(0, len(O)); a.set_ylim(-.95, 1.1); a.axis("off"); return len(O)


def lengths(a, rows):
    day, A, _ = judge.twice(rows); B = [("echo left in", A["raw"], GREY), ("echo of another whale taken out", A["sham"], GREY), ("taken out, wrong ground", (A["sand"] + A["rock"]) / 2, "#f6b48f"), ("taken out, right ground", A["right"], ORANGE)]
    for i, (n, v, c) in enumerate(B): m, lo, hi, _ = judge.draws(day, v); a.plot([100 * lo, 100 * hi], [-i, -i], color=c, lw=5, solid_capstyle="round", zorder=2); a.plot(100 * m, -i, "o", color=INK, ms=6, zorder=3); a.text(100 * m, -i + .2, f"{100 * m:.0f}", ha="center", va="bottom", fontsize=10, color=INK); a.text(-.02, -i, n, transform=a.get_yaxis_transform(), ha="right", va="center", fontsize=9.5, color=INK)
    a.set_ylim(-3.5, .7); a.set_yticks([]); a.set_xlabel(f"of 100 whales, two readings agree ({len(day)} whales)", fontsize=9.5, color=SOFT); a.tick_params(colors=SOFT, labelsize=9); a.set_axisbelow(True); a.grid(axis="x", color="#ececea", lw=.8)
    for s in a.spines.values(): s.set_visible(False)


def address(a, minutes):
    q = judge.deep(minutes, shams=2, runs=2); d, z = q["km_both"], q["depth"]; s = a.scatter(d, z, c=np.clip(q["tones"], -24, -4), cmap=matplotlib.colors.LinearSegmentedColormap.from_list("one", ["#b7d3f6", "#3987e5", "#0d366b"]), s=20, edgecolor="white", lw=.4); a.set_xscale("log"); t = [.3, .5, 1, 2, 5, 10]; a.set_xticks(t, [f"{v:g}" for v in t]); a.minorticks_off(); a.invert_yaxis(); a.set_xlabel("km away, from both echoes", fontsize=9.5, color=SOFT); a.set_ylabel("m deep", fontsize=9.5, color=SOFT); a.tick_params(colors=SOFT, labelsize=9); a.grid(color="#ececea", lw=.8); a.set_axisbelow(True)
    for e in a.spines.values(): e.set_visible(False)
    b = a.figure.colorbar(s, ax=a, pad=.02, shrink=.9); b.outline.set_visible(False); b.set_label("high tones left, dB", fontsize=9, color=SOFT); b.ax.tick_params(colors=SOFT, labelsize=8.5); return len(d)


def main(pairs, whales, minutes, curves, name, out):
    M, V = (list(csv.DictReader(open(f))) for f in (minutes, whales)); fig = plt.figure(figsize=(14, 9.6), dpi=110)
    sketch(fig.add_axes([.02, .50, .47, .42])); one_whale(fig.add_axes([.565, .555, .415, .315]), curves, name, M, V); n = calls(fig.add_axes([.02, .06, .27, .31]), pairs); lengths(fig.add_axes([.485, .10, .165, .27]), V); k = address(fig.add_axes([.72, .10, .25, .27]), M)
    for x, words in ((.02, f"Who is calling? {n} pairs of overlapping calls"), (.32, "How long is the whale?"), (.72, f"How far and how deep? {k} whales")): fig.text(x, .40, words, fontsize=13, fontweight="bold", color=INK)
    fig.text(.02, .965, "Every click arrives three times", fontsize=13, fontweight="bold", color=INK); fig.text(.565, .965, "One whale, minute by minute: what follows its click", fontsize=13, fontweight="bold", color=INK); fig.savefig(out, facecolor="white"); plt.close(fig); Image.open(out).convert("RGB").quantize(256).save(out)


if __name__ == "__main__": main(*sys.argv[1:])
