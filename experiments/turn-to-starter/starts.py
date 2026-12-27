"""Whales that begin to click in the tables of T-2986, two minutes or more after the recording began. No course of any whale is read.

    python3 starts.py CLICKS OUT.csv      CLICKS: folder with the 32 files of the release. Run from the root of the repository"""
import csv, gzip, sys, pathlib, collections, datetime
import numpy as np, pyarrow.parquet as pq

BEFORE, FIRST, NEAR, FEW = 120.0, 60.0, 6.0, 3       # s that must be empty, s that give the direction, degrees around it, clicks that may lie there all the same
E = pathlib.Path("experiments/whale-minutes"); START = {"BLE2019-705": "20191115"}
rows = lambda p: list(csv.DictReader(gzip.open(p, "rt") if str(p).endswith("gz") else open(p)))


def unit(b, h):
    b, h = np.radians(b), np.radians(h)
    return np.stack([np.cos(h) * np.cos(b), np.cos(h) * np.sin(b), np.sin(h)], -1)


def mean(u):
    m = u.sum(0); return m / np.linalg.norm(m)


def angle(a, b):
    return np.degrees(np.arccos(np.clip(a @ b, -1, 1)))


def recordings(clicks, name):
    fit = {r["recording"] for r in rows(E / f"recordings/{name}.csv.gz") if r["fit"] and float(r["fit"]) >= 70}
    kind = {r["day"]: r["kind"] for r in rows(E / "days.csv") if r["recorder"] == name}
    slow = {(r["recording"], r["whale"]) for r in rows(E / f"whales/{name}.csv.gz") if r["interval"] and float(r["interval"]) >= 1.4}
    codas = {r["recording"] for r in rows("experiments/silent-neighbour/left-out.csv") if r["recorder"] == name}
    f = pq.ParquetFile(clicks / f"{name}.parquet"); d = f.read(columns=["recording", "second", "whale", "echo", "bearing", "height", "loud"])
    c = d["recording"].combine_chunks(); c = c if not hasattr(c, "chunks") else c.chunk(0)
    r, names = c.indices.to_numpy(), c.dictionary.to_pylist(); d = {k: d[k].to_numpy() for k in ("second", "whale", "echo", "bearing", "height", "loud")}
    cut = np.r_[0, np.flatnonzero(np.diff(r)) + 1, len(r)]
    for a, z in zip(cut[:-1], cut[1:]):
        n = names[r[a]]
        if n not in fit or kind.get(n[:8]) == "other" or n in codas or n < START.get(name, "0"): continue
        k = ~d["echo"][a:z]; w = np.nan_to_num(d["whale"][a:z].astype(float), nan=-1).astype(int)[k]
        yield n, d["second"][a:z][k].astype(float), unit(d["bearing"][a:z][k].astype(float), d["height"][a:z][k].astype(float)), w, d["loud"][a:z][k].astype(float), {int(x) for m, x in slow if m == n}, kind.get(n[:8], "")


def starts(t, u, w, loud, slow):
    ids = [i for i in np.unique(w) if i >= 0 and (w == i).sum() >= 60 and i not in slow]
    for i in ids:
        k = w == i; c = t[k][0]
        if c < BEFORE: continue
        m = k & (t < c + FIRST); g = mean(u[m]); q = (t >= c - BEFORE) & (t < c)
        around = int((angle(u[q], g) < NEAR).sum()) if q.any() else 0
        beside = 0
        for j in ids:
            v = w == j; ok = j != i
            for s in (c - 60, c, c + 60): ok = ok and (v & (abs(t - s) <= 10)).sum() >= 5
            if ok and angle(mean(u[v & (abs(t - c) <= 10)]), g) >= 15: beside += 1
        yield i, c, g, int(m.sum()), float(np.median(loud[m])), around, beside, float(min([angle(mean(u[(w == j) & q]), g) for j in ids if j != i and ((w == j) & q).any()] or [180]))


if __name__ == "__main__":
    clicks = pathlib.Path(sys.argv[1]); out = csv.writer(open(sys.argv[2], "w")); out.writerow("recorder recording day_kind whale begin bearing height clicks loud around listeners nearest".split())
    for p in sorted(clicks.glob("*.parquet")):
        n = 0
        for rec, t, u, w, l, slow, kind in recordings(clicks, p.stem):
            for i, c, g, m, loud, around, beside, near in starts(t, u, w, l, slow):
                out.writerow([p.stem, rec, kind, i, f"{c:.2f}", f"{np.degrees(np.arctan2(g[1], g[0])):.1f}", f"{np.degrees(np.arcsin(g[2])):.1f}", m, f"{loud:.1f}", around, beside, f"{near:.0f}"]); n += 1
        print(p.stem, n, flush=True)
