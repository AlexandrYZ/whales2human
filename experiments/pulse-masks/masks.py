"""Compare overlap-based and random choices of which split pulses to keep."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "readout-stages"))
import stages
from stages import base, readout

DRAWS = 16
# Each placement is scored on the listed schedule and on the unrelated one.
RULES = {"full": [0], "free": [1], "random": range(2, 2 + 3*DRAWS, 3),
         "scaled": range(3, 3 + 3*DRAWS, 3), "phase": range(4, 4 + 3*DRAWS, 3)}
PREVIOUS = {
    10: [[[28.30404, 24.38151, 28.54818, 27.01823], [25.29297, 22.81901, 21.38672, 20.67057]],
         [[22.26562, 18.14779, 22.94922, 21.24023], [20.06836, 16.86198, 17.61068, 16.14583]]],
    12.5: [[[26.77409, 25.60221, 25.45573, 27.76693], [25.79753, 24.56055, 24.59310, 26.07422]],
           [[20.75195, 18.29427, 21.72852, 21.09375], [19.79167, 17.91992, 20.86589, 20.57292]]],
}


def protected(gaps):
    """Mark both endpoints once, including shared endpoints in chains."""
    overlap = gaps == 3
    return np.pad(overlap, ((0, 0), (0, 1))) | np.pad(overlap, ((0, 0), (1, 0)))


def choose(keep, quarter, order):
    """Use the same random priorities with and without quarter matching."""
    count = keep.sum(axis=1, keepdims=True)
    random = order.argsort(axis=1) < count
    bins = np.take_along_axis(quarter, order, axis=1)
    phase = np.zeros_like(keep)
    for k in range(4):
        quota = (keep & (quarter == k)).sum(axis=1, keepdims=True)
        member = bins == k
        chosen = member & (member.cumsum(axis=1) <= quota)
        group = np.zeros_like(keep)
        np.put_along_axis(group, order, chosen, axis=1)
        np.testing.assert_array_equal((group & (quarter == k)).sum(axis=1), quota[:, 0])
        phase |= group
    for mask in (random, phase):
        np.testing.assert_array_equal(mask.sum(axis=1), count[:, 0])
    return random, phase


def blocks(at, width, seed, first_row):
    """Padded rows with sample positions relative to the start of each block."""
    i = np.floor(at).astype(int)
    gaps = np.diff(i, axis=1)
    if i.min() < 2 or i.max() + 3 >= width or gaps.min() < 3 or np.diff(readout.nearest(at), axis=1).min() < 3:
        raise ValueError("invalid spacing or insufficient padding")
    u = at - i
    quarter = np.floor(4*u).astype(int)
    x, y = .5 * (1-u), .5 * u
    isolated = (6*(x**2 + y**2) - 8*x*y).sum(axis=1)
    touch = gaps == 3
    keep = protected(gaps)
    rows = np.arange(len(at))[:, None]

    def extra(a, b):
        return np.where(touch, 2*b[:, :-1]*a[:, 1:], 0.).sum(axis=1)

    # In free both ends of each touching pair retain their original orientation.
    target = isolated + extra(x, y)

    def plant(mask, scale_block=False):
        a, b = np.where(mask, x, y), np.where(mask, y, x)
        cross = extra(a, b)
        total = isolated + cross
        scale = np.sqrt(target / total) if scale_block else np.ones_like(total)
        signal = np.zeros((len(at), width))
        signal[rows, i] = a * scale[:, None]
        signal[rows, i + 1] = b * scale[:, None]
        measured = (np.diff(signal, n=2, axis=1)**2).sum(axis=1)
        np.testing.assert_allclose(measured, target if scale_block else total, rtol=1e-12, atol=1e-12)
        both = touch & mask[:, :-1] & mask[:, 1:]
        one = touch & (mask[:, :-1] ^ mask[:, 1:])
        stats = [at.size, keep.sum(), touch.sum(), mask.sum(), both.sum(), one.sum(),
                 np.abs(1-2*u)[~mask].sum(), (cross * scale**2).sum(), measured.sum(),
                 scale.min(), scale.max()]
        return signal, stats

    yield plant(np.zeros_like(keep))
    yield plant(keep)
    for draw in range(DRAWS):
        order = np.stack([np.random.default_rng([4699, *seed, draw, first_row+j]).permutation(at.shape[1])
                          for j in range(len(at))])
        random, phase = choose(keep, quarter, order)
        yield plant(random)
        yield plant(random, scale_block=True)
        yield plant(phase)


def placements(times, rate, rep, stream):
    width = int(120 * rate)
    seed = (rep, int(2 * rate), stream)
    groups = []
    for marks, start in zip(times, (0, base.EARLY + 1), strict=True):
        rows = np.arange(start, start + len(marks))
        local = rate * marks - rows[:, None] * width
        # Row numbers for seeds exclude the empty slot in the time series.
        groups.append(blocks(local, width, seed, 0 if start == 0 else base.EARLY))
    for (early, a), (late, b) in zip(*groups, strict=True):
        yield np.concatenate([early.ravel(), np.zeros(width), late.ravel()]), [a, b]


def record(rate, rep):
    times = base.schedule(rep, 0)
    train, test, _ = readout.indices(*times, rate)
    inputs = rate, *times, train[0], test[:, :, :2]
    noise = next(readout.records(rep, rate))

    def score(raw):
        return np.stack([stages.grid(d, *inputs) for d in readout.operators(raw)])

    scores, stats = [score(noise)], []
    listed = placements(times, rate, rep, 0)
    unrelated = placements(base.schedule(rep, 1), rate, rep, 1)
    for pair in zip(listed, unrelated, strict=True):
        stats.append([summary for _, summary in pair])
        for signal, _ in pair:
            raw = noise.copy()
            raw[:, 0] += signal
            scores.append(score(raw))
    # method, noise then paired arms, operator, fit, test, block, start, alternative
    values = np.moveaxis(np.stack(scores), 2, 0)
    if not np.isfinite(values).all():
        raise ValueError("nonfinite projection")
    return values, np.array(stats)


def replay(rate, votes):
    if (votes[:, :, :5] == .5).any():
        raise ValueError("unexpected #4699 tie")
    for j, operators in enumerate(PREVIOUS[rate]):
        for i, expected in zip((1, 3), operators, strict=True):
            m, d = base.summarize(votes[:, :, [0, i, i + 1], j])
            np.testing.assert_allclose(100 * d[:, :, 1].mean(axis=0), expected, rtol=0, atol=1e-5)
            for k in range(len(stages.METHODS)):
                if base.decide(m[:, k], d[:, k])[0] != "yes":
                    raise ValueError("alignment differs from #4699")
