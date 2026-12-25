"""How well are whales told apart in a crowd? A whale that was alone in its recording is put into another recording of the same recorder, among the whales there, and looked for.

  python3 planted.py OUT > planted.txt     needs what listen.py kept in OUT, and the tables of this folder

Its clicks keep their times, directions and levels. Those that the background of the other recording would hide are left out, and of two clicks within 8 ms the louder one stays,
as in the detector. It counts as found if one whale of the result has most of its clicks from it, for half of its time or more. Beside it the tracker of #1978 (bearing alone)."""

import collections
import csv
import gzip
import multiprocessing
import pathlib
import sys

import listen
import numpy as np
import pace
import tables
from listen import far, lander
from neighbours import copy_share

HOSTS, MOST = 4, 150  # recordings for each whale, whales for each recorder
CROWD = (0, 1, 2, 3, 5, 8)


def read(kind, recorder):
    with gzip.open(listen.HERE / kind / f"{recorder}.csv.gz", "rt") as f:
        return list(csv.DictReader(f))


def load(out, recorder, amar, stamp):
    with np.load(pathlib.Path(out) / recorder / f"{amar}.{stamp}.npz") as z:
        return z["d"], z["noise"].astype(float)


def bearing_only(d, cal, seconds):
    """The whales of adeon/pace.py: click times in the beam of each track, without echoes and second tracks"""
    d, u = lander.directions(d, cal, 11.8)
    k = d[:, 8] < far.KHZ
    d, u = d[k], u[k]
    azimuth, kept = lander.azel(u, cal["up"])[0], []
    for t in sorted((pace.clicks(d, u, azimuth, np.array(w))[0] for w in far.tracks(d, cal, max(seconds, 300))), key=len, reverse=True):
        if len(t) > 3 and not any(max(copy_share(t, x), copy_share(x, t)) >= 0.25 for x in kept if x[0] < t[-1] and t[0] < x[-1]):
            kept.append(t)
    return kept


def one(job):
    out, recorder, amar, giver, host, others = job
    cal = listen.ARRAYS[recorder]
    (d, noise), (e, back) = load(out, recorder, amar, giver), load(out, recorder, amar, host)
    whales = tables.alone(listen.whales(d, cal, len(noise)))
    if len(whales) != 1 or len(back) < len(noise):
        return None
    planted = whales[0][2]
    own = d[np.isin(d[:, 0], planted.astype("f4")) | np.isin(d[:, 0], listen.echoes(d, cal))].copy()
    second = np.minimum(own[:, 0].astype(int), len(back) - 1)
    own[:, 1] += own[:, 5] - back[second]
    own[:, 5] = back[second]
    own = own[own[:, 1] >= 10 * np.log10(15)]
    both = np.concatenate([own, e])
    both = both[np.argsort(both[:, 0], kind="stable")]
    for _ in range(3):
        close = np.flatnonzero(np.diff(both[:, 0]) < 0.008)
        if not len(close):
            break
        both = np.delete(both, np.where(both[close, 1] < both[close + 1, 1], close, close + 1), 0)
    heard = planted[np.isin(planted.astype("f4"), own[:, 0])]
    if len(heard) < 60 or len(pace.pace(heard)[0]) < pace.LEAST:
        return others, "hidden"
    found = []
    for tracks in ([t for *_, t in tables.alone(listen.whales(both, cal, len(back)))], bearing_only(both, cal, len(back))):
        best = max(tracks, key=lambda t: np.isin(t.astype("f4"), heard.astype("f4")).sum(), default=np.zeros(0))
        mine = np.isin(best.astype("f4"), heard.astype("f4")).sum()
        steady = pace.pace(best)[0] if len(best) > 3 else []
        if mine < 0.5 * len(best) or len(steady) < 10 or best[-1] - best[0] < (heard[-1] - heard[0]) / 2:
            found.append(None)
            continue
        true = np.median(pace.pace(heard[(heard >= best[0]) & (heard <= best[-1])])[0])
        found.append((np.median(steady) / true - 1, 1 - mine / len(best), tables.uneven(best, np.median(steady))))
    return others, found


def main(out):
    rng, jobs = np.random.default_rng(0), []
    for recorder, about in listen.recorders().items():
        recordings, whales = read("recordings", recorder), collections.defaultdict(list)
        for w in read("whales", recorder):
            whales[w["recording"]].append(w)
        single = [k for k, v in whales.items() if len(v) == 1 and int(v[0]["steady"]) >= pace.LEAST and 0.5 < float(v[0]["uneven"] or 99) < 10]
        for giver in rng.permutation(single)[:MOST]:
            length = next(int(r["seconds"]) for r in recordings if r["recording"] == giver)
            there = [r for r in recordings if r["recording"][:8] != giver[:8] and int(r["seconds"]) >= length and 60 <= int(r["clicks"]) <= listen.MOST]
            crowd = np.searchsorted(CROWD, [int(r["whales"]) for r in there], side="right")
            for k in rng.permutation(np.unique(crowd))[:HOSTS]:  # as many crowded recordings as empty ones
                host = there[rng.choice(np.flatnonzero(crowd == k))]
                jobs.append((out, recorder, about["amar"], giver, host["recording"], int(host["whales"])))
    with multiprocessing.Pool(listen.JOBS) as pool:
        rows = [r for r in pool.imap_unordered(one, jobs, chunksize=8) if r]
    print(f"{len(rows)} whales put into other recordings, {sum(r[1] == 'hidden' for r in rows)} of them hidden by the background there")
    print("whales there | tables: found, pace within 2%, half within, clicks of others | by bearing alone, as in #1978: the same")
    for a, b in zip(CROWD, (*CROWD[1:], 99)):
        some = [r[1] for r in rows if a <= r[0] < b and r[1] != "hidden"]
        if len(some) < 20:
            continue
        says = []
        for which in (0, 1):
            x = np.array([r[which] for r in some if r[which]])
            says.append(
                f"{len(x) / len(some):4.0%} {np.mean(abs(x[:, 0]) <= 0.02):4.0%} {np.median(abs(x[:, 0])):6.1%} {np.median(x[:, 1]):4.0%}" if len(x) else "none"
            )
        print(f"{f'{a} to {b - 1}' if b < 99 and b > a + 1 else a if b < 99 else f'{a} or more'!s:>12} | {len(some):5d} planted: {says[0]} | {says[1]}")
    x = np.array([r[1][0] for r in rows if r[1] != "hidden" and r[1][0]])
    for low, high in ((0, 4), (4, 6), (6, 10), (10, 100)):
        k = (x[:, 2] >= low) & (x[:, 2] < high)
        if k.sum() >= 20:
            print(
                f"found with `uneven` {low} to {high}: {k.sum()}, pace within 2% {np.mean(abs(x[k, 0]) <= 0.02):.0%}, within 5% {np.mean(abs(x[k, 0]) <= 0.05):.0%}"
            )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
