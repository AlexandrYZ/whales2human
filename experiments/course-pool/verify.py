"""Independent audit of the first-season pooled-course comparison.

Run python3 -IB experiments/course-pool/verify.py from the repository.
Use --issues to print each recording/time bound in addition to daily totals.
Use --uncapped for the post hoc check without a size fallback.
Reads only the pinned inputs. No primary counting or scoring code imported.
"""
from collections import Counter, defaultdict
import csv
import hashlib
from itertools import combinations
from math import fsum, isfinite, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "adeon"


def read_inputs():
    tables = {}
    for line in (HERE / "inputs.sha256").read_text().splitlines():
        digest, filename = line.split()
        source = HERE.parents[1] / filename
        if hashlib.sha256(source.read_bytes()).hexdigest() != digest:
            raise ValueError(f"input changed: {filename}")
        if source.suffix == ".csv":
            with source.open(newline="") as f:
                tables[str(source.relative_to(DATA))] = list(csv.DictReader(f))
    return tables


def scores(rows, extra=()):
    """Residual cross-products by successive elimination of each control."""
    def vector(row):
        near = sum(float(row['neighbours_' + d]) * float(row['axis_' + d]) for d in 'xy')
        fields = ('own_last', 'own_mean') + extra + ('next',)
        values = [float(row[k]) for k in fields] + [near]
        assert all(map(isfinite, values))
        return [max(-2.5, min(2.5, x)) for x in values] + [1.0]

    columns = list(zip(*map(vector, rows)))
    gram = [[fsum(x*y for x, y in zip(a, b)) for b in columns] for a in columns]
    # Keep the constant column solely for checking residual means. No intercept.
    while len(gram) > 3:
        pivot, *cross = gram[0]
        assert pivot > 0
        gram = [[v - row[0] * u / pivot for v, u in zip(row[1:], cross)] for row in gram[1:]]
    (xx, xy, sx), (_, yy, sy), _ = gram
    cosine = xy / sqrt(xx * yy)
    published = xy / sqrt((xx - sx*sx / len(rows)) * (yy - sy*sy / len(rows)))
    return cosine, published


def reproduce(tables):
    mismatch = []
    for prefix, expected in [('', (.023, .013)), ('corrected/', (.039, .023))]:
        early = tables[prefix + 'season-forecasts.csv']
        later = tables[prefix + 'later-forecasts.csv']
        for rows, target in zip((early, early + later), expected):
            print(prefix or 'original', len(rows), "rows, cosine and earlier.partial")
            for extra in [(), ('older',), ('pooled',)]:
                c, p = scores(rows, extra)
                print(extra or 'own', f'{c:+.8f}', f'{p:+.8f}')
            if abs(c - target) > .0006 or (not prefix and rows is early and len(rows) != 432):
                mismatch.append((prefix, len(rows), target, c))
    if mismatch:
        raise ValueError(f"stop on failed reproduction: {mismatch}")


def subsets(values):
    for size in range(len(values)+1):
        yield from combinations(values, size)


def bounds(adj, early, r, *, uncapped=False):
    """Return (relaxed topology, incident edges only) intervals."""
    vertices = set(adj)
    assert 1 <= r <= len(vertices) and all(adj.values())
    weak_low = max(0, r - sum(bool(a - early) for a in adj.values()))
    # All vertices active simultaneously attains this upper bound.
    high = min(r, sum(bool(a & early) for a in adj.values()))
    loose = (weak_low, high)
    if (len(vertices) > 18 and not uncapped) or weak_low == high:
        return loose, loose

    # Hold any possible focal roster fixed. Activating every non-early
    # vertex preserves its eligibility and cannot create any duplication.
    # Therefore only early vertices need a search. Rank the eligible focal
    # vertices by duplication and use the cheapest r in each alternative.
    late = vertices - early
    low = high
    for repeated in subsets(sorted(vertices & early)):
        repeated = set(repeated)
        active = late | repeated
        if len(active) < r:
            continue
        flags = sorted(bool(adj[i] & repeated) for i in active if adj[i] & active)
        if len(flags) >= r:
            low = min(low, sum(flags[:r]))
            if low == weak_low:
                break
    assert weak_low <= low <= high
    return (low, high), loose


