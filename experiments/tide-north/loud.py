"""The score of tide_north.py asked again of the whales that arrive loud, and of the others. After the score, no vote

    python3 loud.py 2023:123.2:1.9:-1 2024:-142.8:1.3:-1     # loud.txt

The tracker of the tables loses faint whales that click slowly sooner than others (tools/whale-minutes.md), and the noise at these recorders changes with the tide"""

import collections
import csv
import gzip
import sys

import numpy as np
import tide_north as T

minutes = T.HERE.parent / "whale-minutes"


def whales(season, keep):
    """T.whales() of the tracks whose `loud` fits"""
    with gzip.open(minutes / "whales" / f"{season}.csv.gz", "rt") as f:
        loud = {(r["recording"], r["whale"]): float(r["loud"]) for r in csv.DictReader(f)}
    many = collections.Counter()
    with gzip.open(minutes / "minutes" / f"{season}.csv.gz", "rt") as f:
        for r in csv.DictReader(f):
            if r["bearing"]:
                many[r["recording"], r["whale"]] += 1
    tracks = [k for k, n in many.items() if n >= T.FEWEST]  # in the order in which T.whales() gives them
    every = T.whales(season)
    assert len(tracks) == every.shape[1]
    return every[:, np.array([keep(loud[k]) for k in tracks])]


words = sorted(w.split(":") for w in sys.argv[1:])
norths, errors = (np.array([float(w[k]) for w in words]) for k in (1, 2))
for name, keep in (("all, as in the score", lambda v: True), ("`loud` of 20 or more", lambda v: v >= 20), ("18 or more", lambda v: v >= 18), ("under 18", lambda v: v < 18)):
    recorders, drifts, tracks = [], [], []
    for season, _, _, sense in words:
        h, b, z, _ = whales(season, keep)
        if sense == "-1":
            b, z = 90 - b, -z
        recorders.append(T.Recorder(T.model(), h, b))
        drifts.append(z)
        tracks.append(len(h))
    off, mean, low, high, without, says = T.answer(recorders, drifts, norths, errors, 4000, np.random.default_rng(0))
    print(f"{name}: {tracks} tracks, off by {', '.join(f'{w[0]} {o:+.0f}' for w, o in zip(words, off))}. Mean {mean:+.0f} degrees ({mean + low:+.0f} to {mean + high:+.0f}): {says}")
