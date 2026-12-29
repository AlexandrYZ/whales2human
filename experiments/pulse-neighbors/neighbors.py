"""Remove neighboring pulses from each late read without changing the early fits."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "overlap-terms"))
import terms
from terms import N, base, parent, readout, stages, windows

# Runs 64-95 in #4909, D2 then raw. Per-mark contrast, total contrast, accuracy points.
PREVIOUS = {
    10: [[.1782256, .2806377], [.0259360, .0818800], [.9979248, .0732422]],
    12.5: [[-1.0577092, -.5544464], [-.0151733, -.0079265], [-.0984192, -.0216166]],
}


def spans(at, length):
    i = np.floor(at).astype(int)
    ix = i[..., None] + np.arange(-3, 5)
    if ix.min() < 0 or ix.max() >= length:
        raise ValueError("read outside the raw record")
    return ix, at - i


def local_units(raw, fraction):
    """Eight raw positions give six centers and two five-position reads."""
    reads = []
    u = fraction[..., None, None]
    for d in (np.diff(raw, n=2, axis=-2), raw[..., 1:-1, :]):
        left, right = d[..., :-1, :], d[..., 1:, :]
        linear = left*(1-u) + right*u
        direct = np.where(u >= .5, right, left)
        reads.append([readout.unit(x.reshape(*x.shape[:-2], 15)) for x in (linear, direct)])
    return np.array(reads)


def isolated(noise, ix, fraction, planted):
    """Only add the two components at this ordinal mark's actual sample indices."""
    pos = np.floor(planted).astype(int)
    u = planted - pos
    first, second = .5*(1-u), .5*u
    pair = []
    for a, b in ((first, second), (second, first)):
        raw = noise[ix]
        raw[..., 0] += ((ix == pos[..., None])*a[..., None]
                        + (ix == pos[..., None]+1)*b[..., None])
        pair.append(local_units(raw, fraction))
    # operator, read, orientation, late block, mark, feature
    return np.stack(pair, axis=2)


def verify_single(noise, at, planted, pair):
    for k in (0, 24, 48):
        i = int(planted[0, k])
        u = planted[0, k] - i
        for j, weights in enumerate(((1-u, u), (u, 1-u))):
            raw = noise.copy()
            raw[i:i+2, 0] += .5*np.array(weights)
            direct = [terms.units(d, at[:1, k:k+1]) for d in readout.operators(raw)]
            np.testing.assert_allclose(pair[:, :, j, 0, k], np.array(direct)[:, :, 0, 0],
                                       rtol=1e-12, atol=1e-12)


def difference(scores, f, g):
    original, swapped = scores[:, :, 0], scores[:, :, 1]
    direct = np.where(f, original, swapped) - np.where(g, original, swapped)
    a = original - swapped
    np.testing.assert_array_equal(direct, a * (f.astype(int) - g.astype(int)))
    return direct, a


def record(rate, rep):
    times = base.schedule(rep, 0)
    train, test, _ = readout.indices(*times, rate)
    inputs = rate, *times, train[0], test[:, :, :2]
    noise = next(readout.records(rep, rate))
    at = rate * times[1]
    ix, fraction = spans(at, len(noise))
    overlap, moved, shared = terms.labels(at, rate, rep)

    def prepare(raw):
        ops = readout.operators(raw)
        vectors = np.array([terms.units(d, at) for d in ops])
        np.testing.assert_allclose(local_units(raw[ix], fraction), vectors, rtol=1e-12, atol=1e-12)
        return [parent.parts(d, *inputs) for d in ops], vectors, raw

    def signals(stream):
        schedule = base.schedule(rep, stream)
        planted = rate * schedule[1]
        pos = np.floor(planted).astype(int)
        u = planted - pos
        pair = isolated(noise, ix, fraction, planted)
        if rep == 2*N:
            verify_single(noise, at, planted, pair)
        # Exclude spans touching either component of any nonfocal pulse.
        support = np.zeros(len(noise), dtype=bool)
        support[pos] = support[pos+1] = True
        other = support[ix] & (ix != pos[..., None]) & (ix != pos[..., None]+1)
        alone = ~other.any(axis=-1)
        masks = parent.placements(schedule, rate, rep, stream)
        for i, (signal, _) in enumerate(masks):
            if i not in parent.MASKS["free"] and i not in parent.MASKS["grouped"]:
                continue
            if stream == 0:
                keep = overlap if i == 0 else moved[parent.MASKS["grouped"].index(i)]
            else:
                # The two orders are identical for an exact half-sample pulse.
                keep = signal[pos] == .5*(1-u)
            np.testing.assert_array_equal(signal[pos], .5*np.where(keep, 1-u, u))
            np.testing.assert_array_equal(signal[pos+1], .5*np.where(keep, u, 1-u))
            raw = noise.copy()
            raw[:, 0] += signal
            full = prepare(raw)
            single = np.where(keep[..., None], pair[:, :, 0], pair[:, :, 1])
            np.testing.assert_allclose(full[1][:, :, alone], single[:, :, alone],
                                       rtol=1e-12, atol=1e-12)
            scores = np.stack([stages.cross([w[:, :1] for w in weights], v)[:, 0]
                               for (weights, _), v in zip(full[0], pair, strict=True)])
            yield full, scores, keep

    empty = prepare(noise)
    arms = [terms.project(empty, empty, inputs)]
    streams = zip(signals(0), signals(1), strict=True)
    fixed = next(streams)
    arms.extend(terms.project(x, x, inputs) for x, _, _ in fixed)
    draws = []
    for draw, pair in enumerate(streams):
        for early, late in ((fixed, pair), (pair, fixed), (pair, pair)):
            check = rep == 2*N and draw == 0 and early is not late
            arms.extend(terms.project(a[0], b[0], inputs, check)
                        for a, b in zip(early, late, strict=True))
        draws.append([[difference(e[c][1], fixed[c][2], pair[c][2]) for c in (0, 1)]
                      for e in (fixed, pair)])
    if len(draws) != parent.DRAWS:
        raise ValueError("missing draw")
    # Same layout as #4909: operator, stream, early, method, draw, block, mark.
    solo, oriented = np.array(draws).transpose(3, 4, 2, 1, 5, 0, 6, 7)
    values, centers, counts, ties = map(np.stack, zip(*arms))
    return (terms.changes(values), centers, counts, ties, overlap, moved, shared,
            solo, oriented[:, 0].copy())
