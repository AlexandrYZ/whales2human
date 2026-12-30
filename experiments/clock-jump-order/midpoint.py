"""T-5119. One common step, one suspect pick. See midpoint-plan.md."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import floor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triples import E, LINE, RATE, inputs, limits, schedules

K = F(RATE, 1500)
# R, phase offset, H, 1/rho, J, delay, positive gap numerators
GRIDS = {
    "E": (1625, 5, 28, 1024, F(3, 2), F(9, 8), (1, 8, 72, 304, 1024)),
    "F": (2875, 11, 44, 2048, F(5, 4), F(7, 8), (1, 9, 104, 336, 896)),
}


def ray(cells, direction):
    return (max(l-direction*x*K for x, l, u in cells),
            min(u-direction*x*K for x, l, u in cells))


def outer(cells):
    low = max(l-x*K for x, l, u in cells)
    high = min(u+x*K for x, l, u in cells)
    for (x, l, u), (y, a, b) in combinations(cells, 2):
        if max(l-b, a-u) >= K*(y-x):
            return None
        low = max(low, (y*l-x*b)/(y-x))
    # Close lower edges outward, sufficient for a strict decision.
    return (low, high) if low < high else None


@cache
def solve(m, H, rho, J, mode, rule):
    _, base, h = limits(LINE, -1, H, rho, 0)
    pad = J/2 if rule == "T8" else J
    cells = []
    for x, k, w in zip(LINE, m, base):
        radius = w+(pad if x or rule == "T8" else 0)
        cells.append((x, k-radius, k+radius))
    witness, pieces = False, []
    for triple in combinations(cells, 3):
        left, right = ray(triple, -1)
        if mode == "axis":
            if left < right:
                pieces.append((left, right))
            continue
        lo, hi = ray(triple, 1)
        witness |= left < right or lo < hi
        span = outer(triple)
        if span:
            pieces.append(span)
    if not pieces or (mode == "cert" and not witness):
        return tuple(pieces), None, None
    return tuple(pieces), min(l for l, _ in pieces)-h-pad, max(u for _, u in pieces)+h+pad


def infer(m, v, H, rho, J, mode, rule, trusted=True):
    if len(m) != 4 or None in m or v is None:
        return 0, "missing", ()
    if (not trusted or any(x is None or x < 0 for x in (H, rho, J))
            or rho >= RATE or rule not in ("T7", "T8") or mode not in ("axis", "cert")):
        return 0, "invalid", ()
    pieces, low, high = solve(m, H, rho, F(J), mode, rule)
    if low is None:
        return 0, "empty", pieces
    y = -1 if v < low else 1 if v > high else 0
    return y, "" if y else "ambiguous", pieces


def check():
    m = (0, -162, -488, -651)
    for mode in ("axis", "cert"):
        for rule in ("T7", "T8"):
            def trial(v=F(5, 32), marks=m, **opts):
                args = dict(H=32, rho=0, J=0)
                return infer(marks, v, mode=mode, rule=rule, **(args | opts))
            assert trial()[1] == "ambiguous"
            assert trial(None)[1] == trial(marks=m[1:])[1] == "missing"
            assert trial(trusted=False)[1] == "invalid"
            for key in ("H", "rho", "J"):
                for bad in (-1, None):
                    assert trial(**{key: bad})[1] == "invalid"
            assert trial(marks=(0, 800, 1600, 2400))[1] == "empty"
            _, lo, hi = solve(m, 32, 0, F(0), mode, rule)
            assert trial(lo)[1] == trial(hi)[1] == "ambiguous"
            assert trial(lo-E)[0] == -1 and trial(hi+E)[0] == 1


def run(grid, R, offset, H, den, jump, delay, sizes):
    direct = [F(RATE*(abs(R-x)-R), 1500) for x in LINE]
    gaps = [F(0)]+[n*sign*E for n in sizes for sign in (-1, 1)]
    counts = defaultdict(lambda: [0]*11)
    for arm, r, u, a, cut in schedules(-1, den, jump, sizes[1]):
        def z(p):
            return int(cut is not None and p >= cut)
        def shifted(p, b):
            return p+b*(H+p/RATE)+a*(z(p)-z(0))
        motion = [(d, shifted(d, u)) for d in gaps]
        for case, late, drop in inputs(True):
            picks = [shifted(t+delay if i in late else t, b)
                     for i, (t, b) in enumerate(zip(direct, (0, r, -r, r)))]
            for j in range(-4, 4):
                s = F(16*j+offset, 128)
                m = tuple(None if i == drop else floor(p+s+F(1, 2))
                          for i, p in enumerate(picks))
                mid = s+a*(F(1, 2)-z(0))
                for d, dv in motion:
                    for mode in ("axis", "cert"):
                        for rule, loc in (("T7", s), ("T8", mid)):
                            y, why, pieces = infer(m, s+dv, H, abs(r), abs(a), mode, rule)
                            if rule == "T7":
                                baseline = y
                            if not a:
                                assert y == baseline
                            lost = drop is None and not any(l <= loc < h for l, h in pieces)
                            wrong = bool(y and y*d <= 0)
                            row = counts[arm, case, mode, rule]
                            values = (1, bool(y), why == "missing", why == "empty",
                                      why == "ambiguous", wrong, bool(y and abs(d) <= E),
                                      lost, bool(y and not baseline),
                                      bool(baseline and not y), y*baseline < 0)
                            for i, value in enumerate(values):
                                row[i] += value
    for key, row in sorted(counts.items()):
        assert row[0] == sum(row[1:5]) == (88 if key[0] == "sync" else 2112)
        print("ROW", grid, *key, *row)


if __name__ == "__main__":
    check()
    for grid, spec in GRIDS.items():
        run(grid, *spec)
