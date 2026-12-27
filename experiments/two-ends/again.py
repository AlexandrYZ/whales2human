"""Does the depth of a hunting whale foretell how deep a surely different whale hunts later? The rule for "different" by the places at the two ends. See plan.md.

    python3 again.py count      pairs, whales, days. No depth is compared
    python3 again.py power      depths drawn anew at the places and times of the test whales: how often would the plan hold?
    python3 again.py score      once

The program of the first test (../depth-ahead/ahead.py) does the scores, with the depths freed of range and bearing recorder by recorder (../own-recorder)."""
import csv
import gzip
import io
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "depth-ahead"))
import ahead as A  # noqa: E402

FAST = A.SPEED / (1 - A.SPEED / 1500)       # m of way per second between two arrivals, for a whale at 2.5 m/s that swims towards the recorder
ROWS = list(csv.DictReader(io.TextIOWrapper(gzip.open(HERE / "ends.csv.gz"))))


class Later(A.Later):
    """pairs of an earlier and a later whale. rule "first": as published. "ends": the end of the one is farther from the start of the other than a whale can swim
    from the first click of the one place to the last of the other, and SPARE. "both": both rules. "whole": T-3784 of @weals-theater, without their finer bound"""

    def __init__(self, season, rule="ends", spare=A.SPARE, fast=FAST):
        r = [q for q in ROWS if q["deployment"] in A.SEASONS[season]]
        self.W = W = A.E.Whales([(q["deployment"], q["file"], float(q["depth"]), float(q["range"]), float(q["bearing"])) for q in r])
        W.station = W.dep.copy()
        t = np.array([A.datetime.strptime(q["file"], "%Y%m%dT%H%M%S").replace(tzinfo=A.timezone.utc).timestamp() for q in r])
        g = {k: np.array([float(q[k]) for q in r]) for k in ("first", "last", "x0", "y0", "from0", "till0", "off0", "x1", "y1", "from1", "till1", "off1")}
        self.first, self.last = t + g["first"], t + g["last"]
        I, J = [], []
        for s in dict.fromkeys(W.dep):
            k = np.flatnonzero(W.dep == s)
            i, j = np.meshgrid(k, k, indexing="ij")
            wait = self.first[j] - self.last[i]
            m = (wait >= A.SOON) & (wait < A.LATE)
            I.append(i[m]), J.append(j[m])
        i, j = np.concatenate(I), np.concatenate(J)
        wait = self.first[j] - self.last[i]
        middle = np.hypot(W.x[i] - W.x[j], W.y[i] - W.y[j])
        ends = np.hypot(g["x1"][i] - g["x0"][j], g["y1"][i] - g["y0"][j])
        most = fast * (t[j] + g["till0"][j] - t[i] - g["from1"][i] + 1)
        length = fast * (self.last - self.first + 1)
        first = middle > A.SPEED * wait + A.SPARE
        ok = {"first": first, "ends": ends > most + spare, "both": first & (ends > most + spare), "reach": first & (ends <= most + spare), "whole": first & (middle > fast * (wait + 1) + 2 * length[i] + 2 * length[j] + spare)}[rule]
        self.i, self.j, self.wait, self.apart = i[ok], j[ok], wait[ok] / 60, ends[ok] / 1e3
        self.names, self.day = np.unique(W.day[self.j], return_inverse=True)
        self.heavy = np.isin(self.names[self.day], A.HEAVY)
        self.off = g["off0"], g["off1"]


def count():
    P = Later("test")
    print(f"clicks at an end lie from their place: middle {np.median(np.r_[P.off]):.0f} m, one in twenty more than {np.percentile(np.r_[P.off], 95):.0f} m")
    for season in A.SEASONS:
        for rule, say in (("first", "as published"), ("whole", "whole tracks (T-3784, simple bound)"), ("ends", "by the ends"), ("both", "as published and by the ends"), ("reach", "as published, but within reach by the ends")):
            P = Later(season, rule)
            w = np.bincount(P.day, 1 / np.bincount(P.j)[P.j])
            print(f"{season}, {say}: {len(P.i)} pairs, {len(set(P.j))} later whales on {len(w)} days worth {w.sum() ** 2 / (w ** 2).sum():.1f} equal ones, without the two heavy days {len(set(P.j[~P.heavy]))} later whales")


