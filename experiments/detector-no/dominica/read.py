"""Measures for the Dominica test. Rule and reasons: PLAN.md"""
import sys, pickle, functools; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path[:0] = [str(H)]
import numpy as np, hear
TOL = .005; SHIFT = [a * b for a in (-1, 1) for b in (.2, .3, .4, .5)]
CUT = dict(control1=(.80, .995), control2=(.86, .9959), real1=(.9902, .9986), real2=(.9716, .9975), mixed1=(.83, .9881), mixed2=(.85, .9902), round2=(.4123, .9612))   # loose, strict: detector/networks.csv, fixed on development sound
dist = lambda p, u: np.full(len(u), 9.) if not len(p) else np.min(np.abs(p[np.clip(np.searchsorted(p, u)[:, None] + [-1, 0], 0, len(p) - 1)] - u[:, None]), axis=1)
@functools.lru_cache(None)
def truth(): return {r["name"]: r for r in hear.items()}
@functools.lru_cache(None)
def rows(n): return pickle.load(open(H / f"scores/{n}.pkl", "rb"))["rows"]
def count(n, cut):
    """per recording: day, name, marked clicks, found within 5 ms, luck (times shifted by .2 to .5 s, not within 10 ms of a mark), reports, seconds"""
    out = []
    for r in rows(n):
        T = truth()[r["name"]]["clicks"]; p = np.sort(r["t"][r["s"] >= cut]); c = []
        for h in SHIFT:
            u = T + h; u = u[(u > 0) & (u < r["sec"])]; u = u[dist(T, u) > .01]
            if len(u): c.append((dist(p, u) <= TOL).mean())
        out.append((r["day"], r["name"], len(T), int((dist(p, T) <= TOL).sum()), float(np.mean(c)), len(p), r["sec"]))
    return out
def one(A): n, f, c = (np.array([a[i] for a in A], float) for i in (2, 3, 4)); e = (n * c).sum() / n.sum(); return (f.sum() / n.sum() - e) / (1 - e)
def budget(n, total):
    """the cut at which network n makes `total` reports in the 27 recordings together"""
    s = np.sort(np.concatenate([r["s"] for r in rows(n)]))[::-1]; return float(s[min(total, len(s)) - 1])
