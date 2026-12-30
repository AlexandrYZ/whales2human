"""Predict the linear-read interaction from the covariance of shared raw samples."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gap-match"))
from matched import RATES, LIMIT, base, match, partition, rates, terms

REPLAY, FIRST, SIZE = 1984, 2112, 256
LENGTH = 121500
CONTROLS = 8
RATE = RATES[1]
CENTERS = np.array([6, 18, 30, 42])
FORECAST = ("Full", "W0", "Cross", "Shared", "Exclusive")
STREAMS = ("L", "C8", "Net8")


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=1e-12, atol=1e-12)


def schedule(rep, stream):
    # Same draws as pulse-grid, with only eight late gaps replaced per block.
    rng = np.random.default_rng([4652, rep, stream])
    row = np.arange(base.EARLY+base.LATE)
    starts = 120*(row+(row >= base.EARLY))+30+rng.random(len(row))
    gaps = rng.uniform(.3, .8, (len(row), 48))
    columns = np.column_stack((CENTERS-1, CENTERS)).ravel()
    short = np.random.default_rng([5098, rep, stream])
    gaps[base.EARLY:, columns] = short.uniform(.300, .320, (base.LATE, len(columns)))
    marks = np.column_stack([starts, starts[:, None]+gaps.cumsum(axis=1)])
    return marks[:base.EARLY, :48], marks[base.EARLY:]


def reach(center, neighbor):
    """At least one of two taps in the eight raw or seven nearest-D2 samples."""
    k = np.floor(neighbor)
    q = rates.readout.nearest(center)
    return np.stack([abs(k-np.floor(center)) <= 4, (q-4 <= k) & (k <= q+3)])


def triplets(times):
    """Label complete blocks, but match only eligible centers from the outset."""
    r, w = partition(times)[:2]
    chosen = np.zeros_like(r)
    chosen[:, CENTERS] = True
    gap = np.diff(times, axis=1)
    before = np.pad(gap, ((0, 0), (1, 0)))
    after = np.pad(gap, ((0, 0), (0, 1)))
    if not (r | w)[chosen].all():
        raise ValueError("missing 10 Hz contact")
    grid = RATES[1]*times
    for side, delta in ((-1, before), (1, after)):
        if not ((delta[chosen] >= .300) & (delta[chosen] < .320)).all():
            raise ValueError("invalid triplet gap")
        raw, _ = reach(grid[:, CENTERS], grid[:, CENTERS+side])
        if not raw.all():
            raise ValueError("neighbor outside original window")

    eligible = chosen & (before != after)
    nearest = np.minimum(before, after)
    pairs = np.concatenate([match(nearest, r & eligible & side, w & eligible & side)
                            for side in (before < after, after < before)])
    counts = [(r & eligible).sum(), (w & eligible).sum(), (chosen & ~eligible).sum()]
    if np.unique(pairs).size != pairs.size or np.any(abs(np.diff(nearest.ravel()[pairs])) > LIMIT):
        raise ValueError("invalid matched marks")
    ids = pairs.ravel()
    near = np.where(before.ravel()[ids] < after.ravel()[ids], -1, 1)
    np.testing.assert_array_equal(near[::2], near[1::2])
    return np.array(counts), pairs, near


def labels(times, ids, near):
    """Pair strata use only the original listed positions."""
    t = times.ravel()
    adjacent = np.column_stack((ids+near, ids-near))
    focal = RATES[1]*t[ids, None]
    raw, nearest = reach(focal, RATES[1]*t[adjacent])
    contact = abs(np.floor(focal)-np.floor(RATES[1]*t[adjacent])) == 3
    if not raw.all():
        raise ValueError("missing original tap")
    np.testing.assert_array_equal(contact.sum(axis=1), np.tile([1, 0], len(ids)//2))
    np.testing.assert_array_equal(nearest.sum(axis=1), np.tile([2, 1], len(ids)//2))
    r, w = contact[::2, 0], nearest[1::2, 0]
    return 2*(~r).astype(int) + (~w)


def phases(t, center, side):
    """R targets in N, F order. The noise and nearest sample stay anchored at q."""
    at = t[center]
    gaps = RATE*np.stack((at-t[center-1], t[center+1]-at))
    d = (4-gaps.max(axis=0))/2
    if not ((d > 0) & (d <= .125)).all():
        raise ValueError("no symmetric phase pair")
    q = rates.readout.nearest(RATE*at)
    direction = np.stack((side, -side))
    target = q+direction*d
    offset = target/RATE-at
    local = RATE*(t[center[:, None]+np.arange(-1, 2)]+offset[..., None])
    floor = np.floor(local)
    np.testing.assert_array_equal(floor[..., 0], np.stack((q-4, q-4)))
    np.testing.assert_array_equal(floor[..., 1], q-(direction < 0))
    np.testing.assert_array_equal(floor[..., 2], np.stack((q+3, q+3)))
    np.testing.assert_array_equal(rates.readout.nearest(local[..., 1]), np.stack((q, q)))
    if not reach(target[..., None], local[..., ::2]).all():
        raise ValueError("neighbor missing from a read")
    return target, offset, d


def layout(times, pairs, side):
    """Rows correspond to whole local blocks, including a separate unchanged W."""
    t = times.ravel()
    r, w = pairs.T
    target, offset, d = phases(t, r, side)
    ids = np.stack((r, r, r, r, w))
    # Cross N and F renderings with N and F reads in that order.
    shift = np.vstack((offset[[0, 0, 1, 1]], np.zeros(len(w))))
    read = np.vstack((target[[0, 1, 0, 1]], RATE*t[w]))
    return ids, shift, read, d


def local_pulses(marks, ids, shift, side, ix):
    """Map local taps to source ordinals once, before applying the 17 masks."""
    row, center = np.unravel_index(ids.ravel(), marks.shape)
    original = marks[row]
    times = original+shift.ravel()[:, None]
    np.testing.assert_allclose(np.diff(times), np.diff(original), atol=1e-10, rtol=0)
    near = np.tile(side, len(ids))
    neighbor = center+np.stack((near, -near, near, -near))
    moves = np.array([-.040, -.040, .040, .040])[:, None]
    at = np.broadcast_to(times, (4, *times.shape)).copy()
    index = np.arange(4)[:, None], np.arange(len(row)), neighbor
    at[index] += moves
    at *= RATE
    pulse = at[index]
    np.testing.assert_allclose(pulse[:2] % 1, pulse[2:] % 1, atol=1e-10, rtol=0)
    for rounding in (np.floor, rates.readout.nearest):
        grid = rounding(at)
        if (np.diff(grid) < 3).any():
            raise ValueError("invalid probe spacing")
        k = grid[index]
        np.testing.assert_array_equal(k[:2]+1, k[2:])

    # Spacing prevents collisions. Clip to the eight samples only after the probe.
    first = np.floor(at).astype(int)
    start = first-ix[:, :1]
    arm, window, mark = np.nonzero((start >= -1) & (start < 8))
    pos = start[arm, window, mark]
    u = (at-first)[arm, window, mark]
    ordinal = row[window], mark

    def render(mask):
        a = .5*np.where(mask[ordinal], 1-u, u)
        b = .5*np.where(mask[ordinal], u, 1-u)
        padded = np.zeros((4, len(row), 10))
        padded[arm, window, pos+1] = a
        padded[arm, window, pos+2] = b
        return padded[..., 1:-1]

    return render


def read_phases(x, n):
    """Split the R positions by read phase, keeping the two renderings apart."""
    y = x[..., :4*n].reshape(*x.shape[:-1], 2, 2, n)
    return np.moveaxis(y, -2, 0)


def linear_vectors(reads, n):
    """Read phase, operator, probe, rendering, pair, then 15 components."""
    return np.moveaxis(read_phases(reads[:, 0].swapaxes(-1, -2), n), -3, -1)


def divisor(pulse, noise):
    sn, sf = np.linalg.norm(pulse+noise, axis=-1)
    k = sn*sf*(sn+sf)
    if not np.isfinite(k).all() or (k <= 0).any():
        raise ValueError("invalid interaction divisor")
    return k


def operators(at):
    """One axis on the common q-4 through q+4 grid, shape (phase, op, pair, 5, 9)."""
    floors = np.floor(at).astype(int)
    q = rates.readout.nearest(at)
    np.testing.assert_array_equal(q[0], q[1])
    np.testing.assert_array_equal(abs(floors[0]-floors[1]), 1)
    # D2 and raw stencils centered on each of the seven interior samples.
    eye = np.eye(9)
    stencils = np.stack([np.diff(eye, n=2, axis=0), eye[1:-1]])
    rows = floors[..., None]-q[..., None]+1+np.arange(5)
    frac = (at-floors)[None, ..., None, None]
    a = (1-frac)*stencils[:, rows]+frac*stencils[:, rows+1]
    return a.swapaxes(0, 1)


def forecast(pulse, y, a, weights):
    """Only pulse axis one survives expectation. All three axes enter K_Y."""
    k = divisor(pulse, y)
    # Project both the pulses and the template back onto the nine raw indices.
    pn, pf = np.einsum("honik,homrni->homrnk", a, pulse[..., ::3])
    wn, wf = np.einsum("honik,oi->honk", a, weights[:, ::3])[:, :, None, None]
    terms_by_index = (wn+wf)*(pf-pn)
    shared_mask = np.any(a != 0, axis=-2).all(axis=0)[:, None, None]
    full = terms_by_index.sum(axis=-1)
    within = (wf*pf-wn*pn).sum(axis=-1)
    cross = (wn*pf-wf*pn).sum(axis=-1)
    shared = (terms_by_index*shared_mask).sum(axis=-1)
    exclusive = (terms_by_index*~shared_mask).sum(axis=-1)
    close(full, within+cross)
    close(full, shared+exclusive)
    return np.stack([full, within, cross, shared, exclusive])/k


def interaction(pulse, z, j, y, weights):
    """Observed cells. The original late noise is never an input to forecast."""
    def dot(x, v):
        return np.einsum("...k,...k->...", x, v)

    def project(x):
        return np.einsum("o...k,ok->o...", x, weights)

    def mixed(noise):
        return 2*(dot(pulse[1], noise[1])-dot(pulse[0], noise[0]))

    m = mixed(z)
    pbar, zbar, jbar = pulse.mean(axis=0), z.mean(axis=0), j.mean(axis=0)
    k = divisor(pulse, y)
    uz, uy = m/divisor(pulse, z), m/k
    original, swapped = project(pbar+zbar), project(pbar+jbar)
    zz, jz, zy, jy = uz*original, uz*swapped, uy*original, uy*swapped
    # Reverse only the original late noise, leaving K_Y and the fits fixed.
    reverse = mixed(-z)/k
    close((zy+reverse*project(pbar-zbar))/2, uy*project(zbar))
    close((jy+reverse*swapped)/2, 0.)
    close(zy-jy, uy*project(zbar-jbar))
    return np.stack([zz, jz, zy, jy])


def probes(x):
    ne, fe, nl, fl = x
    return ((ne-fe)+(nl-fl))/2


def raw_noise(seed, rows):
    return np.random.default_rng(seed).standard_normal((rows, 3))


def prefix_limit(train, late):
    stop = int(train.max())+1
    if stop > late.min():
        raise ValueError("late noise in training")
    return stop


def project(rep, schedules, side, ids, shift, read, predict):
    early = schedules[0][0]
    background = early[:, None, :] + np.array([0, -17, 17])[:, None]
    train, frac = rates.spans(RATE*background, LENGTH)
    ix, u = rates.spans(read.ravel(), LENGTH)
    stop = prefix_limit(train, ix)
    n = ids.shape[1]

    def linear(raw):
        return linear_vectors(rates.reads(raw, u)[:, :, None], n)

    # In prediction mode no late original noise or projected replacement exists.
    noise = raw_noise([28122026, rep, 25], stop if predict else LENGTH)
    early_noise = noise[train]
    y = linear(raw_noise([5111, rep, 25], LENGTH)[ix])
    if predict:
        a = operators(read[:2])
    else:
        z = linear(noise[ix])
        j = linear(raw_noise([5109, rep, 25], LENGTH)[ix])

    contributions = []
    for stream, schedule_pair in enumerate(schedules):
        masks = rates.masks(schedule_pair, 10, rep, stream)
        render = local_pulses(schedule_pair[1], ids, shift, side, ix)

        def placement(mask):
            signal = rates.plant(schedule_pair, RATE, mask, LENGTH)
            raw = early_noise.copy()
            raw[..., 0] += signal[train]
            vectors = rates.readout.unit(rates.reads(raw, frac)).mean(axis=-2)
            weights = np.array([[base.template(v) for v in op] for op in vectors])
            taps = render(mask[1])
            clean = np.zeros((*taps.shape, 3))
            clean[..., 0] = taps
            return weights, linear_vectors(rates.reads(clean, u), n)

        def score(data, weights):
            _, pulse = data
            if predict:
                values = forecast(pulse, y, a, weights)
            else:
                values = interaction(pulse, z, j, y, weights)
            return probes((values[:, 0]-values[:, 1]).swapaxes(0, 1))

        kept = placement(masks[0])
        fits, baseline = [], []
        for mask in masks[1:]:
            moved = placement(mask)
            weights = (kept[0]+moved[0]).mean(axis=1)/2
            fits.append(weights)
            baseline.append(score(moved, weights))
        # The kept reads are shared. Apply their mean template once.
        contributions.append(score(kept, np.mean(fits, axis=0))-np.mean(baseline, axis=0))

    parts = np.stack(contributions, axis=-1)
    if not np.isfinite(parts).all():
        raise ValueError("nonfinite projection")
    if predict:
        close(parts[0], parts[1]+parts[2])
        close(parts[0], parts[3]+parts[4])
        return parts
    zz, jz, zy, jy = parts
    dz, dy = zz-jz, zy-jy
    hz, hj = zz-zy, jz-jy
    close(dz-dy, hz-hj)
    return np.stack([zz, jz, zy, jy, dz, dy, hz, hj, dz-dy])


def record(rep, predict):
    schedules = [schedule(rep, c) for c in range(CONTROLS+1)]
    late = schedules[0][1]
    counts, pairs, near = triplets(late)
    cells = labels(late, pairs.ravel(), near)
    if not len(pairs):
        return counts, pairs, cells, None
    side = near[::2]
    ids, shift, read, _ = layout(late, pairs, side)
    return counts, pairs, cells, project(rep, schedules, side, ids, shift, read, predict)


def streams(x):
    listed = x[..., 0]
    control = x[..., 1:].mean(axis=-1)
    return np.stack([listed, control, listed-control], axis=-1)


def replay(records):
    np.testing.assert_array_equal(np.sum([r[0] for r in records], axis=0), [6221, 18355, 0])
    counts = np.bincount(np.concatenate([r[2] for r in records]), minlength=4)
    np.testing.assert_array_equal(counts, [2295, 1691, 1124, 847])
    if len(records) != FIRST-REPLAY or counts.sum() != 5957 or any(r[3] is None for r in records):
        raise ValueError("incomplete replay")
    actual = np.mean([streams(r[3]).mean(axis=(1, 2)) for r in records], axis=0).T
    expected = [[.0067674, .0002928, .0091923, .0008319, .0064746, .0083604,
                 -.0024250, -.0005391, -.0018859],
                [-.0000418, -.0000322, -.0001123, -.0000448, -.0000096, -.0000675,
                 .0000705, .0000126, .0000579],
                [.0068091, .0003250, .0093046, .0008767, .0064842, .0084279,
                 -.0024954, -.0005517, -.0019437]]
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-7)
    return actual


def fmt(x):
    return " ".join(f"{v:.10f}" for v in np.ravel(x))


def forecasts(records):
    if len(records) != SIZE:
        raise ValueError("incomplete prediction set")
    lines = ["Run pairs "+" ".join(f"{name}_{s}" for name in FORECAST for s in STREAMS)]
    rows = []
    for rep, (_, pairs, _, parts) in enumerate(records, FIRST):
        if not len(pairs):
            lines.append(f"{rep} 0 NA")
            continue
        row = streams(parts).mean(axis=(1, 2))
        rows.append(row)
        lines.append(f"{rep} {len(pairs)} "+fmt(row))
    if rows:
        lines.append(f"Mean {sum(len(r[1]) for r in records)} "+fmt(np.mean(rows, axis=0)))
    return "\n".join(lines)


def batch(pool, start, stop, predict):
    return list(pool.map(record, range(start, stop), [predict]*(stop-start)))


if __name__ == "__main__":
    if sys.argv[1:] != ["--predict"]:
        raise SystemExit("Use --predict to prepare the numerical forecasts")
    with ProcessPoolExecutor(max_workers=5) as pool:
        replay(batch(pool, REPLAY, FIRST, False))
        print(forecasts(batch(pool, FIRST, FIRST+SIZE, True)))
