"""Independent T-3149 recount. No imports from either forecast program."""
from bisect import bisect_left
from hashlib import file_digest
from math import isfinite
from pathlib import Path
import sys

import numpy as np

OFFSETS = {
    "14_119ab": 1870.17, "15_061bc": 3833.84, "15_078ab": 1224.22,
    "15_078ac": 2466.84, "15_078bc": 1242.62, "15_078cd": 586.55,
    "15_090ab": 1449.72, "15_091ab": 2011.47, "18_140ab": 2093.46,
    "19_241ab": 4230.11, "21_215ab": 13570.05,
}


def read(path):
    with path.open("rb") as f:
        digest = file_digest(f, "sha256").hexdigest()
    if digest != "266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2":
        raise ValueError("Unrecognized S429C file")
    tags = {'"sw' + k[:-2] + c + '"': {} for k in OFFSETS for c in k[-2:]}
    with path.open() as f:
        next(f)
        for line in f:
            _, t, tag, z = line.split()
            if tag in tags and "NA" not in (t, z) and isfinite(float(t)) and isfinite(float(z)):
                tags[tag].setdefault(float(t), float(z))
    return {tag[3:-1]: sorted(v.items()) for tag, v in tags.items()}


def regular(tag, series, offset, late):
    if tag == "15_078c":
        series = [(t, z) for t, z in series if (t > 16346.25) == late]
    t, z = np.array(series).T
    t += offset
    omit = np.flatnonzero(np.diff(t) <= .2)
    return np.delete([t, z], np.union1d(omit, omit + 1), axis=1)


def strip(x, y):
    # Check all candidates inside the index limit, then apply the distance test.
    a, b = x[0].tolist(), y[0].tolist()
    drop, hits = set(), set()
    for i in range(len(a)-4):
        first = bisect_left(b, a[i])
        for j in range(max(0, first-9), min(len(b)-4, first+10)):
            if abs(a[i]-b[j]) >= 2.5:
                continue
            for p in range(4):
                if abs((a[i+p+1]-a[i+p]) - (b[j+p+1]-b[j+p])) >= .002:
                    break
            else:
                hits.add((i, j))
                drop.update(range(i, i+5))
    return np.delete(x, sorted(drop), axis=1), hits


def runs(forward, backward):
    """Maximal overlapping blocks with the same alignment on both tags."""
    common = forward.intersection((j, i) for i, j in backward)
    chains = []
    for delta, i in sorted((j-i, i) for i, j in common):
        if chains and chains[-1][0] == delta and i < chains[-1][2]:
            chains[-1][2] = i+5
        else:
            chains.append([delta, i, i+5])
    return [((i, j), (i+d, j+d)) for d, i, j in chains]


def shortens(raw, kept, run, left):
    # A contiguous deleted block lies in one cleaned gap. Only that
    # gap can change, and all scored bins lie inside the cleaned span.
    insert = raw[slice(*run)]
    r = kept.searchsorted(insert[0])
    if r == 0 or r == len(kept):
        return False
    lo, hi = kept[r-1:r+1]
    right = left + 30
    if hi <= left or lo >= right or hi-lo <= 2.5:
        return False
    edges = np.r_[lo, insert, hi]
    widths = np.diff(np.clip(edges, left, right))
    return widths[np.diff(edges) <= 2.5].sum()/30 > 1e-10


def pauses(t, edges):
    # Cumulative time in long gaps is linear between marks.
    gaps = np.diff(t)
    cumulative = np.r_[0, np.cumsum(np.where(gaps > 2.5, gaps, 0))]
    return np.diff(np.interp(edges, t, cumulative)) / 30


