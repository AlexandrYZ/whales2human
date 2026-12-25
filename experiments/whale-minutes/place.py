"""Where is a whale? From three things that one recorder hears: how high its clicks come in, how high their echoes off the surface come in, and the delay between the two.

  python3 place.py lean OUT [RECORDER ...]    from what listen.py kept: how far each recorder leans, for the columns lean and toward of recorders.csv

Depth and range are two unknowns, so one of the three things is left over to check the place. The lean is the one with which click, echo and delay fit best over all whales
of a recorder. Trains of clicks with their echoes: lander.whales of @abarsegov. That echoes can be checked by their height is his idea too (#2272)."""

import collections
import multiprocessing
import pathlib
import sys

import listen
import numpy as np
from listen import far, lander
from scipy import optimize

LEAST = 8  # echoes in a minute
DEEPEST = 1500  # m. Some recorders stand on a slope, and the whales beside them can be deeper than they are


def fits(low, high, delay, bottom):
    """For heights (degrees) of clicks and echoes and delays (s): depth and range (m) that fit best, and by how much both heights are missed. Every depth has one distance
    that gives the delay, so only the depth is looked for."""
    z = np.arange(2.0, DEEPEST, 2.0)[None]
    low, high, s = (np.asarray(v, float)[:, None] for v in (low, high, np.asarray(delay) * lander.C))
    way = (4 * bottom * z - s**2) / (2 * s)  # straight to the whale, the echo needs s more
    sure = way > abs(bottom - z)
    way = np.where(sure, way, abs(bottom - z) + 1)
    miss = np.stack([np.arcsin((bottom - z) / way), np.arcsin(np.minimum((bottom + z) / (way + s), 1))])
    miss = np.degrees(miss) - np.stack([low, high])
    k = np.where(sure, (miss**2).sum(0), 1e9).argmin(1)
    r = np.arange(len(k))
    edge = (k == 0) | (k == z.shape[1] - 1) | ~sure[r, k]  # at the surface or on the bottom the best place may lie outside
    depth, way = np.where(edge, np.nan, z[0, k]), way[r, k]
    return depth, np.sqrt(np.maximum(way**2 - (bottom - z[0, k]) ** 2, 0)) + 0 * depth, miss[:, r, k]


def echoes(d, cal):
    """For every train of clicks with echoes: times of the clicks, directions of clicks and echoes, delays"""
    heard, u = lander.directions(d, cal, cal.get("snr", 11.8))
    t, height = heard[:, 0].astype(float), u @ cal["up"]
    for w in lander.whales(d, cal, cal["depth"])[0]:
        a = w["t"][w["paired"]]
        b = a + w["lag"][w["paired"]]
        i = np.searchsorted(t, a)
        j = np.clip(np.searchsorted(t, b), 1, len(t) - 1)
        j -= abs(t[j - 1] - b) < abs(t[j] - b)
        k = (abs(t[j] - b) < 0.004) & (height[j] > height[i])
        yield heard[i[k], 0], u[i[k]], u[j[k]], t[j[k]] - t[i[k]]


def minutes(d, cal):
    """The same in the middle for each train and minute: 3 numbers for the direction of the clicks, 3 for the echoes, the delay"""
    out = []
    for t, a, b, delay in echoes(d, cal):
        for m in np.unique(t // 60):
            k = t // 60 == m
            if k.sum() >= LEAST:
                out.append([*np.median(a[k], 0), *np.median(b[k], 0), np.median(delay[k])])
    return out


def misses(up, x, bottom):
    """Degrees by which heights and planes are missed. A click and its echo come in one upright plane"""
    a, b = (v / np.linalg.norm(v, axis=1)[:, None] for v in (x[:, :3], x[:, 3:6]))
    low, high = (np.degrees(np.arcsin(np.clip(v @ up, -1, 1))) for v in (a, b))
    side = np.cross(a, b)
    return np.concatenate([np.clip(fits(low, high, x[:, 6], bottom)[2], -60, 60).ravel(), np.degrees(side @ up)])


def upright(p):
    return np.array([*p, 1]) / np.sqrt(1 + p[0] ** 2 + p[1] ** 2)


def lean(x, recording, bottom):
    """The vertical that fits best. A recording counts as much as five minutes at most, and the mast has one weak vote"""
    n = collections.Counter(recording)
    w = np.tile([min(1, (5 / n[k]) ** 0.5) for k in recording], 3)
    miss = lambda p: np.r_[misses(upright(p), x, bottom) * w, np.degrees(np.arctan(p)) / 10]
    starts = (0, 0), (0.2, 0), (-0.2, 0), (0, 0.2), (0, -0.2)
    return upright(min((optimize.least_squares(miss, s, loss="soft_l1", f_scale=2, diff_step=0.01) for s in starts), key=lambda f: f.cost).x)


def recorder(job):
    folder, name = job
    cal, rows = listen.ARRAYS[name], []
    for n, p in enumerate(sorted((pathlib.Path(folder) / name).glob("*Z.npz"))):
        with np.load(p) as z:
            d = z["d"]
        if 60 <= len(d) <= listen.MOST:
            rows += [[n, *m] for m in minutes(d[d[:, 8] < far.KHZ], cal)]
    if len({r[0] for r in rows}) < 4:
        return f"{name:12s} only {len(rows)} minutes with echoes"
    rows = np.array(rows)
    say = lambda v: f"{np.degrees(np.arccos(v[2])):.1f} toward {np.degrees(np.arctan2(v[1], v[0])):.0f}"
    of = lambda k: lean(rows[k, 1:], rows[k, 0], cal["depth"])
    every, odd = np.ones(len(rows), bool), np.unique(rows[:, 0], return_inverse=True)[1] % 2 == 1
    v, a, b = of(every), of(odd), of(~odd)
    apart = np.degrees(np.arccos(np.clip(a @ b, -1, 1)))
    off = [np.median(abs(misses(u, rows[:, 1:], cal["depth"])[: 2 * len(rows)])) for u in (np.array([0, 0, 1.0]), v)]
    return f"{name:12s} leans {say(v)}, halves {say(a)} and {say(b)}, {apart:.1f} apart; heights missed by {off[0]:.1f} with the mast, {off[1]:.1f} now; {len(rows)} minutes, {len(set(rows[:, 0]))} recordings"


if __name__ == "__main__":
    if sys.argv[1:2] != ["lean"] or len(sys.argv) < 3:
        sys.exit(__doc__)
    with multiprocessing.Pool(2) as pool:
        for line in pool.imap(recorder, [(sys.argv[2], r) for r in sys.argv[3:] or listen.ARRAYS]):
            print(line, flush=True)
