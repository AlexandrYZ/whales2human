"""Contrast segment weights with local track weights on identical windows."""
from collections import Counter, defaultdict
import csv
from datetime import datetime
from pathlib import Path
import sys

import numpy as np


def read(path):
    with path.open(newline="") as stream:
        yield from csv.DictReader(stream)


def start(name):
    return datetime.strptime(name.split(".")[-2], "%Y%m%dT%H%M%SZ")


def inputs(directory):
    by_issue = defaultdict(lambda: defaultdict(dict))
    for r in read(directory / "minutes.csv"):
        f, k, kind = r["recording"], int(r["k"]), r["kind"]
        i, t = int(r["whale"]), int(r["minute"])
        slot = by_issue[f, k, kind][i]
        assert t not in slot
        assert ((kind == "all" and k == 0)
                or (kind == "previous" and max(0, k-4) <= t < k)
                or (kind == "next" and k <= t < k+2))
        row = tuple(float(r[z]) for z in ("speed", "error", "bearing"))
        assert np.isfinite(row).all() and row[1] >= 0
        slot[t] = row
    apart = defaultdict(set)
    for r in read(directory / "edges.csv"):
        f, i, j = r["recording"], int(r["i"]), int(r["j"])
        assert i != j and i not in apart[f, j]
        apart[f, i].add(j)
        apart[f, j].add(i)
    return by_issue, apart


def assemble(by_issue, apart):
    """Each eligible segment has at least two minutes before any pooling."""
    whole = {f: tracks for (f, k, kind), tracks in by_issue.items() if kind == "all"}
    clocks = {f: start(f) for f, _, _ in by_issue}
    issues = sorted((f, k) for f, k, kind in by_issue if kind == "previous")
    excluded = Counter()
    cases = []
    for f, k in issues:
        past = by_issue[f, k, "previous"]
        future = by_issue.get((f, k, "next"), {})
        older = {(g, i): list(points.values())
                 for g, tracks in whole.items()
                 if 0 < (clocks[f] - clocks[g]).total_seconds() <= 5400
                 for i, points in tracks.items() if len(points) >= 2}
        for i, points in whole.get(f, {}).items():
            part = [row for t, row in points.items() if t < k-4]
            if len(part) >= 2:
                older[f, i] = part
        for b, prior in sorted(past.items()):
            now = {(f, i): list(points.values()) for i, points in past.items()
                   if i in apart[f, b] and len(points) >= 2}
            if len(prior) < 2:
                excluded["own"] += 1
            elif not older:
                excluded["older"] += 1
            elif not now:
                excluded["neighbour"] += 1
            elif b not in future:
                excluded["outcome"] += 1
            else:
                cases.append(((f, k, b), prior, future[b], older, now))
    print("Among focal tracks with >=1 recent minute, excluded in order",
          *(f"{key}={excluded[key]}" for key in ("own","older","neighbour","outcome")))
    return cases


def coverage(cases):
    dates = Counter()
    repeated = Counter()
    files = set()
    counts = Counter()
    shared = Counter()
    for (f, k, _), _, _, old, now in cases:
        day = start(f).strftime("%Y%m%d")
        files.add(f)
        dates[day] += 1
        counts[f, 60*k] += 1
        overlap = len(old.keys() & now.keys())
        assert not overlap or k >= 6
        shared[overlap] += 1
        repeated[day] += int(overlap > 0)
    print("Files", len(files), "issues", len(counts), "dates", len(dates),
          "forecasts", len(cases), "with repeats", sum(repeated.values()))
    print("Repeated tracks per forecast and frequency", sorted(shared.items()))
    print("day forecasts with_repeats")
    for d in sorted(dates):
        print(d, dates[d], repeated[d])
    path = Path(__file__).resolve().parents[1] / "adeon/corrected/season-forecasts.csv"
    original = Counter((r["recording"], int(r["second"])) for r in read(path))
    print("Range corrected", sum(original.values()), "shared issues", len(original & counts),
          "upper bound on matching rows", sum((original & counts).values()))
    return len(cases) >= 100 and len(dates) >= 6 and sum(repeated.values()) >= 20


