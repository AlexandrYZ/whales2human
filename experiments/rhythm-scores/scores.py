"""Attribute changes in recognition to the listed and reversed candidate scores."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "group-stages"))
import crossing as parent
from crossing import base, readout, stages

N = base.REPEATS
PREVIOUS_V = {10: [1.03836, .05773], 12.5: [-.04781, -.04069]}


def endpoint_vectors(d, rate, late):
    """First and last unit vectors contribute two of 48 equally weighted terms."""
    ends = np.stack((late[:, [0, -2]], late[:, [1, -1]]), axis=1)
    linear = np.stack([base.vector(d, x, rate)[0] for x in ends.reshape(-1, 2)])
    nearest = readout.vectors(d, readout.nearest(rate * ends), 0)
    return linear.reshape(nearest.shape) / 24, nearest / 24


def project(early, late):
    scores = parent.project(early[0], late[0])
    common = np.stack([stages.cross(weights, endpoints)[:, 0]
                       for (weights, _), endpoints in zip(early[0], late[1], strict=True)])
    return scores, common


def record(rate, rep):
    """Follow #4818 arm order and also retain the shared endpoint projection."""
    times = base.schedule(rep, 0)
    train, test, _ = readout.indices(*times, rate)
    inputs = rate, *times, train[0], test[:, :, :2]
    noise = next(readout.records(rep, rate))

    def prepare(raw):
        operators = readout.operators(raw)
        return ([parent.parts(d, *inputs) for d in operators],
                [endpoint_vectors(d, rate, times[1]) for d in operators])

    def signals(stream):
        masks = parent.placements(base.schedule(rep, stream), rate, rep, stream)
        for i, (signal, _) in enumerate(masks):
            if i in parent.MASKS["free"] or i in parent.MASKS["grouped"]:
                raw = noise.copy()
                raw[:, 0] += signal
                yield raw

    empty = prepare(noise)
    outputs = [project(empty, empty)]
    streams = zip(signals(0), signals(1), strict=True)
    original = next(streams)
    fixed = [prepare(raw) for raw in original]
    outputs.extend(project(f, f) for f in fixed)
    for draw, pair in enumerate(streams):
        moved = [prepare(raw) for raw in pair]
        for first, second in ((fixed, moved), (moved, fixed), (moved, moved)):
            for c in (0, 1):
                outputs.append(project(first[c], second[c]))
                if rep == draw == 0 and first is not second:
                    a, b = (original, pair) if first is fixed else (pair, original)
                    parent.verify_join(a[c], b[c], inputs, outputs[-1][0])

    # method, arm, operator, fit, test, block, start, candidate
    values, common = (np.moveaxis(np.stack(x), 2, 0) for x in zip(*outputs))
    if len(outputs) != 3 + 6*parent.DRAWS or not np.isfinite(values).all() or not np.isfinite(common).all():
        raise ValueError("missing or invalid candidate scores")
    return values, common


def compact(values, common):
    center = values[:, :, :, 0, 0]
    return np.concatenate((center, common[..., None]), axis=-1), base.credit(values)


def replay(rate, votes):
    parent.replay(rate, votes)
    means = {rule: votes[:, :, parent.listed(rule), :, 0, 0].mean(axis=(1, 2, 4, 5))
             for rule in parent.RULES}
    v = parent.contrasts(**means)["V"]
    np.testing.assert_allclose(v.mean(axis=0)*100, PREVIOUS_V[rate], rtol=0, atol=1e-5)