def brute(adj, early, r):
    """Directly choose r focal vertices then every possible supporting set."""
    totals = set()
    for focal in combinations(adj, r):
        for extra in subsets(set(adj) - set(focal)):
            recent = set(focal).union(extra)
            neighbours = [recent.intersection(adj[b]) for b in focal]
            if all(neighbours):
                totals.add(sum(any(i in early for i in group) for group in neighbours))
    return min(totals), max(totals)


def toys():
    n = 0
    for size in (2, 3, 4):
        for edges in subsets(list(combinations(range(size), 2))):
            adj = {i: set() for i in range(size)}
            for i, j in edges:
                adj[i].add(j)
                adj[j].add(i)
            if not all(adj.values()):
                continue
            for e in subsets(adj):
                for r in range(1, size+1):
                    assert brute(adj, set(e), r) == bounds(adj, set(e), r)[0]
                    n += 1
    print('exhaustive toy checks', n)


def audit(tables, prefix, details, uncapped=False):
    graphs = defaultdict(lambda: defaultdict(set))
    for pair in tables['season-pairs.csv']:
        adj = graphs[pair['recording']]
        i, j = int(pair['whale_a']), int(pair['whale_b'])
        assert i != j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)
    # A track first contributes to the older course once its SECOND
    # finite minute has ended and four further minutes have elapsed.
    windows = defaultdict(lambda: defaultdict(set))
    for row in tables[prefix + 'season-windows.csv']:
        i, minute = int(row['whale']), int(row['window'])
        w = windows[row['recording']][i]
        assert minute not in w and 0 <= minute < int(row['windows'])
        if isfinite(float(row['speed'])):
            w.add(minute)
    issues = Counter((row['station_day'], row['recording'], int(row['second']))
                     for row in tables[prefix + 'season-forecasts.csv'])
    assert len(issues) == len({(rec, t) for day, rec, t in issues})
    by_day = defaultdict(Counter)
    recordings, example = defaultdict(set), None
    print(prefix or 'original', 'issue counts')
    if details:
        print('issue day recording second rows low high weak_low weak_high')
    for (day, rec, t), r in sorted(issues.items()):
        assert t > 0 and t % 120 == 0
        adj = graphs[rec]
        early = {i for i, w in windows[rec].items()
                 if len(w) >= 2 and 60 * (sorted(w)[1] + 5) <= t}
        (lo, hi), (weak, cap) = bounds(adj, early, r, uncapped=uncapped)
        small = len(adj) <= 8
        if small:
            assert brute(adj, early, r) == (lo, hi)
        if t <= 240:
            assert not early and hi == 0
        if lo and example is None:
            example = (day, rec, t, r, lo, hi, sorted(early),
                       sorted((i, j) for i in adj for j in adj[i] if i < j))
        recordings[day].add(rec)
        by_day[day].update(recordings=0, issues=1, rows=r, lo=lo, hi=hi,
                           weak=weak, cap=cap, forced_issues=int(lo > 0),
                           fallback=int(len(adj) > 18 and not uncapped),
                           fallback_rows=r if len(adj) > 18 and not uncapped else 0,
                           brute=int(small),
                           early_rows=r if t <= 240 else 0)
        if details:
            print('issue', day, rec, t, r, lo, hi, weak, cap)
    total = Counter()
    print('day', *next(iter(by_day.values())).keys())
    for day in sorted(by_day):
        by_day[day]['recordings'] = len(recordings[day])
        print(day, *by_day[day].values())
        total.update(by_day[day])
    assert total['recordings'] == len(set().union(*recordings.values()))
    print(len(by_day), 'days', dict(total))
    print('first forced: day, recording, second, rows, low, high, early IDs, edges', example)


if __name__ == '__main__':
    import sys
    inputs = read_inputs()
    reproduce(inputs)
    toys()
    for folder in ('', 'corrected/'):
        audit(inputs, folder, '--issues' in sys.argv, '--uncapped' in sys.argv)
