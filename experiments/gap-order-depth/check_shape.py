"""Reconstruct the numerical ceiling with a separate solver and rational pooling."""

import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check


def curve_gain(records, anchored=True):
    # q<1 is reflected onto a separate positive arm. q=1 must get zero.
    totals = {}
    for q, r, w in records:
        if anchored and q == 1:
            continue
        if anchored and q < 1:
            q, r = -q, -r
        mass, amount = totals.get(q, (0, 0))
        totals[q] = mass + w, amount + r * w
    arms = (False, True) if anchored else (False,)
    saved = F(0)
    for left in arms:
        blocks = []
        for q in sorted(totals):
            if (q < 0) != left:
                continue
            w, r = totals[q]
            while blocks and blocks[-1][1] * w >= r * blocks[-1][0]:
                a, b = blocks.pop()
                w, r = w + a, r + b
            blocks.append((w, r))
        saved += sum(r * r / w for w, r in blocks if not anchored or r > 0)
    return saved


def rebuild(path, folder, marks, phase):
    ratios = []
    rows = check.rebuild(path, folder, phase=phase, marks=marks, ratios=ratios)
    day, side, _, x, _, h, y = map(np.array, zip(*rows))
    fit = check.predict(day, x, h, y)
    counts = Counter(zip(day, side))
    for (a, b), d, j, r in zip(ratios, day, side, y - fit, strict=True):
        w = F(1, (8 if d < 3 else 16) * counts[d, j])
        yield F(a) / F(b), F(float(r)), w


def main(path, folder):
    marks = check.read_marks(path, check.PAIRS)
    rows = []
    separate = F(0)
    for phase in range(40):
        part = list(rebuild(path, folder, marks, phase))
        assert sum(w for _, _, w in part) == 1
        separate += curve_gain(part)
        rows.extend(part)
    loss = sum(w * r * r for _, r, w in rows)
    common = curve_gain(rows)
    free = curve_gain(rows, False)
    decreasing = curve_gain([(q, -r, w) for q, r, w in rows], False)
    assert common <= separate and 100 * separate < loss
    values = [float(100 * v / loss) for v in (common, free, decreasing, separate)]
    print(len(rows), "shared, free, decreasing, separate (%)", *values)
    assert len(rows) == 28091
    np.testing.assert_allclose(
        values, [0.0542803, 0.0712138, 0.0892909, 0.99549286], atol=1e-6, rtol=0
    )


if __name__ == "__main__":
    main(*sys.argv[1:])
