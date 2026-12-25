"""Two looks after the score, without a vote.

    python3 after.py power     how often the planned test finds a shared way that is only as strong as the pairs turned out
    python3 after.py common    drifts of whole tracks, as in hour.py, beside drifts over the time both whales are heard, as published"""
import sys

import numpy as np

import hour as T

F = T.F


def power():
    d, P = T.load("inside,south")
    t = T.Test(d, P, T.strangers(d, P)).widen(d[5])
    for target in (.17, .23):
        s, rng = T.size_for("hours", target, d, t), np.random.default_rng(3)
        r = [t.score(T.made("hours", s, d, rng), 1000) for _ in range(500)]
        print(f"pairs {np.mean([x[0][0] for x in r]):+.2f}: 'more than the hour' in {np.mean([T.verdict(*x) == 'more than the hour' for x in r]):.0%} of 500 worlds")


def common(group):
    d, P = T.load(group)
    U, D, R, H, B, Z = d
    track = {}
    for name in {n for g in group.split(",") for n in T.GROUPS[g]}:
        for (rec, day), whales in F.read(T.path_of(name))[0].items():
            track.update({(day, rec, round(w[:, 1].mean(), 9)): w for w in whales})
    w = [track[D[k], R[k], round(B[k], 9)] for k in range(len(U))]
    rows = []
    for i, j in P:
        lo, hi = max(w[i][0, 0], w[j][0, 0]), min(w[i][-1, 0], w[j][-1, 0])
        p, q = (x[(x[:, 0] >= lo) & (x[:, 0] <= hi)] for x in (w[i], w[j]))
        rows.append((np.cos(np.radians(B[i] - B[j])) * Z[i] * Z[j], np.cos(np.radians(p[:, 1].mean() - q[:, 1].mean())) * F.drift(p)[0] * F.drift(q)[0]))
    x, g = np.array(rows).T, np.unique(T.aeon.weeks(D[P[:, 0]]), return_inverse=True)[1]
    n = g.max() + 1
    k = np.random.default_rng(0).multinomial(n, np.full(n, 1 / n), size=4000)
    N, M = (np.array([np.bincount(g, f(v), n) for v in x]) for f in (lambda v: v, abs))
    with np.errstate(invalid="ignore", divide="ignore"):
        s = (N @ k.T) / (M @ k.T)
    a, b = N.sum(1) / M.sum(1)
    q = np.nanpercentile(s[1] - s[0], [2.5, 97.5])
    print(f"{group:9s} {len(P):5d} pairs: whole tracks {a:+.2f}, common time {b:+.2f}, more by {b - a:+.2f} ({q[0]:+.2f} to {q[1]:+.2f}, not widened)")


if __name__ == "__main__":
    if sys.argv[1] == "power":
        power()
    else:
        for group in ("inside", "south", "entrance"):
            common(group)
