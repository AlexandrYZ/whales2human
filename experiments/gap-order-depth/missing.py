"""Bounds on completions of the two nominal transfer comparisons, not imputation."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_transfer
import score
import transfer


def gaps(data, name, keys, y):
    edges, seen, rates = [], set(), []
    for (a, block), value in zip(keys, y):
        b = "b" if a == "a" else "a"
        offset = score.PAIRS[name]["ab"] * (score.S // 100) * (1 if a == "a" else -1)
        end = (block + 1) * 40 * score.S
        t, z, _ = data[name + b]
        stop = end - offset
        j = t.searchsorted(stop)
        if np.isfinite(value):
            i = t.searchsorted(stop - score.BIN) - 1
            rates.append(abs(z[j - 1] - z[i]) * score.S / (t[j - 1] - t[i]))
            continue
        target = transfer.last(data[name + a], end - score.BIN)
        i = j - 1
        while i >= 0 and not np.isfinite(z[i]):
            i -= 1
        while j < len(t) and not np.isfinite(z[j]):
            j += 1
        assert i >= 0 and (b, i) not in seen
        seen.add((b, i))
        after = (z[j], (t[j] - stop) / score.S) if j < len(t) else (z[i], np.inf)
        edges.append((target, z[i], (stop - t[i]) / score.S, *after))
    print(
        "max measured secant, no later reading",
        max(rates),
        sum(np.isinf(e[-1]) for e in edges),
    )
    return np.array(edges).T


def bridge(edges, cap, signs, rms, margins, width):
    target, before, dt, after, wait = edges
    assert np.all(dt > 1.5) and np.isfinite(wait).all()
    mid_depth = (before + after) / 2

    def interval(v):
        # Each leg must fit its longest time, and both must fit the whole gap.
        radius = v * (dt + wait) / 2
        low = np.maximum.reduce(
            [before - v * dt, after - v * (wait + width), mid_depth - radius]
        )
        high = np.minimum.reduce(
            [before + v * dt, after + v * (wait + width), mid_depth + radius]
        )
        far = np.maximum(abs(target - low), abs(target - high))
        near = np.maximum(0, np.maximum(low - target, target - high))
        possible = np.all(abs(before - after) <= 2 * radius) and np.all(low <= high)
        return possible, cap - far, cap - near

    def tests(v):
        possible, low, high = interval(v)
        best = np.clip(50 * signs, low, high)
        r = signs * rms
        return [
            possible,
            possible and margins(best)[0] >= 0,
            possible and np.all((low <= r) & (r <= high)),
        ]

    speeds = []
    for k in range(3):
        left, right = 0.0, 1024.0
        assert tests(right)[k]
        for _ in range(40):
            mid = (left + right) / 2
            if tests(mid)[k]:
                right = mid
            else:
                left = mid
        speeds.append(right)
    # Check the two possible endpoints directly, including an exact later mark.
    dist = cap - signs * rms

    def feasible(z, v):
        # Time in seconds before 40. Intersect the two legs' time constraints.
        earliest = np.minimum(width, dt - abs(z - before) / v)
        latest = np.maximum(0, abs(z - after) / v - wait)
        return latest <= earliest

    for v, expected in [(speeds[2] + 1e-6, True), (speeds[2] - 1e-6, False)]:
        assert (
            np.all(feasible(target + dist, v) | feasible(target - dist, v)) == expected
        )
    _, low, high = interval(speeds[1])
    witness = np.clip(50 * signs, low, high)
    dist = cap - witness
    v = speeds[1] + 1e-7
    assert np.all(feasible(target + dist, v) | feasible(target - dist, v))
    print(
        "width",
        width,
        "speeds: bridge, history, min RMS",
        speeds,
        "margins",
        margins(witness),
    )


def bounds(rows, data, name):
    keys = sorted(rows)
    s, d, h, f, y = np.array([rows[k] for k in keys]).T
    missing = ~np.isfinite(y)
    w, rotated = np.empty_like(f), s.copy()
    for a in "ab":
        m = np.array([k[0] == a for k in keys])
        w[m] = 0.5 / m.sum()
        rotated[m] = np.roll(s[m], 1)
    wm = w[missing]
    cap = (d - f)[missing]
    residual = np.where(missing, 0, y - f)
    rivals = np.array([f, h, f - s / 2, f + rotated / 2])
    discount = np.array([0.01, 0.01, 0, 0])

    def margins(r):
        truth = np.where(missing, f, y)
        truth[missing] += r
        step = w @ ((truth - f - s / 2) ** 2)
        return (1 - discount) * (((truth - rivals) ** 2) @ w) - step

    print(
        "issued, missing, observed RMS, margins at capped history",
        len(y),
        len(cap),
        np.sqrt(w @ residual**2 / (1 - wm.sum())),
        margins(np.minimum(cap, 0)),
    )

    # The history comparison alone supplies the sharp lower bound here.
    assert np.all(abs(s[missing]) == 1)
    c = -margins(np.zeros_like(cap))[0] / wm.sum()
    assert 0 < c < 25
    lo = 2 * c / (1 + np.sqrt(1 - 0.04 * c))
    hi = lo + 1e-6
    r = hi * s[missing]
    m = margins(r)
    assert np.all(r <= cap) and min(m) > 0
    # Dual certificate. The minimum of Q - lambda*M_history over r
    # occurs at r = lambda*s / (2 + .02*lambda). All other multipliers are zero.
    lam = 2 * lo / (1 - 0.02 * lo)
    optimum = np.minimum(cap, lam * s[missing] / (2 + 0.02 * lam))
    lower_sq = (wm @ (optimum**2) - lam * margins(optimum)[0]) / wm.sum()
    np.testing.assert_allclose(np.sqrt(lower_sq), lo, rtol=0, atol=1e-10)
    print("RMS bounds", lo, hi, "multiplier", lam, "margins", m)
    edges = gaps(data, name, keys, y)
    for width in (0, 1.5):
        bridge(edges, cap, s[missing], lo, margins, width)


def main(path, folder):
    data = score.read(Path(path))
    train = tuple(
        map(np.array, zip(*score.cases(data, score.records(folder), verbose=False)))
    )
    model = transfer.fit_context(train)
    tags, alt = check_transfer.read(path), check_transfer.model(path, folder)
    for name in transfer.TEST:
        rows = {}
        transfer.collect(data, name, model, issued=rows)
        other = dict(check_transfer.recount(tags, name, 0, alt, distance=True))
        assert rows.keys() == other.keys()
        np.testing.assert_allclose(
            list(rows.values()), [other[k] for k in rows], atol=1e-9, rtol=0
        )
        bounds(rows, data, name)


if __name__ == "__main__":
    main(*sys.argv[1:])
