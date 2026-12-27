"""Step 2 from finite minutes and edges. No tracking or scoring code imported.

From the repository run python3 -IB experiments/course-pool/witness.py DIRECTORY
with minutes.csv, edges.csv and parent.csv in DIRECTORY. Reports go to stdout.
"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
import hashlib
from itertools import chain
from math import cos, sin, sqrt
from pathlib import Path

import numpy as np


def records(path):
    with path.open(newline="") as handle:
        yield from csv.DictReader(handle)


def start(name):
    return datetime.strptime(name.split('.')[-2][:15], '%Y%m%dT%H%M%S')


def roster(directory):
    """Find cases using keys only. A minute belongs to one local track."""
    edges = defaultdict(set)
    for row in records(directory / 'edges.csv'):
        f = row['recording']
        i, j = int(row['i']), int(row['j'])
        assert i != j and j not in edges[f, i]
        edges[f, i].add(j)
        edges[f, j].add(i)

    blocks = defaultdict(lambda: defaultdict(dict))
    origins = set()
    for row in records(directory / 'minutes.csv'):
        f, kind = row['recording'], row['kind']
        i, k, minute = (int(row[a]) for a in ('whale', 'k', 'minute'))
        assert min(i, minute) >= 0
        if kind == 'all':
            assert k == 0
        else:
            assert k >= 2 and k % 2 == 0
            if kind == 'previous':
                assert k - 4 <= minute < k
                origins.add((f, k))
            else:
                assert kind == 'next' and k <= minute < k + 2
        slot = blocks[f, k, kind][f, i]
        assert minute not in slot
        slot[minute] = (row['speed'], row['error'], row['bearing'])

    prior = {f: tracks for (f, _, kind), tracks in blocks.items() if kind == 'all'}
    for f, k in sorted(origins):
        # Compare recording starts, crossing midnight, not issue times.
        older = {key: w for g in prior if 0 < (start(f) - start(g)).total_seconds() <= 5400
                 for key, w in prior[g].items() if len(w) >= 2}
        for key, w in prior.get(f, {}).items():
            early = {m: v for m, v in w.items() if m < k - 4}
            if len(early) >= 2:
                older[key] = early
        if not older:
            continue

        past = {key: w for key, w in blocks[f, k, 'previous'].items() if len(w) >= 2}
        future = blocks.get((f, k, 'next'), {})
        for target in sorted(past.keys() & future.keys()):
            recent = {a: w for a, w in past.items() if a[1] in edges[target]}
            if recent:
                repeats = sorted(older.keys() & recent.keys())
                yield (f, k, target[1]), repeats, older, recent, past[target], future[target]


def pool(parts, axis):
    """Use weighted rectangular least squares, with two zero-speed prior rows."""
    a, b = [[sqrt(2.16), 0.], [0., sqrt(2.16)]], [0., 0.]
    for piece in parts:
        for speed, error, bearing in piece.values():
            angle = float(bearing)
            factor = 1 / sqrt(len(piece) * (float(error)**2 + .49))
            a.append([-factor * sin(angle), factor * cos(angle)])
            b.append(factor * float(speed))
    return np.linalg.lstsq(a, b, rcond=None)[0] @ axis


def features(case):
    (_, k, _), repeated, older, recent, past, future = case
    last, _, bearing = map(float, past[max(past)])
    axis = (-sin(bearing), cos(bearing))
    before = pool(older.values(), axis)
    now = pool(recent.values(), axis)
    original = pool(chain(older.values(), recent.values()), axis)
    combined = older.copy()
    for key, w in recent.items():
        prior = older.get(key, {})
        assert not (prior.keys() & w.keys())
        combined[key] = prior | w
    revised = pool(combined.values(), axis)
    if not repeated:
        assert abs(original - revised) <= 1e-10
    else:
        assert k >= 6
    mean = lambda w: np.mean([float(v[0]) for v in w.values()])
    return last, mean(past), before, original, now, mean(future), revised


def published_overlap(cases):
    ref = Path(__file__).resolve().parent.parent / 'adeon/corrected/season-forecasts.csv'
    digest = '9a90e3dc78a134748a40a9ef3e5cd25016cc86c50685350acfd10a9b9d0f5b80'
    assert hashlib.sha256(ref.read_bytes()).hexdigest() == digest
    old = Counter((r['recording'], int(r['second'])) for r in records(ref))
    new = Counter((f, k * 60) for (f, k, _), *_ in cases)
    joint = old & new
    print('published, reconstructed, shared origins', len(old), len(new), len(joint))
    print('published, reconstructed, overlap cap by row',
          sum(old.values()), sum(new.values()), sum(joint.values()))


def check_parent(directory, cases, z):
    issued = defaultdict(list)
    for r in records(directory / 'parent.csv'):
        issued[r['recording'], int(r['k'])].append(
            [float(r[col]) for col in ('last', 'mean', 'older', 'pool', 'now', 'next')])
    # The parent has no B labels. Its row order within an issue follows local index.
    assert Counter(case[0][:2] for case in cases) == {key: len(v) for key, v in issued.items()}
    parent = np.array([row for key in sorted(issued) for row in issued[key]])
    print('parent max absolute error by column', np.max(abs(z[:, :6] - parent), axis=0))
    np.testing.assert_allclose(z[:, :6], parent, rtol=0, atol=1e-10)


def partial(z, extra=None):
    """Uncentered residual cosine and parent SD diagnostic, with no intercept."""
    x = z[:, [0, 1] if extra is None else [0, 1, extra]]
    y = z[:, 4:6]
    beta, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    if rank < x.shape[1]:
        return np.nan, np.nan
    a, b = (y - x @ beta).T
    length = np.linalg.norm(a) * np.linalg.norm(b)
    spread = len(a) * np.std(a) * np.std(b)
    return ((a @ b) / length if length else np.nan,
            (a @ b) / spread if spread else np.nan)


def paired(z):
    a, b = partial(z, 3)[0], partial(z, 6)[0]
    return np.array([a, b, b-a])


def report(z, days, unique, exposed):
    for name, pos in [('own', None), ('older', 2), ('original', 3), ('revised', 6)]:
        print(name, 'cosine, SD diagnostic', *partial(z, pos))
    point = paired(z)
    print('original, revised, revised minus original', *point)
    print('omit date, omitted rows, omitted exposures, original, revised, change')
    for day in unique:
        cut = days == day
        print(day, cut.sum(), exposed[cut].sum(), *paired(z[~cut]))
    cut = np.isin(days, ['20180909', '20180910', '20180911'])
    print('9-11 Sep', cut.sum(), exposed[cut].sum(), *paired(z[~cut]))

    groups = [np.flatnonzero(days == d) for d in unique]
    n = len(groups)
    rng = np.random.default_rng(1522)
    draws = rng.integers(0, n, size=(10000, n))
    samples = np.array([paired(z[np.concatenate([groups[i] for i in draw])]) for draw in draws])
    valid = np.isfinite(samples).all(axis=1)
    print('omitted paired draws', (~valid).sum())
    if not valid.any():
        raise ValueError('no nonsingular paired resamples')
    low, high = np.quantile(samples[valid], [.025, .975], axis=0, method='linear')
    outside = (low > 0) | (high < 0)
    for i, key in enumerate(('original', 'revised', 'change')):
        print(key, '95% bounds', low[i], high[i], 'excludes zero', bool(outside[i]))
    print('material under plan', bool(abs(point[2]) >= .03 and outside[2]))


def main(directory):
    cases = list(roster(directory))
    days = np.array([start(case[0][0]).strftime('%Y%m%d') for case in cases])
    exposed = np.array([bool(case[1]) for case in cases], dtype=bool)
    unique = sorted(set(days))
    print('rows, dates, exposed rows', len(cases), len(unique), exposed.sum())
    if len(cases) < 100 or len(unique) < 6 or exposed.sum() < 20:
        raise SystemExit('coverage insufficient, no scores')

    published_overlap(cases)
    raw = np.array(list(map(features, cases)))
    assert np.isfinite(raw).all()
    z = np.clip(raw, -2.5, 2.5)
    check_parent(directory, cases, z)
    # Cases already sorted by file, issue and local index. argmax takes first.
    for name, data in [('projected', raw), ('clipped', z)]:
        j = int(np.argmax(abs(data[:, 6] - data[:, 3])))
        f, k, b = cases[j][0]
        print(name, 'max absolute shift', abs(data[j, 6] - data[j, 3]), f, k*60, b,
              'original, revised', data[j, 3], data[j, 6], 'repeated IDs', cases[j][1])
    report(z, days, unique, exposed)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    main(parser.parse_args().directory)
