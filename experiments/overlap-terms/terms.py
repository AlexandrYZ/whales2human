"""Locate paired changes in the listed score at overlapping and other marks."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "group-stages"))
import crossing as parent
from crossing import base, readout, stages
from groups import choose, protected

N = base.REPEATS
# #4850 runs 32-63, D2 then raw. Change in projection and in accuracy points.
PREVIOUS = {10: ([.0505914, .0071758], [1.07956, .31153]),
            12.5: ([-.0046802, -.0023130], [-.09766, -.03560])}


def windows(x):
    return np.stack((x[..., :-1], x[..., 1:]), axis=-2)


def units(d, at):
    """Expose the normalized vectors before the average over marks."""
    i = np.floor(at).astype(int)
    ix = i[..., None] + np.arange(-3, 2)
    if ix.min() < 0 or ix.max() + 1 >= len(d):
        raise ValueError("linear read outside the record")
    u = (at - i)[..., None, None]
    linear = readout.unit((d[ix]*(1-u) + d[ix+1]*u).reshape(*at.shape, 15))
    nearest = readout.vectors(d, readout.nearest(at)[..., None], 0)
    return linear, nearest


def labels(at, rate, rep):
    # Derive membership on the whole listed block, including both boundaries.
    gaps = np.diff(np.floor(at), axis=1)
    overlap = protected(gaps)
    moved = np.stack([[choose(row, (rep, int(2*rate), 0, draw, base.EARLY+j))[1]
                       for j, row in enumerate(overlap)] for draw in range(parent.DRAWS)])
    np.testing.assert_array_equal((overlap & ~moved).sum(-1), (~overlap & moved).sum(-1))
    shared = ((gaps[:, :-1] == 3) & (gaps[:, 1:] == 3)).sum()
    if overlap.sum() != 2*(gaps == 3).sum() - shared:
        raise ValueError("double-counted shared mark")
    return overlap, moved, shared


def project(early, late, inputs, check=False):
    a, _, first = early
    b, vectors, second = late
    scores = parent.project(a, b)
    if check:
        parent.verify_join(first, second, inputs, scores)
    # Keep only the unshifted columns for the individual dot products.
    terms = np.stack([stages.cross([w[:, :1] for w in weights], v)[:, 0]
                      for (weights, _), v in zip(a, vectors, strict=True)])
    center = scores[:, :, 0, 0]
    np.testing.assert_allclose(windows(terms).mean(-1), center[..., 0], rtol=1e-12, atol=1e-12)
    if not np.isfinite(scores).all() or not np.isfinite(terms).all():
        raise ValueError("invalid projection")
    votes = base.credit(scores)
    return terms, center, votes.sum(axis=(-2, -1)), (votes == .5).sum(axis=(-2, -1))


def changes(arms):
    """Late F minus late G at each fixed early template, matching draws."""
    paired = np.stack([[arms[parent.listed(e + "F") + c] - arms[parent.listed(e + "G") + c]
                        for e in ("F", "G")] for c in (0, 1)])
    # operator, signal, early, method, draw, block, then marks or starts
    return paired.transpose(3, 0, 1, 4, 2, 5, 6)


def record(rate, rep):
    times = base.schedule(rep, 0)
    train, test, _ = readout.indices(*times, rate)
    inputs = rate, *times, train[0], test[:, :, :2]
    noise = next(readout.records(rep, rate))
    at = rate * times[1]
    overlap, moved, shared = labels(at, rate, rep)

    def prepare(raw):
        ops = readout.operators(raw)
        return [parent.parts(d, *inputs) for d in ops], [units(d, at) for d in ops], raw

    def signals(stream):
        masks = parent.placements(base.schedule(rep, stream), rate, rep, stream)
        for i, (signal, _) in enumerate(masks):
            if i in parent.MASKS["free"] or i in parent.MASKS["grouped"]:
                if stream == 0:
                    mask = overlap if i == 0 else moved[parent.MASKS["grouped"].index(i)]
                    pos = np.floor(at).astype(int)
                    u = at - pos
                    np.testing.assert_array_equal(signal[pos], .5*np.where(mask, 1-u, u))
                raw = noise.copy()
                raw[:, 0] += signal
                yield prepare(raw)

    empty = prepare(noise)
    arms = [project(empty, empty, inputs)]
    streams = zip(signals(0), signals(1), strict=True)
    fixed = next(streams)
    arms.extend(project(x, x, inputs) for x in fixed)
    for draw, pair in enumerate(streams):
        for first, second in ((fixed, pair), (pair, fixed), (pair, pair)):
            check = rep == N and draw == 0 and first is not second
            arms.extend(project(a, b, inputs, check) for a, b in zip(first, second, strict=True))
    if len(arms) != 3 + 6*parent.DRAWS:
        raise ValueError("missing placement")
    terms, centers, counts, ties = map(np.stack, zip(*arms))
    delta = changes(terms)
    listed = changes(centers[..., 0])
    np.testing.assert_allclose(windows(delta).mean(-1), listed, rtol=1e-12, atol=1e-12)
    return delta, centers, counts, ties, overlap, moved, shared
