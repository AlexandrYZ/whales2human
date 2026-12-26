"""How much can a recorder turn before its own whales would show it? No ships. Two whales heard at the same time get the same turn, whatever the angle
between them, a common way only the cosine of it. So the product of their drifts is fitted as way * cosine + turn, as in after-turns.py.

    python3 whales_turn.py                    each group: the fit, and the fit after turns made up on purpose. After the scores, no vote

Made-up turns: one steady rate for each recording, drawn from a normal distribution with the root mean square given, added to the drift of every whale in it.
The limit is the rate at which 97.5% of the made-up worlds show more turn than the upper end of the interval of the real whales."""
import importlib
import sys

import numpy as np

import elsewhere as E

A = importlib.import_module("after-turns")
RATES, WORLDS = (0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.66), 1000
ENTRANCE = ["aeon/tracks", "aeon/sides-tracks", "aeon/last-tracks"]


def pairs(R):
    """encounter, recording, cosine, drift and error of both, weight"""
    out, k, last = [], -1, None
    for n, (site, hour, W) in enumerate(R):
        k += last is None or last[0] != site or hour - last[1] > E.BREAK
        last, Q = (site, hour), []
        for i, a in enumerate(W):
            for b in W[:i]:
                lo, hi = max(a[0, 0], b[0, 0]), min(a[-1, 0], b[-1, 0])
                if hi - lo < 120:
                    continue
                p, q = (x[(x[:, 0] >= lo) & (x[:, 0] <= hi)] for x in (a, b))
                if len(p) < E.LEAST or len(q) < E.LEAST:
                    continue
                m = lambda x: np.degrees(np.angle(np.exp(1j * np.radians(x[:, 1])).mean()))
                g = float(E.turn(m(p) - m(q)))
                if abs(g) >= E.APART:
                    Q.append((k, n, np.cos(np.radians(g)), *E.drift(p), *E.drift(q)))
        out += [(*q, len(Q) ** -0.5) for q in Q]
    return np.array(out)


def product(x, turn=0.0):
    z = [np.clip((x[:, i] + turn / 60) / x[:, i + 1], -3, 3) for i in (3, 5)]
    return z[0] * z[1]


def fit(x, y, w):
    X = np.c_[x[:, 2], np.ones(len(x))]
    return np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * y))


def look(name, x, n=2000):
    u = np.unique(x[:, 0], return_inverse=True)[1]
    rec = np.unique(x[:, 1], return_inverse=True)[1]
    r, w = np.random.default_rng(5), x[:, 7]
    real = fit(x, product(x), w)
    G = []
    for _ in range(n):
        v = np.bincount(r.integers(u.max() + 1, size=u.max() + 1), minlength=u.max() + 1)[u] * w
        if ((v > 0) & (x[:, 2] < 0)).sum() > 2:
            G.append(fit(x, product(x), v)[1])
    lo, hi = np.percentile(G, [2.5, 97.5])
    print(f"{name}: {len(x)} pairs in {u.max() + 1} encounters, median error of a drift {60 * np.median(np.r_[x[:, 4], x[:, 6]]):.2f} degrees a minute. Way {real[0]:+.2f}, turn {real[1]:+.2f} ({lo:+.2f} to {hi:+.2f})")
    out = []
    for v in RATES:
        T = np.array([fit(x, product(x, r.normal(0, v, rec.max() + 1)[rec]), w)[1] for _ in range(WORLDS)])
        out.append((v, T.mean() - real[1], np.mean(T - real[1] > hi)))
        print(f"    turns of {v:.2f} degrees a minute add {T.mean() - real[1]:+.2f} to the turn, {np.percentile(T - real[1], 2.5):+.2f} to {np.percentile(T - real[1], 97.5):+.2f}, more than the upper end in {np.mean(T - real[1] > hi):.0%}", flush=True)


if __name__ == "__main__":
    look("Northeast Channel, three recorders 2022 to 2025", pairs(E.load([E.HERE.parent / f"{p}.csv.gz" for p in ENTRANCE])))
    for p in ENTRANCE:
        look("  " + p, pairs(E.load([E.HERE.parent / f"{p}.csv.gz"])))
    look("Inside the Gulf", pairs(E.load([E.HERE.parent / f"{p}.csv.gz" for p in E.INSIDE])))
    look("Blake Escarpment 2018-2019", pairs(E.load([E.HERE / "blake-bearings.csv.gz"])))