def draw(a):
    amount, seed = a
    P = Later("test")
    rng, W, t = np.random.default_rng(seed), P.W, (P.first + P.last) / 120
    d = np.zeros(len(t))
    for q in dict.fromkeys(W.day):
        k = np.flatnonzero(W.day == q)
        s = np.hypot(W.x[k][:, None] - W.x[k], W.y[k][:, None] - W.y[k]) / 1e3
        C = amount * np.exp(-(s / 3.5) ** 2 - ((t[k][:, None] - t[k]) / 70) ** 2) + (1 - amount + 1e-6) * np.eye(len(k))
        d[k] = np.linalg.cholesky(C) @ rng.normal(size=len(k))
    x, y, k = A.slope(P, d)
    b, n = 0.41, k.max() + 1
    e, v = np.bincount(k, y ** 2 - (y - b * x) ** 2, n), np.bincount(k, y ** 2, n)
    q = rng.integers(n, size=(500, n))
    return A.held(P.planned(d, 500, seed)), np.percentile(e[q].sum(1) / v[q].sum(1), 2.5) > 0


def power(n=200):
    with Pool() as pool:
        for amount in (0.62, 0.35, 0.0):
            r = np.array(pool.map(draw, [(amount, s) for s in range(int(n))]))
            print(f"likeness {amount:.2f} side by side, fading over 3.5 km and 70 min: likeness holds in {r[:, 0].mean():.0%}, forecast in {r[:, 1].mean():.0%}, both in {r.all(1).mean():.0%} of {n} draws")


def gain(rule, spare=A.SPARE, only=None):
    """squared error saved on the later whales, the multiple learned on the development seasons by the same rule"""
    x, y, _ = A.slope(*(lambda Q: (Q, Q.W.plain()))(Later("development", rule, spare)))
    b = (x * y).sum() / (x * x).sum()
    P = Later("test", rule, spare)
    d = P.W.plain()
    if only is not None:
        m = np.isin(P.j, only)
        P.i, P.j = P.i[m], P.j[m]
    x, y, k = A.slope(P, d)
    e, v = np.bincount(k, y ** 2 - (y - b * x) ** 2), np.bincount(k, y ** 2)
    q = np.random.default_rng(1).integers(len(e), size=(A.REPS, len(e)))
    return b, e.sum() / v.sum(), *np.percentile(e[q].sum(1) / v[q].sum(1), [2.5, 97.5]), len(y)


def score():
    P = Later("test")
    d = P.W.plain()
    p, g = P.planned(d), gain("ends")
    print(f"by the ends\n  earlier and later whale: {A.text(p[0])}\n  without 10 and 11 September 2018: {A.text(p[1])}\n  less the usual course of the day and strangers at the spot: {A.text(p[2])}")
    print(f"  forecast {g[0]:.2f} times the mean of the earlier whales: {g[1]:+.1%} of the squared error ({g[2]:+.1%} to {g[3]:+.1%}), {g[4]} later whales")
    print("  STANDS" if A.held(p) and g[2] > 0 else "  NOT SHOWN FOR SURELY DIFFERENT WHALES")
    print("without a vote")
    targets = np.unique(P.j)
    for rule, say in (("first", "as published"), ("both", "as published and by the ends"), ("reach", "as published, but within reach by the ends"), ("whole", "whole tracks, simple bound")):
        Q = Later("test", rule)
        g, h = gain(rule), gain(rule, only=targets)
        print(f"  {say}: {A.text(Q.likeness(d, Q.draws(A.REPS)))}; forecast {g[1]:+.1%} ({g[2]:+.1%} to {g[3]:+.1%}), on the later whales of the test above {h[1]:+.1%} ({h[2]:+.1%} to {h[3]:+.1%}, {h[4]})")
    for spare in (0, 150, 600, 1000):
        Q = Later("test", "ends", spare)
        g = gain("ends", spare)
        print(f"  spare way {spare} m: {A.text(Q.likeness(d, Q.draws(A.REPS)))}; forecast {g[1]:+.1%} ({g[2]:+.1%} to {g[3]:+.1%})")
    D = P.draws(A.REPS)
    for a, b in ((1, 5), (5, 15), (15, 45)):
        print(f"  {a} to {b} min later: {A.text(P.likeness(d, D, (P.wait >= a) & (P.wait < b)))}")


if __name__ == "__main__":
    {"count": count, "power": power, "score": score}[sys.argv[1]](*sys.argv[2:])
