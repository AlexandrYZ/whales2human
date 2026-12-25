"""Reconstruct the two display scales and test a conditional bearing convention."""

from collections import Counter, defaultdict
from decimal import Decimal
from math import atan2, degrees, hypot, isfinite, sqrt
from pathlib import Path
import runpy

base = runpy.run_path(str(Path(__file__).with_name("range.py")))
h = base["LENGTH"]


def bearing(g, p, n):
    x = (30.29 * n - 21.5 * p) / h
    z = (21.5 * n + 30.29 * p) / h
    return degrees(atan2(g, x)), degrees(atan2(z, hypot(x, g)))


def components(b):
    a, c, d = b
    g = (a + 0.5 * (c - d)) / (1.5 * 51.3)
    p = -(c + d) / (2 * h)
    return g, p, 1 - g * g - p * p


def inside(a, e):
    return abs(a) <= 59 and abs(e) <= 34.5


def synthetic():
    at = [1024, 1024, 989]
    pairs = ((0, 1), (0, 2), (1, 2))
    # For unit impulses, the circular correlation is one at their time difference.
    delays = [
        max(range(-100, 100), key=lambda lag: (at[i] + lag) % 2048 == at[j])
        for i, j in pairs
    ]
    print("impulses", *delays)
    for label, b in [
        ("impulses", [v * 154100 / 256000 for v in delays]),
        ("forward", [0, -21.5, -21.5]),
        ("normal", [0, 0, 0]),
    ]:
        g, p, r = components(b)
        assert r >= 0
        for s in (1, -1):
            a, e = bearing(s * g, s * p, sqrt(r))
            print(label, s, f"{abs(a):.6f} {e:.6f}")


def run():
    synthetic()
    totals = defaultdict(Counter)
    errors = [Decimal(0), Decimal(0)]
    for i, row in enumerate(base["load"](), 1):
        file = row["session_id"].zfill(6)
        named = (
            row["final_ID"] in ("Ali", "Daren") and float(row["optical_subset"]) == 1
        )
        x, y = [row[f"acoustic_{axis}_fov"] for axis in "xy"]
        present = all(z and isfinite(float(z)) for z in (x, y))
        a, e = row["AZ_C_deg"], row["EL_C_deg"]
        g, p, r = components(
            [
                float(row[f"B{pair}_samples"]) * 154100 / 256000
                for pair in ("01", "02", "12")
            ]
        )
        az, el = bearing(g, p, sqrt(abs(r)))
        assert max(abs((az - float(a) + 180) % 360 - 180), abs(el - float(e))) <= 1e-6
        if present:
            dx = abs(3 * Decimal(x) - Decimal(a))
            dy = abs(9 * Decimal(y) - 2 * Decimal(e))
            errors = [max(errors[0], dx), max(errors[1], dy)]
            assert max(dx, dy) <= Decimal("1e-6")
        for group in ["all", "named"] if named else ["all"]:
            v = totals[file, group]
            v["n"] += 1
            if not present:
                continue
            v["present"] += 1
            v["angle"] += inside(float(a), float(e))
            v["display"] += inside(float(x), float(y))
            if r < 0:
                continue
            v["eligible"] += 1
            replay = inside(az, el)
            toward = inside(*bearing(-g, -p, sqrt(r)))
            v["replay"] += replay
            v["toward"] += toward
            v["back"] += inside(*bearing(-g, -p, -sqrt(r)))
            v["both"] += replay and toward
            v["neither"] += not (replay or toward)
            if toward and not replay:
                v.setdefault("first", i)
    print("max scale errors", *errors)
    keys = (
        "n present angle display eligible replay toward back both neither first".split()
    )
    print("file group", *keys)
    for (file, group), v in sorted(totals.items()):
        print(file, group, *(v[k] for k in keys))


if __name__ == "__main__":
    run()
