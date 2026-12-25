"""Test the intervening section without borrowing an outer timing constraint."""

from pathlib import Path
import sys
from itertools import product
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import predict as p  # noqa: E402


def options(folder):
    a, b = (p.tag.detect(x, p.HZ) for x in p.read(folder))
    acc, trains = p.tag.match(a, b, 1.190)
    trains, _ = p.tag.echo_screen(acc, trains, a, b)
    assert len(acc) == 921
    x, y = a["onset"], b["onset"]
    early = sorted(set(trains[0]) | set(trains[13]))
    excluded = [{acc[k][side] for k in early} for side in range(2)]
    accepted = {(i, j) for i, j, *_ in acc}
    parents = []
    choices = []
    for k in early:
        ia, ib = acc[k][:2]
        t, s = x[ia], y[ib]
        if 45 <= t < 97:
            parents.append(t)
            first = np.flatnonzero((x - t >= 0.0005) & (x - t <= 0.300))
            other = np.flatnonzero((y - s >= 0.0005) & (y - s <= 0.300))
            for i, j in product(first, other):
                if (
                    i not in excluded[0]
                    and j not in excluded[1]
                    and x[i] + 1.15 <= y[j] < x[i] + 1.23
                ):
                    choices.append((t, s, x[i], y[j], (i, j) in accepted))
    data = np.array(choices)
    assert (len(parents), len(data), data[:, 4].sum()) == (122, 239, 77)
    return np.array(parents), data


def graphs(data):
    t, s, u, v, _ = data.T
    dt, ds, du, dv = (np.subtract.outer(col, col) for col in (t, s, u, v))
    order = (dt > 0) & (du > 0) & (dv > 0)
    threshold = 0.001 + 0.010 * dt
    first = order & (abs(du - dt) <= threshold)
    return (
        order,
        first & (abs(dv - dt) <= threshold),
        first & (abs(dv - ds) <= threshold),
    )


def capacities(data, cuts, allow):
    start = data[:, 0]
    counts = np.array([len(np.unique(start[row])) for row in allow])
    results = [(int(counts.max()), float(cuts[counts.argmax()]))]
    for parents in graphs(data):
        lengths = np.zeros_like(allow, dtype=int)
        for i, mask in enumerate(parents):
            lengths[:, i] = allow[:, i] * (1 + lengths[:, mask].max(1, initial=0))
        out = lengths.max(1)
        results.append((int(out.max()), float(cuts[out.argmax()])))
    return results


def reverse(data, low, high):
    limits = np.unique(high)
    accept = (low <= limits[:, None]) & (high >= limits[:, None])
    maxima = [max(len(set(data[row, 0])) for row in accept)]
    for relation in graphs(data):
        # Extend through later rows from the end using upper endpoints.
        depth = np.zeros((len(data), len(limits)), int)
        for i in reversed(range(len(data))):
            now = depth[i]
            for j in np.flatnonzero(relation[:, i]):
                np.maximum(now, depth[j], out=now)
            now += 1
            now[~accept[:, i]] = 0
        maxima.append(int(depth.max()))
    return maxima


def run(data):
    unlimited = capacities(data, np.array([0]), np.ones((1, len(data)), bool))
    print("unrestricted", *(x[0] for x in unlimited))
    d = (data[:, 2:4] - data[:, :2]).min(axis=1)
    for w, e, r in [(5, 0.002, 20), (15, 0.004, 20), (15, 0.004, 40)]:
        lo = np.maximum(0, d - e - 2 * r / (1500 - w))
        hi = (d + e) * (1500 + w) / (1500 - w)
        qs = np.unique(np.r_[0, lo])
        eligible = (qs[:, None] >= lo) & (qs[:, None] <= hi)
        result = capacities(data, qs, eligible)
        assert [x[0] for x in result] == reverse(data, lo, hi)
        print(w, e, r, *(f"{n}@{q * 1000:.3f}" for n, q in result))


def main(folder):
    parents, options_all = options(folder)
    print("distinct order smooth-A smooth-local")
    for drop, accepted in product((False, True), repeat=2):
        pool = options_all
        count = len(parents)
        if drop:
            pool = pool[np.floor(pool[:, 0]) != 86]
            count -= sum(np.floor(parents) == 86)
        if accepted:
            pool = pool[pool[:, 4] == 1]
        print(
            "drop86",
            drop,
            "accepted",
            accepted,
            "earlier",
            count,
            "alternatives",
            len(pool),
        )
        run(pool)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
