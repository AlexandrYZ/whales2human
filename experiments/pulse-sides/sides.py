"""Restore neighboring pulses on each side of a late read, in both orders."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pulse-neighbors"))
import neighbors
from neighbors import N, base, parent, readout, stages, terms, windows

# Runs 96-127 of #4914, columns D2 then raw. C, S, H and accuracy points.
PREVIOUS = {
    10: [[.0845207, .1344937], [-.1776634, .0890000], [.2621841, .0454937],
         [1.1957804, .1742045]],
    12.5: [[-.7807488, -.3056340], [-.7146031, -.3159989], [-.0661457, .0103649],
           [-.0846863, .0180562]],
}


def check(a, b):
    if not np.allclose(a, b, atol=1e-12, rtol=1e-12):
        raise ValueError("read or contrast identity failed")


def coverage(ix, pos, length):
    """Bits 1 and 2 flag earlier and later pulse support, even for zero components."""
    support = np.zeros(length, dtype=bool)
    support[pos] = support[pos+1] = True
    earlier = (support[ix] & (ix < pos[..., None])).any(-1)
    later = (support[ix] & (ix > pos[..., None]+1)).any(-1)
    if earlier[:, 0].any() or later[:, -1].any():
        raise ValueError("read reaches outside its block")
    return earlier.astype(int) + 2*later


def side_units(noise, signal, ix, fraction, pos, sides):
    """Crop clean components before adding the same noise and normalizing."""
    # The pulse at pos occupies two samples. Starts are at least three apart.
    before = ix < pos[..., None]
    after = ix > pos[..., None]+1
    clean = signal[ix]
    raw = np.broadcast_to(noise[ix], (4, *ix.shape, 3)).copy()
    raw[..., 0] += np.stack([clean * mask for mask in
                             (~(before | after), ~after, ~before, np.ones_like(after))])
    u = fraction[..., None, None]
    units = []
    for d in (np.diff(raw, n=2, axis=-2), raw[..., 1:-1, :]):
        left, right = d[..., :-1, :], d[..., 1:, :]
        reads = []
        for x in (left*(1-u) + right*u, np.where(u >= .5, right, left)):
            s, p, n, c = x
            check(c + s, p + n)
            reads.append(readout.unit(x.reshape(*x.shape[:-2], 15)))
        units.append(reads)
    result = np.array(units)
    s, p, n, c = np.moveaxis(result, 2, 0)
    for absent, first, second in ((sides & 1 == 0, p, n), (sides & 2 == 0, n, p)):
        check(s[:, :, absent], first[:, :, absent])
        check(c[:, :, absent], second[:, :, absent])
    return result


def verify_block(noise, signal, at, pos, vectors):
    """Direct whole-record check selected by ordinal indices, without using spans."""
    for k in (0, 24, 48):
        for state, selected in enumerate((pos[0, k:k+1], pos[0, :k+1], pos[0, k:], pos[0])):
            raw = noise.copy()
            indices = selected[:, None] + np.arange(2)
            raw[indices, 0] += signal[indices]
            direct = [terms.units(d, at[:1, k:k+1]) for d in readout.operators(raw)]
            check(vectors[:, :, state, 0, k], np.array(direct)[:, :, 0, 0])


def project(early, late, inputs, join=False):
    a, _ = early
    b, partial = late
    full = terms.project(a, b, inputs, join)
    extra = np.stack([stages.cross([w[:, :1] for w in weights], v)[:, 0]
                      for (weights, _), v in zip(a[0], partial, strict=True)])
    return (*full, extra)


def record(rate, rep):
    times = base.schedule(rep, 0)
    train, test, _ = readout.indices(*times, rate)
    inputs = rate, *times, train[0], test[:, :, :2]
    noise = next(readout.records(rep, rate))
    at = rate * times[1]
    ix, fraction = neighbors.spans(at, len(noise))
    overlap, moved, shared = terms.labels(at, rate, rep)
    support = []

    def prepare(raw):
        ops = readout.operators(raw)
        vectors = np.array([terms.units(d, at) for d in ops])
        return [parent.parts(d, *inputs) for d in ops], vectors, raw

    def signals(stream):
        schedule = base.schedule(rep, stream)
        planted = rate * schedule[1]
        pos = np.floor(planted).astype(int)
        u = planted - pos
        sides = coverage(ix, pos, len(noise))
        support.append(sides)
        isolated = neighbors.isolated(noise, ix, fraction, planted)
        for i, (signal, _) in enumerate(parent.placements(schedule, rate, rep, stream)):
            if i not in parent.MASKS["free"] and i not in parent.MASKS["grouped"]:
                continue
            if stream == 0:
                keep = overlap if i == 0 else moved[parent.MASKS["grouped"].index(i)]
            else:
                keep = signal[pos] == .5*(1-u)
            np.testing.assert_array_equal(signal[pos], .5*np.where(keep, 1-u, u))
            np.testing.assert_array_equal(signal[pos+1], .5*np.where(keep, u, 1-u))
            raw = noise.copy()
            raw[:, 0] += signal
            full = prepare(raw)
            vectors = side_units(noise, signal, ix, fraction, pos, sides)
            check(vectors[:, :, 3], full[1])
            check(vectors[:, :, 0], np.where(keep[..., None], isolated[:, :, 0], isolated[:, :, 1]))
            if rep == 3*N and i in (0, parent.MASKS["grouped"][0]):
                verify_block(noise, signal, at, pos, vectors)
            yield full, vectors[:, :, :3]

    empty = prepare(noise)
    null = terms.project(empty, empty, inputs)
    arms = [(*null, np.repeat(null[0][:, :, None], 3, axis=2))]
    streams = zip(signals(0), signals(1), strict=True)
    fixed = next(streams)
    arms.extend(project(x, x, inputs) for x in fixed)
    for draw, pair in enumerate(streams):
        for early, late in ((fixed, pair), (pair, fixed), (pair, pair)):
            join = rep == 3*N and draw == 0 and early is not late
            arms.extend(project(a, b, inputs, join) for a, b in zip(early, late, strict=True))
    if len(arms) != 3 + 6*parent.DRAWS:
        raise ValueError("missing placement")
    values, centers, counts, ties, partial = map(np.stack, zip(*arms))
    # Each change has operator, stream, early, method, draw, block, mark axes.
    states = [terms.changes(partial[:, :, :, k]) for k in range(3)]
    return (terms.changes(values), centers, counts, ties, overlap, moved, shared,
            *states, np.stack(support))
