"""What plan.md tells beside the count, without a verdict, from half-minutes.csv.gz and read.csv

python3 beside.py [FOLDER]        FOLDER has the two tables, or it is this one. Blake Escarpment only
"""

import pathlib
import sys

import numpy as np
import pandas as pd

import pitch as p


def limits(v, visit, n=2000):
    """95% limits of the median, whole visits drawn"""
    rng, parts = np.random.default_rng(2), [g.to_numpy() for _, g in v.groupby(visit.to_numpy())]
    return np.percentile([np.median(np.concatenate([parts[k] for k in rng.integers(len(parts), size=len(parts))])) for _ in range(n)], [2.5, 97.5])


def lost(q, done):
    """What drops out, one step after the other"""
    s = done[["tracks", "with_clicks", "with_clean_clicks", "with_clean_echoes"]].sum()
    print(f"What is left: {len(done)} recordings, {s.tracks} tracks. Their half minutes: {s.with_clicks} with 8 clicks or more, {s.with_clean_clicks} with 8 clean ones, {s.with_clean_echoes} with the height of 5 echoes too")
    w, _ = p.count(q)
    for name, way in p.WAYS.items():
        keep, said = pd.Series(True, q.index), []
        for step, m in {
            "in a regular train": q.usual == 1,
            "no copy of another track": q["copy"] < p.COPY,
            "two readings of the depth within 50 m": (q.depth - q.depth_echo).abs() < p.SAME,
            "nearer than 5 km": (q.distance < p.NEAR) & (q.distance > 0),
            **({"5 clean echoes 50 ms late": q.echo_loud.notna()} if way else {}),
            "loud enough": q[way + "loud"] >= (p.SURFACE if way else p.ENOUGH),
        }.items():
            keep &= m
            said.append(f"{step} {keep.sum()}")
        v = w[w.way == name]
        print(f"  {name}: " + ", ".join(said) + f". Tracks with four of them {len(v)}, that can be told from the angle {v.told.sum()}, with one half minute at each end {(v.half_minutes < 6).sum()}")


def squeezed(q):
    """10 m of water are one atmosphere"""
    print("Octaves for each doubling of the pressure, tracks that go 100 m down or up or more. The two tones of Zimmer and others 2005 rise by 0.43 and 0.48 from 200 to 400 m")
    w, _ = p.count(q)
    for name in p.WAYS:
        v = w[(w.way == name) & (w.told == 1) & (w.deeper.abs() >= p.STEP)]
        for title, z in (("all", v), ("that begin above 300 m", v[v.depth < 300]), ("that begin deeper", v[v.depth >= 300])):
            if len(z) >= 10:
                e = z.freed / z.doublings
                low, high = limits(e, z.visit)
                print(f"  {name}, {title}: {e.median():+.2f} ({low:+.2f} to {high:+.2f}), {len(z)} tracks in {z.visit.nunique()} visits")


def heights(q):
    """A bounce off the sea floor comes later the higher the hydrophone, so it would shape the upper one, half a metre above the other three, in another way at each angle"""
    print("The edge at the upper hydrophone against that at the lower ones in octaves, middle in each step of 5 degrees over the horizon with 20 half minutes or more")
    g = p.placed(q)
    for name, way in p.WAYS.items():
        t = g[g[way + "loud"] >= (p.SURFACE if way else p.ENOUGH)].dropna(subset=[way + "edge", way + "edge_upper"])
        for r, v in t.groupby("lander"):
            m = np.log2(v[way + "edge_upper"] / v[way + "edge"]).groupby(v[way + "up"] // 5 * 5).agg(["median", "size"])
            m = m["median"][m["size"] >= 20]
            if len(m):
                print(f"  {r}, {name}: {len(v)} half minutes, from {m.min():+.2f} to {m.max():+.2f}: " + ", ".join(f"{int(a)} to {int(a) + 5} {d:+.2f}" for a, d in m.items()))


def also(title, q, column="edge"):
    w, said = p.count(q, column, flips=p.FLIPS)
    print(title + (f" both ways together r = {said['both'][0]:+.2f}, p = {said['both'][1]:.5f}" if "both" in said else ""))
    for way in p.WAYS:
        v = w[(w.way == way) & (w.told == 1)]
        if way in said:
            deep = v.freed[v.deeper >= p.STEP]
            print(f"  {way}: {len(v)} tracks in {v.visit.nunique()} visits, r = {said[way][0]:+.2f}, p = {said[way][1]:.5f}. 100 m deeper or more: up in {(deep > 0).sum()} of {len(deep)}, middle {deep.median():+.2f} octaves")
        elif len(v):
            print(f"  {way}: {len(v)} tracks, too few")


def main(folder=p.HERE):
    folder = pathlib.Path(folder)
    q, done = (pd.read_csv(folder / n, dtype=dict(recording=str)) for n in ("half-minutes.csv.gz", "read.csv"))
    if set(q.lander) - set(p.SEEN):
        q, done = q[q.lander.isin(p.NEW[:2])], done[done.lander.isin(p.NEW[:2])]
    lost(q, done)
    squeezed(q)
    heights(q)
    also("The longer window, which holds the whole click:", q, "edge_whole")
    also("The middle of the low part in place of its lower edge:", q, "middle")
    same = q[(q.pair_loud >= p.ENOUGH) & (q.echo_loud >= p.SURFACE)]
    also("The same clicks both ways:", same.assign(clicks=same.pairs, **{c: same["pair_" + c] for c in p.MEASURED}))
    also("The upper hydrophone:", q, "edge_upper")
    also("Without the rules for regular trains and copies:", q.assign(usual=1, copy=0.0))
    visit, least = p.visits(q.recording.str[:8]), {way: [] for way in p.WAYS}
    for d in np.unique(visit):
        _, said = p.count(q[visit != d])
        for way, r in least.items():
            r.append(said[way][0] if way in said else np.nan)
    print("Without each visit in turn, r at the least: " + ", ".join(f"{way} {min(r):+.2f}" for way, r in least.items()))


if __name__ == "__main__":
    main(*sys.argv[1:])
