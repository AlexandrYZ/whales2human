"""A finite upper bound for sharing a bivariate monotone accept rule."""

import bisect
import itertools
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import assess
import bounds


def lamps(trials):
    w = bounds.wt(trials)
    den = math.lcm(*(x.denominator for _, x in w))
    rows = []
    for a, z in w:
        if a["margin"] <= assess.EPS:
            continue
        rows.append(
            (
                a["best"],
                int(a["part"] != "correct"),
                a["margin"],
                int(a["row"]),
                int(a["omitted"]),
                a["part"],
                int(z * den),
            )
        )
    return sorted(rows, reverse=True), den


def pair(data, f, b):
    rows, den = data
    d = math.lcm(f.denominator, b.denominator)
    factor = {"bad": int(b * d), "false": int(f * d)}
    mass = 0
    edges = []
    active = []
    for _, negative, margin, ref, j, kind, units in rows:
        if negative:
            capacity = factor[kind] * units
            if capacity:
                bisect.insort(active, (margin, ref, j, capacity))
            continue
        need = d * units
        mass += need
        slot = bisect.bisect_left(active, (margin,))
        while need and slot < len(active):
            high, u, v, available = active.pop(slot)
            z = min(need, available)
            edges.append((ref, j, u, v, z))
            mass -= z
            need -= z
            if available > z:
                active.insert(slot, (high, u, v, available - z))
    scale = den * d
    cap = F(mass, scale) + f / 10 + b / 20
    return cap, f, b, edges, scale


def run(d):
    data = lamps(bounds.read(d))
    candidates = [F(x, 4) for x in range(17)]
    sol = min(pair(data, f, b) for f, b in itertools.product(candidates, repeat=2))
    for step in (16, 64, 256):
        a, b = sol[1:3]
        coords = (
            [v + F(i, step) for i in range(-5, 6) if v + F(i, step) >= 0]
            for v in (a, b)
        )
        sol = min(pair(data, f, b) for f, b in itertools.product(*coords))
    cap, f, b, edges, scale = sol
    print("Prices missing, wrong", f, b)
    print("Edges, denominator", len(edges), scale)
    print(f"Monotone upper bound {cap} = {float(cap):.12f}")
    with (d / "witness.tsv").open("w") as out:
        print(
            "f",
            "b",
            "scale",
            "source",
            "omit",
            "other",
            "drop",
            "units",
            sep="\t",
            file=out,
        )
        for edge in edges:
            print(f, b, scale, *edge, sep="\t", file=out)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
