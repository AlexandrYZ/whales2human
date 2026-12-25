#!/usr/bin/env python3
"""Every whale that was followed for three minutes or more: how far away its echo puts it, and how many of its high tones the water has swallowed.

    python3 draw_distance.py minutes.csv OUT.png "title" [every_distance.csv]
"""
import csv, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import judge

INK, SOFT, BLUE, GREY, RED = "#0b0b0b", "#6b6a63", "#2a78d6", "#9a988f", "#e34948"
WIDE, FEW = 6., 30                                      # dB off the middle line; clicks


def main(path, out, title, table=None):
    W = {}; [W.setdefault((r["deployment"], r["file"], r["whale"]), []).append(r) for r in csv.DictReader(open(path)) if r["bands"]]; W = {k: M for k, M in W.items() if len(M) >= 3}; X = judge.tones([r for M in W.values() for r in M], 4, 2); K = list(W); assert len(X) == len(K)
    d, y = np.array([x[1] for x in X]), np.array([x[2] for x in X]); n = np.array([sum(int(m["clicks"]) for m in W[k]) for k in K]); o = np.argsort(d); mid = np.empty(len(d))
    for i, j in enumerate(o): a = max(0, i - 20); mid[j] = np.median(y[o[a:i + 21]])
    off = y - mid; g = np.where(np.abs(off) <= WIDE, "line", np.where(n < FEW, "few", np.where(off > 0, "bright", "dull"))); c = judge.corr(X)
    G = [("line", f"within {WIDE:.0f} dB of the middle line", BLUE), ("few", f"off the line, fewer than {FEW} clicks", GREY), ("bright", "brighter than its distance says", "#1baf7a"), ("dull", "duller than its distance says: it may face away", "#eda100")]
    if table:
        with open(table, "w", newline="") as f: T = csv.writer(f, lineterminator="\n"); T.writerow("deployment file whale minutes clicks km tones_db off_line_db group".split()); T.writerows([*k, len(W[k]), m, round(a, 3), round(b, 1), round(e, 1), h] for k, m, a, b, e, h in zip(K, n, d, y, off, g))
    fig, ax = plt.subplots(figsize=(11.5, 7), dpi=110); ax.plot(d[o], mid[o], color=INK, lw=1.4, zorder=2)
    for h, name, q in G: k = g == h; ax.scatter(d[k], y[k], s=30, color=q, edgecolor="white", lw=.6, zorder=3, label=f"{name}: {k.sum()}")
    ax.set_xscale("log"); t = [.3, .5, 1, 2, 3, 5, 8]; ax.set_xticks(t, [f"{v:g}" for v in t]); ax.minorticks_off(); ax.set_xlabel("km from the microphone, from the echo off the sea surface alone", color=SOFT); ax.set_ylabel("dB, tones from 25 to 40 kHz less those from 10 to 16 kHz", color=SOFT); ax.grid(color="#ececea", lw=.8); ax.set_axisbelow(True); ax.tick_params(colors=SOFT)
    for s in ax.spines.values(): s.set_visible(False)
    ax.legend(loc="lower left", frameon=False, fontsize=9.5); fig.subplots_adjust(left=.08, right=.98, top=.86, bottom=.09); fig.text(.012, .955, title, fontsize=14, fontweight="bold", color=INK, va="center"); fig.text(.012, .912, "Each dot is one whale. Sea water swallows high tones, more on a longer way. So if the echo tells the distance, the dots must fall to the right.", fontsize=10.2, color=INK, va="center")
    fig.savefig(out, facecolor="white"); plt.close(fig); Image.open(out).convert("RGB").quantize(256).save(out); print(len(d), "whales, rank", f"{c[0]:+.2f} ({c[1]:+.2f} to {c[2]:+.2f})", {h: int((g == h).sum()) for h, _, _ in G}, "km", np.percentile(d, (0, 10, 50, 90, 100)).round(2))


if __name__ == "__main__": main(*sys.argv[1:])