def project(parts, axis):
    """Weighted ridge in two dimensions. Each list of minutes has its own divisor."""
    m = 2.16 * np.eye(2)
    rhs = np.zeros(2)
    for segment in parts:
        v, error, angle = np.array(segment).T
        q = np.column_stack((-np.sin(angle), np.cos(angle)))
        w = 1 / ((error**2 + .49) * len(segment))
        m += (q.T * w) @ q
        rhs += (v * w) @ q
    return np.linalg.solve(m, rhs) @ axis


def estimates(cases, directory):
    reference = defaultdict(list)
    for r in read(directory / "parent.csv"):
        reference[r["recording"], int(r["k"])].append(
            [float(r[key]) for key in ("last", "mean", "older", "pool", "now", "next")])
    result, saved, change = [], [], []
    for (f, k, b), prior, after, old, now in cases:
        last, _, angle = prior[max(prior)]
        axis = np.array([-np.sin(angle), np.cos(angle)])
        combined = dict(old)
        for key, points in now.items():
            combined[key] = combined.get(key, []) + points
        split = project([*old.values(), *now.values()], axis)
        once = project(combined.values(), axis)
        if not (old.keys() & now.keys()):
            assert abs(once - split) <= 1e-10
        change.append((-abs(once - split), f, k * 60, b, split, once,
                       sorted(i for g, i in old.keys() & now.keys())))
        result.append([last, np.mean([s for s, _, _ in prior.values()]),
                       project(old.values(), axis), split, project(now.values(), axis),
                       np.mean([s for s, _, _ in after.values()]), once])
        saved.append(reference[f, k].pop(0))
    assert not any(reference.values())
    z = np.clip(result, -2.5, 2.5)
    np.testing.assert_allclose(z[:, :6], saved, atol=1e-10, rtol=0)
    print("Matches season_checks.table in six columns to 1e-10", len(saved))
    print("Largest absolute change in projected pool before clipping")
    _, f, second, b, old, new, tracks = min(change)
    print(f, second, "B", b, f"{old:+.8f}", f"{new:+.8f}", "repeated", tracks)
    return z


def partial(z, control, std=False):
    x = z[:, [0, 1] + control]
    y = z[:, 4:6]
    coef, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    if rank < x.shape[1]:
        return np.nan
    a, b = (y - x @ coef).T
    den = len(a)*a.std()*b.std() if std else np.linalg.norm(a)*np.linalg.norm(b)
    return (a @ b) / den if den else np.nan


def both(z):
    split, once = (partial(z, [i]) for i in (3, 6))
    return split, once, once - split


def fmt(vals):
    return " ".join(f"{x:+.8f}" for x in vals)


def report(z, cases):
    times = np.array([start(key[0]).strftime("%Y%m%d") for key, *_ in cases])
    days = np.unique(times)
    print("denominator own older split once")
    for std in (False, True):
        print("SD" if std else "RMS", fmt(partial(z, c, std) for c in ([], [2], [3], [6])))
    point = both(z)
    print("rows split once once-minus-split")
    print("all", len(z), fmt(point))
    for omit in days:
        rest = z[times != omit]
        print("omit", omit, len(rest), fmt(both(rest)))
    rest = z[~np.isin(times, ["20180909", "20180910", "20180911"])]
    print("omit Sep9-11", len(rest), fmt(both(rest)))
    groups = [z[times == d] for d in days]
    draws = np.random.default_rng(1522).integers(0, len(days), size=(10000, len(days)))
    samples = np.array([both(np.concatenate([groups[i] for i in row])) for row in draws])
    valid = np.isfinite(samples).all(axis=1)
    print("date draws", len(draws), "singular", sum(~valid))
    low, high = np.quantile(samples[valid], [.025, .975], axis=0)
    print("2.5%", fmt(low))
    print("97.5%", fmt(high))
    clear = (low > 0) | (high < 0)
    print("interval excludes zero", *clear)
    print("material by plan", abs(point[2]) >= .03 and clear[2])


def main(directory):
    cases = assemble(*inputs(directory))
    if not coverage(cases):
        print("STOP at coverage")
    elif "--coverage" not in sys.argv:
        report(estimates(cases, directory), cases)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
