"""How much must HAT2018-381 turn to make the shared course of T-1976 alone? No new ship was heard for it

    python3 bar.py score               the pairs of whales at this recorder and their score
    python3 bar.py need [TIMES]        made-up seasons in which whales share nothing but a turn: how often do they reach that score?
    python3 bar.py halves              what the known ships leave over, by every second direction alone: is it an error of hearing?

A made-up season: both whales of each pair are strangers, heard by the same recorder on other days near the same bearing. Each recording gets one turn. What was heard
from a stranger has a turn in it already, so its own drift is made smaller first, in three ways, until own drift and turn together are as large as what was heard:
  mean square   one factor for all, by the root mean square, as once.py of T-3294
  middle        one factor for all, by the middle size, which a few very fast drifts do not move, as once.py of @abarsegov in turn-once
  each          out of every single drift a likely turn is drawn, by the shape of all drifts, an idea of @sergey-nechaev in #3667
The turns are normal numbers, or have the shape of what ships left over at this recorder in T-3294, made larger or smaller."""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "recorder-turns")]
import once  # noqa: E402
import turns as T  # noqa: E402

EAR, NAME, LIMIT = "AMAR381", "HAT2018-381", 0.05
SIZES = (0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 0.80)


class Season(once.Season):
    """The pairs of one recorder alone"""

    def __init__(self):
        read = T.read
        T.read = lambda path: {k: v for k, v in read(path).items() if k[0].startswith(EAR)}
        try:
            super().__init__(HERE.parent / "adeon", "far-first-test", "hat")
        finally:
            T.read = read


def shape():
    """What ships left over at this recorder in T-3294, without jumps every stretch stays, as numbers of size 1"""
    x = np.array([float(r["left_over"]) for r in csv.DictReader(open(HERE.parent / "recorder-turns" / "stretches.csv")) if r["recorder"] == NAME and float(r["by_wrong_place"]) < T.SOFT])
    return np.r_[x, -x] / T.rms(x)


def own(drift, size, kind, unit, rng):
    """The own drift of whales whose heard drift has a turn of this size in it"""
    b, there = drift, ~np.isnan(drift)
    v = b[there]
    if kind == "mean square":
        return b * np.sqrt(max(1 - size**2 / np.mean(v**2), 0))
    if kind == "middle":
        t, lo, hi = size * rng.choice(unit, len(v)), 0.0, 1.0
        goal = np.median(abs(v))
        for _ in range(20):
            c = (lo + hi) / 2
            lo, hi = (c, hi) if np.median(abs(c * v + t)) < goal else (lo, c)
        return b * lo
    grid = np.quantile(v, np.linspace(0.005, 0.995, 200))                      # each: heard = own + turn. The weight of a turn is how common the own drift is that it leaves
    base = rng.choice(grid, 4000) * np.sqrt(max(1 - size**2 / np.mean(v**2), 0.02))
    density, edge = np.histogram(base, bins=np.linspace(-6, 6, 241))
    density = np.convolve(density + 0.05, np.ones(5) / 5, "same")
    out, draw = b.copy(), size * rng.choice(unit, (len(v), 60))
    left = v[:, None] - draw
    w = density[np.clip(np.searchsorted(edge, left) - 1, 0, len(density) - 1)].cumsum(1)
    out[there] = left[np.arange(len(v)), (w < rng.random(len(v))[:, None] * w[:, -1:]).sum(1)]
    return out


def reached(s, size, kind, unit, times, rng):
    """The share of made-up seasons with the score of the whales or more"""
    n = len(s.pairs)
    a, b = (s.draw(np.full((times, n), side), times, rng) for side in (1, 0))
    rate = size * rng.choice(unit, (times, len(s.recordings)))[:, s.of]
    x, y = (own(q[:, :, 2], size, kind, unit, rng) + rate for q in (a, b))
    v = s.scores(x, a[:, :, 3], y, b[:, :, 3])
    return float((v >= s.score).mean()), float(np.sqrt(np.nanmean(np.r_[x, y] ** 2)))


def halves():
    """The published passages again. Every second direction is heard apart from the others, a turn or a wrong way of the ship is in both"""
    passes = T.load(HERE.parent / "whale-minutes")[NAME]
    v, ships, left = T.fit(passes)
    good = [p for p, r in zip(passes, left) if np.median(abs(r)) < T.MISS]
    v, ships, left = T.fit(good)
    use = {(r["recording"], float(r["from_s"])) for r in csv.DictReader(open(HERE.parent / "recorder-turns" / "stretches.csv")) if r["recorder"] == NAME and float(r["by_wrong_place"]) < T.SOFT}
    rows = []
    for p, r in zip(good, left):
        w = T.windows(p["t"], r)
        for a in sorted(a for name, a in use if name == p["recording"]):
            at = [m for m in w[:, 0] if a <= m < a + T.LONG]
            row = [T.slope(np.array(at), w[(w[:, 0] >= a) & (w[:, 0] < a + T.LONG), 1])]
            for k in (0, 1):
                t, y = p["t"][k::2], r[k::2]
                m = np.array([(c, np.median(y[abs(t - c) <= T.WINDOW / 2])) for c in at if (abs(t - c) <= T.WINDOW / 2).sum() >= 3])
                row.append(T.slope(m[:, 0], m[:, 1]) if len(m) >= T.LEAST else np.nan)
            rows.append(row)
    a = np.array(rows)
    a = a[~np.isnan(a).any(1)]
    print(f"{NAME}: {len(rows)} published stretches, {len(a)} with both halves. Left over {T.rms(a[:, 0]):.2f} degrees a minute, by one half {T.rms(a[:, 1]):.2f}, by the other {T.rms(a[:, 2]):.2f}, "
          f"common to both {np.sqrt(np.mean(a[:, 1] * a[:, 2])):.2f}, between them {T.rms(a[:, 1] - a[:, 2]):.2f}")


def main(what, times=20000):
    if what == "halves":
        return halves()
    s, rng = Season(), np.random.default_rng(3158)
    days = {p[1] for p in s.pairs}
    print(f"{NAME}: {len(s.pairs)} pairs in {len({p[0] for p in s.pairs})} recordings on {len(days)} days, score {s.score:+.2f}")
    if what == "score":
        return
    units = {"normal": rng.normal(size=20000), "ships": shape()}
    for name, unit in units.items():
        for kind in ("mean square", "middle", "each"):
            out = [reached(s, size, kind, unit, times, rng) for size in SIZES]
            most = max([q for q, (v, _) in zip(SIZES, out) if v < LIMIT], default=0)
            print(f"turns {name:7s} own drift by {kind:11s} | " + " ".join(f"{q:.2f}: {v:5.1%}" for q, (v, _) in zip(SIZES, out)) + f" | below {LIMIT:.0%} up to {most:.2f} | heard drift made {out[0][1]:.2f} to {out[-1][1]:.2f}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], *map(int, sys.argv[2:3]))
