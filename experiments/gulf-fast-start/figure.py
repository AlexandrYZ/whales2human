#!/usr/bin/env python3
"""The picture on the page. Top: one practice hour, the depth of several whales at once from one microphone, with their calls.
Bottom: how many callers go down, beside what this test would see if they dived as off Dominica.

    python3 figure.py OUT.png [calls.csv]        fetches 340 MB of one recording; calls.csv of the test adds the bottom
"""
import csv, sys, warnings
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.ndimage import gaussian_filter
import whale as w
import score as c

warnings.simplefilter("ignore")
HOUR, FROM, TO, TOP = "20180916_002749", 1920., 2820., 300.         # s, s, ms
INK, GREY, HAIR, BLUE, ORANGE = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230"
BINS, COLUMN = 4, 2.                                               # steps, s


def echoes(name, size):
    """Mean level after the clicks of every 2 s, by delay, less the level around it. A line is a whale."""
    ny, nx = int(TOP / 1e3 * w.FB / BINS), int((TO - FROM) / COLUMN); A, N = np.zeros((ny, nx)), np.zeros((ny, nx))
    for a in np.arange(FROM, TO, 150.):
        x, o = w.sound(name, size, a - 2, a + 152); z = w.clicks(x); t, s = z["t"] + o, z["s"]; q = np.flatnonzero((s >= 20) & (t >= a) & (t < a + 150)); g = s >= 16
        R = w._rows(z["L"], np.round((t[q] - o) * w.FB).astype(int), ny * BINS, np.round((t[g] - o) * w.FB).astype(np.int64), s[g].astype("f8"), 0., 1) - s[q][:, None]; R = R.reshape(len(q), ny, BINS); F = np.isfinite(R); V = np.where(F, R, -99).max(2); base = np.maximum(-34., -s[q])[:, None]; V = np.maximum(V, base) - base
        for i, j in enumerate(((t[q] - FROM) / COLUMN).astype(int)): k = F[i].any(1); A[k, j] += V[i, k]; N[k, j] += 1
    A, N = gaussian_filter(A, (.8, 1.)), gaussian_filter(N, (.8, 1.)); M = np.where(N > .05, A / np.maximum(N, 1e-9), np.nan); M -= np.nanmedian(M[15:], 0); return M / np.maximum(np.nanpercentile(M[25:], 99, 0), 2.)


def main(out, table=None):
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": GREY, "axes.edgecolor": HAIR})
    name, size = next((n, s) for n, s, _ in w.recordings("dep01_s6") if w.stamp(n) == HOUR); M = echoes(name, size); high = [4.4, 2.1][:1 + bool(table)]; fig, ax = plt.subplots(len(high), 1, figsize=(9, sum(high)), gridspec_kw=dict(height_ratios=high), squeeze=False); a = ax[0, 0]
    ramp = LinearSegmentedColormap.from_list("b", ["#ffffff", "#cfe2fa", "#7fb2ee", "#257de0", "#0e3f7a"]); ramp.set_bad("#ffffff"); a.imshow(M, origin="upper", aspect="auto", extent=[FROM / 60, TO / 60, TOP, 0], cmap=ramp, vmin=.25, vmax=1.3, interpolation="nearest")
    for r in c.load(c.HERE / "practice-calls.csv"):
        if r["file"] == HOUR and FROM < r["start"] < TO and c.readable(r) and c.heard(r): a.plot([r["start"] / 60], [c.delay(r)], "o", mfc="white", mec=ORANGE if r["kind"] == "fast" else INK, ms=9, mew=2)
    a.set_ylim(TOP, 0); a.set_ylabel("echo delay (ms), longer = deeper"); a.set_xlabel("minutes from 00:27 UTC, 16 September 2018, recorder S6")
    a.set_title("One microphone on the bottom shows several whales and the depth of each call", loc="left", fontsize=11, fontweight="bold", color=INK, pad=22)
    for x, colour, text in ((0, ORANGE, "fast call (first five clicks in under 0.5 s)"), (.42, INK, "slower call")): a.plot([x + .01], [1.04], "o", mfc="white", mec=colour, ms=8, mew=2, transform=a.transAxes, clip_on=False); a.text(x + .028, 1.04, text, transform=a.transAxes, va="center", color=GREY, fontsize=9)
    for k in a.spines.values(): k.set_visible(False)
    if table: below(ax[1, 0], table)
    fig.tight_layout(); fig.savefig(out, dpi=130, facecolor="white")


def below(a, table):
    R = c.encounters(c.load(table)); J = {r["call"]: r["eye"] for r in csv.DictReader(open(c.HERE / "looks.csv"))}; way = {r["call"]: r["way"] for r in csv.DictReader(open(c.HERE / "ways.csv"))}; V = c.votes(R, J); share = c.hearing(c.HERE / "hearing.csv")
    W = lambda r: way.get(c.key(r), "cannot tell") if c.heard(r) else "no echo"; S = np.mean([share(r["deployment"]) * c.DIVES[r["deployment"]] for (e, k), r in V.items() if k == "fast"])
    for y, k, colour, text in ((1, "fast", ORANGE, "fast calls"), (0, "slower", INK, "slower calls")):
        X = [W(r) for (e, q), r in V.items() if q == k]; n = X.count("down"); lo, hi = c.limits(n, len(X)); a.plot([lo, hi], [y, y], color=colour, lw=2, solid_capstyle="round"); a.scatter([n / len(X)], [y], s=60, color=colour, edgecolor="white", linewidth=1.5, zorder=3); a.text(-.012, y, f"{text}, {n} of {len(X)}", ha="right", va="center", color=INK)
    a.scatter([.98 * S], [2], s=60, facecolor="white", edgecolor=GREY, linewidth=1.8, zorder=3); a.text(-.012, 2, "if fast callers dived as off Dominica", ha="right", va="center", color=INK); a.axvline(.98 * S, color=GREY, lw=1.2, ls=(0, (6, 4)), zorder=1)
    a.set_xlim(0, max(.5, .98 * S + .08)); a.set_ylim(-.6, 2.6); a.set_yticks([]); a.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}"); a.set_xlabel("callers seen going down, one vote of each kind per encounter, 95% limits"); a.set_title("In the Gulf fast callers are not on their way down", loc="left", fontsize=11, fontweight="bold", color=INK)
    for k in ("left", "right", "top"): a.spines[k].set_visible(False)


if __name__ == "__main__": main(*sys.argv[1:3])
