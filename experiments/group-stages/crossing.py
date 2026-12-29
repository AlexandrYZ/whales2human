"""Cross original and relocated pulse groups in training and testing."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pulse-groups"))
from groups import DRAWS, RULES as MASKS, base, placements, readout, stages

# Training first. One shared noise arm, then listed and unrelated pairs.
RULES = {"FF": [0], "FG": range(1, 1 + 3*DRAWS, 3),
         "GF": range(2, 2 + 3*DRAWS, 3), "GG": range(3, 3 + 3*DRAWS, 3)}
# #4776 centers, D2 then raw, FF then GG, LL NL LN NN.
PREVIOUS = {
    10: [[[76.69271, 74.12109, 70.2474, 69.01042], [75.15869, 72.78239, 68.868, 67.56592]],
         [[79.42708, 78.0599, 74.05599, 73.20964], [79.14225, 77.6001, 73.48429, 73.1486]]],
    12.5: [[[76.95312, 75.09766, 70.3776, 70.50781], [77.03857, 75.01628, 70.33285, 70.81706]],
           [[80.30599, 79.29688, 76.52995, 77.05078], [80.31209, 79.41081, 76.53809, 77.00806]]],
}


def parts(d, rate, early, late, train, test):
    """Keep the fits and windows from stages.grid separate until placement is chosen."""
    traces = base.views(d)
    linear = np.column_stack([base.template(np.stack([base.vector(t, x, rate) for x in early]))
                              for t in traces])
    direct = np.column_stack([base.template(readout.vectors(d, train, step))
                              for step in base.STEPS])
    pairs = [(x, base.reversed_gaps(x)) for row in late for x in (row[:-1], row[1:])]
    windows = np.stack([[base.vector(t, x, rate)[0] for pair in pairs for x in pair]
                        for t in traces]).reshape(len(traces), len(late), 2, 2, 15)
    nearest = np.stack([readout.vectors(d, test, step) for step in base.STEPS])
    return (linear, direct), (windows, nearest)


def project(early, late):
    return np.stack([stages.cross(weights, windows)
                     for (weights, _), (_, windows) in zip(early, late, strict=True)])


def verify_join(early, late, inputs, expected):
    cut = int(base.EARLY * 120 * inputs[0])
    raw = np.concatenate((early[:cut], late[cut:]))
    direct = np.stack([stages.grid(d, *inputs) for d in readout.operators(raw)])
    np.testing.assert_allclose(direct, expected, rtol=0, atol=1e-12)
    np.testing.assert_array_equal(base.credit(direct), base.credit(expected))


def record(rate, rep):
    times = base.schedule(rep, 0)
    train, test, _ = readout.indices(*times, rate)
    inputs = rate, *times, train[0], test[:, :, :2]
    noise = next(readout.records(rep, rate))

    def prepare(raw):
        return [parts(d, *inputs) for d in readout.operators(raw)]

    def signals(stream):
        masks = placements(base.schedule(rep, stream), rate, rep, stream)
        for i, (signal, _) in enumerate(masks):
            if i in MASKS["free"] or i in MASKS["grouped"]:
                raw = noise.copy()
                raw[:, 0] += signal
                yield raw

    empty = prepare(noise)
    scores = [project(empty, empty)]
    streams = zip(signals(0), signals(1), strict=True)
    original = next(streams)
    fixed = [prepare(raw) for raw in original]
    scores.extend(project(f, f) for f in fixed)
    for draw, pair in enumerate(streams):
        moved = [prepare(raw) for raw in pair]
        for first, second in ((fixed, moved), (moved, fixed), (moved, moved)):
            for c in (0, 1):
                scores.append(project(first[c], second[c]))
                if rep == draw == 0 and first is not second:
                    a, b = (original, pair) if first is fixed else (pair, original)
                    verify_join(a[c], b[c], inputs, scores[-1])

    # method, arm, operator, fit, test, block, start, alternative
    values = np.moveaxis(np.stack(scores), 2, 0)
    if len(scores) != 3 + 6*DRAWS or not np.isfinite(values).all():
        raise ValueError("incomplete or nonfinite projections")
    return values


def listed(rule):
    return 1 + 2*np.array(RULES[rule])


def replay(rate, votes):
    for rule, expected in zip(("FF", "GG"), np.array(PREVIOUS[rate]).transpose(1, 0, 2), strict=True):
        ix = listed(rule)
        averaged = []
        for arm in ([0], ix, ix + 1):
            values = votes[:, :, arm]
            if (values == .5).any():
                raise ValueError("unexpected #4776 tie")
            averaged.append(values.mean(axis=2))
        m, d = base.summarize(np.stack(averaged, axis=2))
        center = m[:, :, 1, :, 0, 0].mean(axis=0).T
        np.testing.assert_allclose(100 * center, expected, rtol=0, atol=1e-5)
        for k in range(len(stages.METHODS)):
            for j in range(2):
                if base.decide(m[:, k, :, j], d[:, k, :, j])[0] != "yes":
                    raise ValueError("alignment differs from #4776")