def transitions(tags):
    for key, offset in OFFSETS.items():
        raw = []
        for suffix, shift in zip(key[-2:], [0, offset]):
            tag = key[:-2] + suffix
            raw.append(regular(tag, tags[tag], shift, key.endswith("cd")))
        clean, hits = zip(strip(*raw), strip(*raw[::-1]))
        chains = runs(*hits)
        start = max(t[0] for t, z in clean)
        end = min(t[-1] for t, z in clean)
        edges = start + 30 * np.arange(1 + int((end-start)/30))
        pause = np.array([pauses(t, edges) for t, z in clean])
        change = pause - [pauses(t, edges) for t, z in raw]
        depth, active = [], []
        for t, z in clean:
            n = np.histogram(t[t < edges[-1]], edges)[0]
            total = np.histogram(t[t < edges[-1]], edges, weights=z[t < edges[-1]])[0]
            depth.append(np.where(n, total / np.maximum(n, 1), np.interp(edges[:-1]+15, t, z)))
            active.append(t.searchsorted(edges[1:]+60, 'right') > t.searchsorted(edges[:-1]-60))
        for a, b in [(0, 1), (1, 0)]:
            t, z = clean[b]
            for k in range(len(edges)-3):
                if min(depth[a][k], depth[b][k], depth[b][k+1]) < 100:
                    continue
                if not (active[a][k+1] and active[b][k+1]):
                    continue
                i, j = t.searchsorted(edges[k:k+2])
                gaps = np.diff(t[i:j+1])
                good = gaps[(gaps > .2) & (gaps <= 2.5)]
                if len(good) < 3:
                    continue
                speed = (z[j-1]-z[i]) / max(t[j-1]-t[i], 1)
                base = [pause[b,k], np.median(np.log(good)), depth[b][k]/1000, speed]
                cell = int(change[a,k] > 1e-10) + 2*int(change[b,k+1] > 1e-10)
                stable = np.max(np.abs(np.r_[change[a,k:k+3], change[b,k:k+2]])) <= 1e-10
                witness = cell == 3 and any(
                    shortens(raw[a][0], clean[a][0], run[a], edges[k])
                    and shortens(raw[b][0], clean[b][0], run[b], edges[k+1])
                    for run in chains
                )
                yield key[:-2], base + [pause[a,k]], pause[b,k+1], cell, stable, witness


def evaluate(dates, x, y, cells, witness):
    parts = []
    split = []
    for day in np.unique(dates):
        test = dates == day
        errors = []
        for columns in (4, 5):
            # In original units, penalize slopes by training SD, with an explicit intercept.
            design = np.column_stack([np.ones(len(y)), x[:, :columns]])
            train = design[~test]
            scale = train[:, 1:].std(0, ddof=1)
            penalty = np.diag(np.r_[0, np.where(scale, scale, 1)])
            weights = np.linalg.lstsq(np.vstack([train, penalty]),
                                     np.r_[y[~test], np.zeros(columns+1)], rcond=None)[0]
            errors.append((design[test] @ weights - y[test]) ** 2)
        saved = 100 * (errors[0]-errors[1]) / errors[0].sum()
        contribution = np.bincount(cells[test], saved, minlength=4)
        parts.append(contribution)
        groups = [witness[test], (cells[test] == 3) & ~witness[test]]
        split.append([saved[g].sum() for g in groups])
        print(day, int(test.sum()), *[f"{c:+.6f}" for c in contribution],
              *[int(g.sum()) for g in groups], *[f"{v:+.6f}" for v in split[-1]])
    np.testing.assert_allclose(np.sum(split, axis=1), np.array(parts)[:, 3], atol=1e-10)
    print("single run / unresolved", int(witness.sum()), int(sum(cells == 3)-witness.sum()),
          "points", np.mean(split, axis=0))
    return np.mean(parts, axis=0)


if __name__ == "__main__":
    d, x, y, c, stable, w = map(np.array, zip(*transitions(read(Path(sys.argv[1])))))
    print("date n neither A B both (points) single unresolved (counts then points)")
    parts = evaluate(d, x, y, c, w)
    print("unchanged rows refit")
    retained = evaluate(d[stable], x[stable], y[stable], c[stable], w[stable])
    print("rows by cell", np.bincount(c), "retained", stable.sum())
    print("points", parts, "total", parts.sum(), "retained gain", retained.sum())
    np.testing.assert_array_equal(np.bincount(c), [7784, 169, 153, 129])
    np.testing.assert_allclose(parts, [.133025, -.063403, .024924, .214068], atol=5e-7, rtol=0)
    assert stable.sum() == 7649 and abs(retained.sum() + .118215) < 5e-7
