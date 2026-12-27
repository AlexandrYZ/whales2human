"""Structural bounds from fixed full-track pair lists and ordinary early speeds only."""
from collections import defaultdict
import csv
import hashlib
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "adeon"


def inputs():
    for line in (HERE / "inputs.sha256").read_text().splitlines():
        expected, name = line.split()
        if hashlib.sha256((HERE.parents[1] / name).read_bytes()).hexdigest() != expected:
            raise ValueError(name)


def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def score(records, k):
    def col(key):
        return np.array([float(r[key]) for r in records])

    near = col("axis_x") * col("neighbours_x") + col("axis_y") * col("neighbours_y")
    both = np.column_stack((near, col("next"))).clip(-2.5, 2.5)
    own = [col("own_last"), col("own_mean")]
    for extra in ("", "older", "pooled"):
        design = np.column_stack(own + ([col(extra)] if extra else [])).clip(-2.5, 2.5)
        x, y = (both - design @ np.linalg.lstsq(design, both, rcond=None)[0]).T
        corr = x.dot(y) / (np.linalg.norm(x) * np.linalg.norm(y))
        print(extra or "own", len(records), f"{corr:+.8f}")
    if abs(corr - k) > .0006:
        raise ValueError("reproduction failed")


def bounds(graph, early, count):
    v = set(graph)
    assert count <= len(v) and all(graph[u] and u not in graph[u] for u in v)
    # Even a vertex with a late-only neighbour may be forced to include an
    # earlier one too, as all forecast recipients are active at the same time.
    weak = (max(0, count - sum(bool(graph[u] - early) for u in v)),
            min(count, sum(bool(graph[u] & early) for u in v)))
    if not weak[1] or weak[0] == count or len(v) > 18:
        return (*weak, *weak)
    lower, upper = count + 1, -1
    for size in range(count, len(v) + 1):
        for members in combinations(sorted(v), size):
            active = set(members)
            old = active & early
            repeated = sum(bool(graph[u] & old) for u in members)
            eligible = sum(bool(graph[u] & active) for u in members)
            if eligible < count:
                continue
            lower = min(lower, max(0, count - eligible + repeated))
            upper = max(upper, min(count, repeated))
    assert weak[0] <= lower <= upper <= weak[1]
    return lower, upper, *weak


def audit(directory):
    pairs = defaultdict(lambda: defaultdict(set))
    for edge in rows(BASE / "season-pairs.csv"):
        g = pairs[edge["recording"]]
        i, j = int(edge["whale_a"]), int(edge["whale_b"])
        assert i < j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    minutes = defaultdict(lambda: defaultdict(set))
    for x in rows(directory / "season-windows.csv"):
        a = minutes[x["recording"]][int(x["whale"])]
        index = int(x["window"])
        assert 0 <= index < int(x["windows"]) and index not in a
        assert np.isfinite(float(x["speed"]))
        a.add(index)
    counts = defaultdict(int)
    for r in rows(directory / "season-forecasts.csv"):
        sec = float(r["second"])
        assert sec >= 120 and sec % 120 == 0
        counts[r["station_day"], r["recording"], int(sec)] += 1
    stats, examples = [], []
    for (day, rec, sec), n in sorted(counts.items()):
        past = max(0, sec // 60 - 4)
        graph = pairs[rec]
        early = {i for i, w in minutes[rec].items() if sum(t < past for t in w) >= 2}
        lo, hi, a, b = bounds(graph, early, n)
        assert past or not hi
        stats.append((day, rec, sec, n, lo, hi, a, b, len(graph)))
        if lo:
            examples.append((day, rec, sec, n, lo, hi, sorted(early & set(graph)),
                             sorted((u, v) for u in graph for v in graph[u] if u < v)))
    print("max vertices", max(r[-1] for r in stats), "fallback origins", sum(r[-1]>18 for r in stats))
    print("day files origins rows forced possible weak-min weak-max")
    for day in sorted({r[0] for r in stats}) + ["total", "minute2-4", "minute6+"]:
        sub = [r for r in stats if day in (r[0], "total", "minute2-4" if r[2] <= 240 else "minute6+")]
        print(day, len({r[1] for r in sub}), len(sub), *(sum(r[k] for r in sub) for k in range(3,8)))
    for j, label in enumerate(("origins", "recordings", "days")):
        print(label, "with forced / possible",
              *(len({r[:3-j] for r in stats if r[k]}) for k in (4,5)))
    if examples:
        print("first forced (day, file, second, rows, lower, upper, early vertices, edges)")
        print(examples[0])
        print("smallest graph with a forced row")
        print(min(examples, key=lambda x: len(x[-1])))


if __name__ == "__main__":
    inputs()
    for name, expected in (("", (.023,.013)),("corrected", (.039,.023))):
        print(name or "as printed")
        d = BASE / name
        first = rows(d / "season-forecasts.csv")
        score(first, expected[0])
        score(first + rows(d / "later-forecasts.csv"), expected[1])
        audit(d)
