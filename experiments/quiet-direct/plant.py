"""Check the two-gap prediction against direct distances, including missed coverage."""

import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pressure import BROAD, lead


def run():
    rng = np.random.default_rng(419)
    n = 100000
    water, h, z, c = [rng.uniform(a, b, n) for a, b in (*BROAD[:3], BROAD[-1])]
    depth = rng.uniform(1, water - 1, n)
    x = rng.uniform(200, 9000, n)
    off = rng.uniform(-15, 15, n)
    mask = np.hypot(off, z) <= BROAD[3]
    images = np.stack([2 * water - depth, -depth])
    shallow = np.hypot(x, h - images) / c
    deep = np.hypot(x - off, h + z - images) / c
    actual = shallow[0] - np.hypot(x, h - depth) / c
    observed = np.vstack([shallow, deep]).T + rng.uniform(-0.000125, 0.000125, (n, 4))
    tested = errors = 0
    for row, true in zip(observed[mask], actual[mask]):
        b, s, y, t = map(F, row)
        span = lead(s - b, t - y, F(125, 1000000), BROAD)
        if span is not None:
            tested += 1
            errors += int(not (float(span[0]) <= true <= float(span[1])))
    print(
        "draws",
        n,
        "out of box",
        n - mask.sum(),
        "abstentions",
        mask.sum() - tested,
        "tested",
        tested,
        "misses",
        errors,
    )
    assert errors == 0 and tested > 0


if __name__ == "__main__":
    run()
